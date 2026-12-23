#
# Copyright 2008,2009 Free Software Foundation, Inc.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

# The presence of this file turns this directory into a Python package

'''
This is the GNU Radio PACKET_PROTOCOLS module. Place your Python package
description here (python/__init__.py).
'''
import os

# import pybind11 generated symbols into the packet_protocols namespace
try:
    # this might fail if the module is python-only
    from .packet_protocols_python import *
except ModuleNotFoundError:
    pass

# import any pure python here
from .adaptive_modulator import adaptive_modulator
from .adaptive_demodulator import adaptive_demodulator
from .modulation_switch import modulation_switch
# pluto_ptt_control may not be available if module wasn't fully installed
try:
    from .pluto_ptt_control import pluto_ptt_control
except ImportError:
    # Gracefully handle if pluto_ptt_control is not available
    pluto_ptt_control = None
