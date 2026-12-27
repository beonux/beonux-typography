title: Use the fonts in your app | Beonux Typography
description: Short examples for the web, GTK and Qt. Set the Beonux fonts, let letters adapt to their size, and keep changing numbers still.
crumb: In your app
headline: Use the fonts in your app
lead: On Beonux, the fonts are already there. Name them, choose a style, and you are done.
---
## On the web

Load the font, then let the browser adapt the letters to their size.

```css
@font-face {
  font-family: "Beonux Sans";
  src: url("beonux-sans.woff2") format("woff2");
  font-weight: 100 900;
}

body {
  font: 400 1rem/1.6 "Beonux Sans", system-ui, sans-serif;
  font-optical-sizing: auto;
}

h1 { font-family: "Beonux Display", "Beonux Sans", sans-serif; }
.clock { font-variant-numeric: tabular-nums; }
```

Use `rem` for sizes. Your text then follows the size people chose in their browser.

## In a GTK app

GTK adapts the letters to their size by itself. You only name the font.

```css
window { font-family: "Beonux Sans"; font-size: 13px; }
.page-title { font-family: "Beonux Display", "Beonux Sans"; font-size: 29px; font-weight: 700; }
.clock { font-feature-settings: "tnum"; }
```

## In a Qt app

On Linux, Qt does not adapt the letters by itself. For text of 21 px and above in Beonux Sans, set the size of the letters yourself.

```qml
Text {
    font.family: "Beonux Sans"
    font.pixelSize: 21
    font.variableAxes: ({ "opsz": 21 })
}
```

The value goes from 14 to 32. Above 32 px, keep 32. Beonux Display does not need this.

For a clock or a counter, add equal figures:

```qml
font.features: ({ "tnum": 1 })
```

## Check your work

- Look at every window in Dusk and in Porcelain.
- Set the largest text size. Nothing is cut, nothing overlaps.
- Try a long language, such as German.
- Look for x in your titles. In Beonux Display it has four arms.
