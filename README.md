# randomPythonProjects
A set of Python scripts and projects I've made for various reasons.

## Status:
eventually will continue, college has got me burnt out.
Update, `controller-status.py` got a full rewrite.
# Current Goals:
## Make an interactive UI/GUI purely within Python.
- Aim for a launcher-type program.
- Must be semi-customizable, similar to how Steam is with Game Art.
- Must allow for adding/removing items on the fly.
- Order of items must be sortable.
## Polish `controllerSupportRewrtir.py`
File was rewritten from the ground up, using using pygame-ce's `_sdl2.controller` module instead of `joystick`, although they share a lot of the same syntax and concepts.
- Main benefit is unified way to call buttons and axis no matter the controller.
Need to double check some more things, but this system is pretty modular and will more so be something rewritten for each program instead, just cus of how simple it really is.