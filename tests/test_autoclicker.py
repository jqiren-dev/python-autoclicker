import io
import sys
import threading
from contextlib import redirect_stdout
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import autoclicker


class AutoclickerTests(unittest.TestCase):
    def test_worker_failure_stops_listener_and_is_reported(self):
        key = SimpleNamespace(f8=object(), f9=object())
        listener = Mock()
        stopped = threading.Event()
        listener.__enter__ = Mock(return_value=listener)
        listener.__exit__ = Mock(return_value=False)
        listener.stop.side_effect = stopped.set

        def listen():
            callbacks["on_press"](key.f8)
            self.assertTrue(stopped.wait(1), "failed worker did not stop the listener")

        def create_listener(**kwargs):
            callbacks.update(kwargs)
            return listener

        callbacks = {}
        listener.join.side_effect = listen
        failure = OSError("backend failure")
        mouse = Mock()
        mouse.click.side_effect = failure
        modules = {
            "pynput.keyboard": SimpleNamespace(Key=key, Listener=create_listener),
            "pynput.mouse": SimpleNamespace(Button=SimpleNamespace(left=object()), Controller=lambda: mouse),
        }
        with patch.dict(sys.modules, modules), redirect_stdout(io.StringIO()):
            with self.assertRaises(RuntimeError) as error:
                autoclicker.main()
        self.assertIs(error.exception.__cause__, failure)
        mouse.click.assert_called_once()

    def test_hotkey_repeat_does_not_toggle_and_exit_joins_worker(self):
        key = SimpleNamespace(f8=object(), f9=object())
        clicked = threading.Event()
        mouse = Mock()
        mouse.click.side_effect = lambda *_: clicked.set()
        button = object()

        class Listener:
            def __init__(self, *, on_press, on_release):
                self.on_press = on_press
                self.on_release = on_release

            def __enter__(self):
                return self

            def __exit__(self, *_):
                pass

            def join(self):
                self.on_press(key.f8)
                self.on_press(key.f8)
                if not clicked.wait(1):
                    raise AssertionError("F8 should activate clicking")
                self.on_release(key.f8)
                self.on_press(key.f8)
                return self.on_press(key.f9)

        modules = {
            "pynput.keyboard": SimpleNamespace(Key=key, Listener=Listener),
            "pynput.mouse": SimpleNamespace(Button=SimpleNamespace(left=button), Controller=lambda: mouse),
        }
        output = io.StringIO()
        with patch.dict(sys.modules, modules), redirect_stdout(output):
            autoclicker.main()
        mouse.click.assert_called_with(button, 1)
        self.assertEqual(output.getvalue().splitlines()[-2:], ["Autoclicker: ATTIVO", "Autoclicker: INATTIVO"])
