"""Offline sequence and travel checks for the Week 7 SPIKE programs."""
import ast
import asyncio
from pathlib import Path
import types
import unittest
from unittest.mock import patch


class PlotterTests(unittest.TestCase):
    def make_project(self, suffix=""):
        self.events = []
        self.angle = 354
        self.drive_result = 0

        async def pen(port, target, speed, **settings):
            self.events.append(("pen", target))
            self.angle = target
            return 0

        async def drive(pair, degrees, steering, **settings):
            self.events.append(("drive", degrees))
            return self.drive_result

        async def sleep(milliseconds):
            pass

        modules = {
            "hub": types.SimpleNamespace(port=types.SimpleNamespace(A="A", B="B", E="E")),
            "motor": types.SimpleNamespace(
                READY=0, BRAKE=1, HOLD=2, absolute_position=lambda port: self.angle,
                run_to_absolute_position=pen),
            "motor_pair": types.SimpleNamespace(
                PAIR_1=1, pair=lambda *args: None, move_for_degrees=drive,
                stop=lambda pair, **kwargs: self.events.append(("stop", pair))),
            "runloop": types.SimpleNamespace(sleep_ms=sleep),
        }
        source = Path(__file__).resolve().parents[1] / f"04_Python/W07_plotter{suffix}.py"
        tree = ast.parse(source.read_text(encoding="utf-8"))
        self.assertEqual(ast.unparse(tree.body.pop()), "runloop.run(main())")
        program = {}
        with patch.dict("sys.modules", modules):
            exec(compile(tree, str(source), "exec"), program)
        return program

    def configured_project(self, suffix=""):
        program = self.make_project(suffix)
        program.update(MODE="plot", PEN_UP=-6, PEN_DOWN=4, DRIVE_MM_PER_360=180)
        return program

    def test_sample_uses_the_function_lookup_before_each_scaled_move(self):
        program = self.configured_project()
        asyncio.run(program["main"]())
        self.assertEqual(self.events, [
            ("pen", 354), ("pen", 4), ("drive", 88), ("pen", 354),
            ("drive", 44), ("pen", 4), ("drive", 88), ("pen", 354), ("stop", 1),
        ])

    def test_sos_fits_limit_and_has_three_short_long_short_groups(self):
        program = self.configured_project()
        source = Path(__file__).resolve().parents[1] / "04_Python/W07_plotter.py"
        tree = ast.parse(source.read_text(encoding="utf-8"))
        pattern = next(node for node in tree.body if getattr(node, "name", None) == "student_pattern")
        table = ast.literal_eval(pattern.body[0].value)
        program["check_route"](table["sos"])
        self.assertEqual([degrees for action, degrees in table["sos"] if action == "draw"],
                         [18, 18, 18, 45, 45, 45, 18, 18, 18])

    def test_unconfigured_plot_and_invalid_routes_refuse_motion(self):
        program = self.make_project()
        program["MODE"] = "plot"
        with self.assertRaises(ValueError):
            asyncio.run(program["main"]())
        self.assertEqual(self.events, [])

        program = self.configured_project()
        for route in ([("skip", 45)], [("draw", 451)], [("draw", True)]):
            program["student_pattern"] = lambda: route
            with self.subTest(route=route), self.assertRaises(ValueError):
                asyncio.run(program["main"]())
        self.assertEqual(self.events, [])

    def test_starter_leaves_the_dispatch_and_wheel_move_to_students(self):
        program = self.configured_project("_starter")
        asyncio.run(program["main"]())
        self.assertFalse(any(kind == "drive" for kind, _ in self.events))

    def test_misaligned_arm_refuses_automatic_motion(self):
        program = self.configured_project()
        self.angle = 90
        with self.assertRaises(ValueError):
            asyncio.run(program["main"]())
        self.assertEqual(self.events, [("stop", 1)])

    def test_drive_failure_stops_before_subsequent_commands(self):
        program = self.configured_project()
        self.drive_result = 1
        with self.assertRaises(RuntimeError):
            asyncio.run(program["main"]())
        self.assertEqual(self.events[-2:], [("drive", 88), ("stop", 1)])

    def test_measure_uses_raw_wheel_degrees_without_moving_pen(self):
        program = self.make_project()
        program.update(MODE="measure", FORWARD_SIGN=-1)
        asyncio.run(program["main"]())
        self.assertEqual(self.events, [("drive", -360), ("stop", 1)])
