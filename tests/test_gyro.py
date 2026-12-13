"""Offline checks for the Week 7 heading routes and bounded turning."""
import ast
import asyncio
from pathlib import Path
import types
import unittest
from unittest.mock import patch


class GyroTests(unittest.TestCase):
    def project(self, suffix=""):
        self.events = []
        self.yaw = 0
        self.response = 5  # test model: +24 wheel degrees gives +12 chassis degrees
        self.status = 0

        def zero(value):
            self.yaw = value
            self.events.append(("zero", value))

        async def move(pair, degrees, steering, **settings):
            self.events.append(("wheel", degrees))
            self.yaw += degrees * self.response
            return self.status

        async def sleep(ms):
            pass

        modules = {
            "hub": types.SimpleNamespace(port=types.SimpleNamespace(A="A", B="B"),
                motion_sensor=types.SimpleNamespace(
                    reset_yaw=zero, tilt_angles=lambda: (self.yaw, 0, 0),
                    up_face=lambda: 0, set_yaw_face=lambda face: None)),
            "motor": types.SimpleNamespace(READY=0, BRAKE=1),
            "motor_pair": types.SimpleNamespace(
                PAIR_1=1, pair=lambda *args: None, move_for_degrees=move,
                stop=lambda pair, **kwargs: self.events.append(("stop", pair))),
            "runloop": types.SimpleNamespace(sleep_ms=sleep),
        }
        path = Path(__file__).resolve().parents[1] / f"04_Python/W07_gyro{suffix}.py"
        tree = ast.parse(path.read_text(encoding="utf-8"))
        self.assertEqual(ast.unparse(tree.body.pop()), "runloop.run(main())")
        project = {}
        with patch.dict("sys.modules", modules), patch("builtins.print"):
            exec(compile(tree, str(path), "exec"), project)
        return project

    def run_project(self, project):
        with patch("builtins.print"):
            asyncio.run(project["main"]())

    def configured(self, mode="route", suffix=""):
        project = self.project(suffix)
        project.update(MODE=mode, WHEEL_RIGHT_SIGN=1, YAW_RIGHT_SIGN=1)
        return project

    def test_read_does_not_move_wheels(self):
        self.run_project(self.project())
        self.assertEqual(self.events, [("zero", 0)])

    def test_route_zeros_once_and_reaches_each_named_heading(self):
        p = self.configured()
        turn = p["turn_to"]
        stops = []

        async def capture(target):
            await turn(target)
            stops.append((target, p["heading"]()))

        p["turn_to"] = capture
        self.run_project(p)
        self.assertEqual([a for a, _ in stops], [45, 90, 0])
        self.assertTrue(all(abs(a-b) <= 3 for a,b in stops))
        self.assertEqual(self.events.count(("zero", 0)), 1)
        self.assertTrue(any(value < 0 for kind, value in self.events if kind == "wheel"))
        self.assertEqual(self.events[-1], ("stop", 1))

    def test_wheel_mode_runs_its_preset_without_heading_feedback(self):
        p = self.configured("wheel")
        p["WHEEL_QUARTER_TURN"] = 170
        self.run_project(p)
        self.assertEqual(self.events, [("zero", 0), ("wheel", 170), ("stop", 1)])
        self.assertEqual(p["heading"](), 85)

    def test_separate_signs_normalize_a_gyro_turn(self):
        p = self.configured("gyro")
        p.update(WHEEL_RIGHT_SIGN=-1, YAW_RIGHT_SIGN=-1)
        self.run_project(p)
        self.assertLess(abs(p["heading"]() - 90), 4)

    def test_wrong_sign_and_motor_error_brake(self):
        for status in (0, 1):
            p = self.configured("gyro")
            self.status = status
            self.response = -5
            with self.subTest(status=status), self.assertRaises(RuntimeError):
                self.run_project(p)
            self.assertEqual(self.events[-1], ("stop", 1))
            self.assertEqual(sum(kind == "wheel" for kind, _ in self.events), 1)

    def test_missing_feedback_is_bounded(self):
        p = self.configured("gyro")
        self.response = 0
        with self.assertRaises(RuntimeError):
            self.run_project(p)
        self.assertEqual(sum(kind == "wheel" for kind, _ in self.events), p["MAX_MOVES"])
        self.assertEqual(self.events[-1], ("stop", 1))

    def test_incomplete_starter_route_stops_before_motion(self):
        p = self.configured(suffix="_starter")
        with self.assertRaisesRegex(ValueError, "Unknown station"):
            self.run_project(p)
        self.assertEqual(self.events, [])

    def test_unconfigured_or_out_of_range_does_not_move(self):
        p = self.project()
        p["MODE"] = "gyro"
        with self.assertRaises(ValueError):
            self.run_project(p)
        p = self.configured()
        p["student_plan"] = lambda: ({"tower": 100}, ["tower"])
        with self.assertRaises(ValueError):
            self.run_project(p)
        self.assertEqual(self.events, [])
