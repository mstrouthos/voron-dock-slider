# Klipper add-on: one MANUAL_STEPPER with two motors that home together, each stopping on its own endstop.
# Copy to ~/klipper/klippy/extras/dock_slider.py
#
# This file may be distributed under the terms of the GNU GPLv3 license.
from . import manual_stepper

class DockSlider(manual_stepper.ManualStepper):
    def __init__(self, config):
        manual_stepper.ManualStepper.__init__(self, config)
        self.rail.add_stepper_from_config(config.getsection('dock_slider_right'))
        self.steppers = self.rail.get_steppers()
        self.steppers[1].setup_itersolve('cartesian_stepper_alloc', 1., 0., 0.)
        self.steppers[1].set_trapq(self.trapq)
        self.travel = [0., 0.]
    def do_homing_move(self, *args):
        start = [s.get_mcu_position() for s in self.steppers]
        manual_stepper.ManualStepper.do_homing_move(self, *args)
        self.travel = [abs(s.get_mcu_position() - p) * s.get_step_dist()
                       for s, p in zip(self.steppers, start)]
    def get_status(self, eventtime):
        # mm each side really moved in the last homing move
        return {'travel_left': self.travel[0], 'travel_right': self.travel[1]}

def load_config_prefix(config):
    return DockSlider(config)
