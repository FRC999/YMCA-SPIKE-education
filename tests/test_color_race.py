"""Offline capstone checks for the student recipe and bounded drive loop."""
import ast
import asyncio
from pathlib import Path
import types
import unittest
from unittest.mock import patch


class ColorRaceTests(unittest.TestCase):
    def project(self, suffix=""):
        self.events = []
        self.clock = 0
        self.position = 0
        self.samples = ["WHITE"]
        self.color_index = 0
        self.response = 40
        self.left = "A"
        self.right = "B"
        self.sensor = "F"
        self.driving = False

        def reading(sensor):
            if sensor != self.sensor:
                raise RuntimeError("sensor cable")
            value = self.samples[min(self.color_index, len(self.samples)-1)]
            self.color_index += 1
            if value == "FAULT":
                raise RuntimeError("color sensor fault")
            return value

        def relative(selected):
            if selected not in (self.left, self.right):
                raise RuntimeError("motor cable")
            return self.position

        def start(pair, steering, **settings):
            self.events.append(("start", settings["velocity"]))
            self.driving = True

        def stop(pair, **settings):
            self.events.append(("stop", pair))
            self.driving = False

        async def sleep(ms):
            self.clock += ms
            if self.driving:
                self.position += self.response

        async def jog(selected, degrees, speed, **settings):
            self.events.append(("jog", selected))
            return 0

        modules = {
            "hub": types.SimpleNamespace(port=types.SimpleNamespace(**{p:p for p in "ABCDEF"})),
            "color": types.SimpleNamespace(**{n:n for n in ("RED","BLUE","GREEN","YELLOW","BLACK","WHITE")}),
            "color_sensor": types.SimpleNamespace(color=reading),
            "motor": types.SimpleNamespace(READY=0,BRAKE=1,relative_position=relative,run_for_degrees=jog),
            "motor_pair": types.SimpleNamespace(PAIR_1=1,pair=lambda *args: self.events.append(("pair",args[1:])),
                                               move=start,stop=stop),
            "runloop": types.SimpleNamespace(sleep_ms=sleep),
            "time": types.SimpleNamespace(ticks_ms=lambda:self.clock,ticks_diff=lambda a,b:a-b),
        }
        path=Path(__file__).resolve().parents[1]/f"04_Python/W08_color_race{suffix}.py"
        tree=ast.parse(path.read_text(encoding="utf-8"))
        self.assertEqual(ast.unparse(tree.body.pop()),"runloop.run(main())")
        ns={}
        with patch.dict("sys.modules",modules):
            exec(compile(tree,str(path),"exec"),ns)
        return ns

    def run_main(self, p):
        with patch("builtins.print"):
            asyncio.run(p["main"]())

    def configure(self):
        p=self.project()
        p.update(MODE="race",MAX_TRAVEL_DEGREES=2600)
        return p

    def test_logic_checks_four_distinct_colors_and_no_motion(self):
        p=self.project()
        self.run_main(p)
        self.assertEqual(self.events, [])
        seen=p["make_collection"]()
        for color in ("WHITE","RED","RED","BLUE","GREEN","YELLOW"):
            self.assertFalse(p["observe_color"](seen,color))
        self.assertTrue(p["observe_color"](seen,"BLACK"))
        self.assertEqual(seen,{"RED","BLUE","GREEN","YELLOW"})

    def test_starter_requires_actual_student_edits(self):
        p=self.project("_starter")
        self.assertIsNone(p["LEFT_PORT"])
        self.assertIsNone(p["RIGHT_PORT"])
        self.assertIsNone(p["SENSOR_PORT"])
        with self.assertRaises(ValueError):
            self.run_main(p)
        self.assertEqual(self.events,[])
        p["MODE"]="check"
        with self.assertRaises(ValueError):
            self.run_main(p)

    def test_alternative_ports_can_be_configured(self):
        p=self.project()
        p.update(MODE="jog",LEFT_PORT="B",RIGHT_PORT="D",SENSOR_PORT="E")
        self.left,self.right,self.sensor="B","D","E"
        self.run_main(p)
        self.assertEqual(self.events,[("jog","B"),("jog","D")])

    def test_race_stops_on_black_and_excludes_repeat_and_white(self):
        p=self.configure()
        self.samples=["WHITE","WHITE","RED","RED","WHITE","BLUE","GREEN","YELLOW","BLACK"]
        reported=[]
        p["report"] = lambda value: reported.append(set(value))
        self.run_main(p)
        self.assertEqual(reported[-1],{"RED","BLUE","GREEN","YELLOW"})
        self.assertEqual(self.events[-1],("stop",1))
        self.assertFalse(self.driving)
        self.assertLess(self.position,2600)

    def test_missing_black_stops_at_travel_cutoff(self):
        p=self.configure()
        p["MAX_TRAVEL_DEGREES"]=300
        self.run_main(p)
        self.assertGreaterEqual(self.position,300)
        self.assertLess(self.position,340)
        self.assertEqual(self.events[-1],("stop",1))

    def test_stalled_encoder_stops_at_time_limit(self):
        p=self.configure()
        self.response=0
        self.run_main(p)
        self.assertGreaterEqual(self.clock,p["TIME_LIMIT_MS"])
        self.assertFalse(self.driving)

    def test_sensor_error_brakes_and_preserves_failure(self):
        p=self.configure()
        self.samples=["WHITE","WHITE","FAULT"]
        with self.assertRaises(RuntimeError):
            self.run_main(p)
        self.assertEqual(self.events[-1],("stop",1))
        self.assertFalse(self.driving)

    def test_invalid_settings_refuse_motor_start(self):
        for key,value in (("MAX_TRAVEL_DEGREES",0),("SPEED",600),
                          ("SENSOR_PORT","A"),("SAMPLE_MS",0)):
            p=self.configure()
            p[key]=value
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.run_main(p)
            self.assertFalse(any(event[0]=="start" for event in self.events))
