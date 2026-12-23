#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

from gnuradio import gr
import numpy
import pmt


class modulation_switch(gr.basic_block):
    """Select one complex modulator stream. Modes may run at different sample rates.

    Unused inputs are consumed so they cannot stall the selected path.
    """

    def __init__(self, rate_control, mode_to_index, num_inputs=4):
        gr.basic_block.__init__(
            self,
            name="modulation_switch",
            in_sig=[numpy.complex64] * num_inputs,
            out_sig=[numpy.complex64],
        )
        self.rate_control = rate_control
        self.mode_to_index = mode_to_index
        self.current_index = 0
        self.message_port_register_in(pmt.intern("mode_update"))
        self.set_msg_handler(pmt.intern("mode_update"), self.handle_mode_update)

    def handle_mode_update(self, msg):
        current_mode = self.rate_control.get_modulation_mode()
        if current_mode in self.mode_to_index:
            self.current_index = self.mode_to_index[current_mode]

    def _selected(self):
        current_mode = self.rate_control.get_modulation_mode()
        return self.mode_to_index.get(current_mode, 0)

    def forecast(self, noutput_items, ninputs):
        selected = self._selected()
        required = [0] * ninputs
        if 0 <= selected < ninputs:
            required[selected] = noutput_items
        return required

    def general_work(self, input_items, output_items):
        selected = self._selected()
        n = min(len(input_items[selected]), len(output_items[0]))
        if n > 0:
            output_items[0][:n] = input_items[selected][:n]
        self.consume(selected, n)
        for i in range(len(input_items)):
            if i != selected:
                self.consume(i, len(input_items[i]))
        return n
