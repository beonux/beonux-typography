title: Controls: buttons, fields and lists | Beonux
description: How buttons, fields, switches and lists look and behave in every Beonux window. Try them here, then see which one to take, their sizes and their states.
crumb: Controls
headline: Know one window. Know them all.
lead: A button looks and works the same in every Beonux app. So do fields, switches and lists. Try them here.
---
## Try them

These are real. Press them, type in them, or reach them with the Tab key.

<div class="specimen controls">
<div class="pair"><p class="term-name" id="c-buttons">Buttons</p><div class="set three" role="group" aria-labelledby="c-buttons"><button class="btn danger" type="button">Remove</button><button class="btn" type="button">Cancel</button><button class="btn main" type="button">Save</button></div></div>
<div class="pair"><p class="term-name" id="c-off">Button that is off</p><div class="set three" role="group" aria-labelledby="c-off"><button class="btn alone" type="button" disabled>Save</button></div></div>
<div class="pair"><label class="term-name" for="c-field">Field</label><input id="c-field" type="text" placeholder="Find a city" autocomplete="off"></div>
<div class="pair"><label class="term-name" for="c-choice">Choice</label><select id="c-choice"><option>Every day</option><option>On weekdays</option><option>Once</option></select></div>
<div class="pair"><p class="term-name" id="c-side">Side by side</p><div class="set" role="radiogroup" aria-labelledby="c-side"><span class="pick"><input type="radio" name="c-look" id="c-light" checked aria-label="Light"><label for="c-light">Light</label></span><span class="pick"><input type="radio" name="c-look" id="c-dark" aria-label="Dark"><label for="c-dark">Dark</label></span></div></div>
<div class="pair"><p class="term-name">Switch</p><div class="line"><label for="c-switch">Show seconds</label><input class="switch" id="c-switch" type="checkbox" role="switch" aria-label="Show seconds" checked></div></div>
</div>

## Ten rules

1. **One main button.** At most one button on a page has the accent colour. It never takes something away.
2. **Chosen means accent.** What is chosen or on has the accent colour behind it.
3. **One height.** Buttons that belong together have the same size. Colour says which one matters.
4. **Words or a symbol.** Words stand in a button with soft corners. One symbol stands in a circle.
5. **Off looks off.** The background goes, and a thin line stays. Nothing moves and nothing fades away.
6. **A setting is a line.** Its name is on the left. What changes it is at the right edge.
7. **One symbol, one meaning.** A symbol means the same in every app. Its name shows under the pointer.
8. **A press shows at once.** Every control looks different while you press it.
9. **Return and Escape.** Return does the main thing, and Escape leaves.
10. **Waiting has a place.** A control that takes a while says so where it stands. Nothing beside it jumps.

## Which one to take

<table>
<caption>The control for each task</caption>
<thead><tr><th scope="col">Somebody wants to</th><th scope="col">Take</th></tr></thead>
<tbody>
<tr><th scope="row">do something</th><td>a button with words</td></tr>
<tr><th scope="row">play, add or close</th><td>a round button with its symbol</td></tr>
<tr><th scope="row">turn something on or off</th><td>a switch</td></tr>
<tr><th scope="row">choose one of two to five short things</th><td>buttons side by side</td></tr>
<tr><th scope="row">choose one of many</th><td>a choice that opens a list</td></tr>
<tr><th scope="row">set a time</th><td>wheels</td></tr>
<tr><th scope="row">type a name or find something</th><td>a field</td></tr>
<tr><th scope="row">go to another part of an app</th><td>the sidebar, or tabs in a narrow window</td></tr>
</tbody>
</table>

## Sizes

A finger needs room. Whatever you see, you can touch at least 44 by 44 points of it.

<table>
<caption>Sizes in points</caption>
<thead><tr><th scope="col">Control</th><th scope="col">To see</th><th scope="col">To touch</th><th scope="col">Corners</th></tr></thead>
<tbody>
<tr><th scope="row">Button, field or choice</th><td>34 high</td><td>44 high</td><td>8</td></tr>
<tr><th scope="row">Round button</th><td>34</td><td>44 by 44</td><td>circle</td></tr>
<tr><th scope="row">Large round button</th><td>89</td><td>89</td><td>circle</td></tr>
<tr><th scope="row">Switch</th><td>42 by 26</td><td>68 by 52</td><td>round ends</td></tr>
<tr><th scope="row">Tab</th><td>55 high</td><td>55 high</td><td>29</td></tr>
</tbody>
</table>

On a web page, a control is also 44 high to see. The distances between controls follow [the golden ratio](/golden-ratio/).

## States

No state is told by colour alone. A line, a background or a word changes with it.

- **Under the pointer:** the line grows from 1 to 2 points.
- **Pressed:** the background changes, and the line takes the accent colour.
- **Reached with the keyboard:** a line of 2 points in the colour of the text.
- **Not understood:** a field gets a strong red line. Your words stay.

## For developers

The code and every measure are in [beonux-common](https://github.com/beonux/beonux-common). An app takes its controls from there and does not draw its own. A program checks the room for a finger, the sizes and the contrast.
