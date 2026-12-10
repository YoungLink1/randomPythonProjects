# randomPythonProjects
A set of Python scripts and projects I've made for various reasons.

## Status:
eventually will continue, college has got me burnt out.
Update, `controller-status.py` got a full rewrite. TL;DR: New library which itself is already drag n drop.
# Current Goals:
## Make an interactive UI/GUI purely within Python.
- Aim for a launcher-type program.
- Must be semi-customizable, similar to how Steam is with Game Art.
- Must allow for adding/removing items on the fly.
- Order of items must be sortable.
<details>
<summary><h2>Polish `controllerSupportRewrite.py`</h2></summary>
File was rewritten from the ground up, using using pygame-ce's `_sdl2.controller` module instead of `joystick`, although they share a lot of the same syntax and concepts.
<ul><li>Main benefit is unified way to call buttons and axis no matter the controller.</li></ul>
Double checked some things:
<ul><li>All outputs that used to be floats are now 16-bit integers, ranging from -32768 to 32767.</li>
<li>Internally, the events from `_sdl2.controller` are almost identical to those in `joystick`, and if anything fall back on `joystick` events are always doable as these events are always sent.</li></ul>
Features to be added:
<ul><li>making a mapping system using `_sdl2.controller`'s built-in mapping function, will work by pressing a button then another, should be about 10–15 lines of drag n drop code, under a `TextEvent` event.</li></ul>
</details>