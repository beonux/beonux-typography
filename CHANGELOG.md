# Changelog

## [0.0.1] - Unreleased

### Highlights

* **Fonts to try and to take**: set your own words in each Beonux font, then download it with its licence.
* **Rules with reasons**: sizes, spaces and colours follow the golden ratio, and Lean checks them.
* **Controls you can use on the page**: how the buttons, fields and switches of Beonux look and answer, in light and dark.

### Changes

- The accent by day is a shade darker, and quiet text by night a shade lighter, as in the system and all apps. Screens with wide colours get the same accents, and a test holds them to 7:1.
- In the opening one row of ten windows glides through the laptop and the display to its end and back, as on all our sites. A window that the laptop cuts goes on at the edge of the display.
- The pages stand on a plain ground, in the colours of the other sites. Lean holds each pair of colours against 7:1 for text and 3:1 for lines.
- The fonts are those of beonux-fonts fe578b0. Text that moves from Inter to Beonux Sans keeps its line breaks.
- A release is described in the layout of the organisation: highlights, changes, checksums.
- Give the controls of this site the same look as those of beonux.com: a press shows as a line in the accent, and the keyboard as a line in the colour of the text.
- Check the form of every page with `make links`.
- First version of the site: eight pages in English and French.
- Show how the controls of Beonux work, on a page with real ones to try. A test holds their distances and sizes.
- Open like beonux.com: header, title, button and computers have the same sizes and places on all four sites, so nothing jumps between them. A test holds the places at five window sizes.
- Say it shorter: "Free fonts, easy to read." and "Des polices libres et lisibles."
- Get ready for Cloudflare: a page for lost visitors in both languages, security headers, a security contact, and no empty copies of feeds and lists.
- Publish with a workflow: a preview for a pull request, the live site from main only. The tool is wrangler 4.173.1, locked with every package it brings.
- Refuse to go online while a picture is missing on cloudcdn.pro (`make live-pictures`).
- Make every entry of the opened menu wide enough for a finger, and check the open menu on every page.
- Keep the moving picture of the opening whole in every window, from a large display to a small phone. A check measures it.
- Link to the credits of the photographers in the footer.
- Show and offer Beonux Serif, and six weights of Beonux Sans Mono with italics.
- Give links and quiet text more contrast in light and dark, so that text reaches 7 to 1 on every background picture.
- Check sizes, spaces and colours with Lean, and run every line of the Python programs in a test. Follow standards v0.0.27.
- Run every part of the scripts in a test, in Chrome, and measure them.
- Escape closes the search and keeps the words; a second Escape empties the field.
- Make the last link of every page large enough for a finger.
- Write the README in the form that all Beonux repositories share, with the list of them.
- Show the folded parts closed from the start on a phone, so that the page no longer jumps while it loads.
- Offer the fonts for a computer as TrueType files and in one ZIP, each with its licence.
- Start with what people come for: a title that says what it is, and buttons to try and to download the fonts.
- Load a small file with Latin letters first. A text page now loads about 140 KB of fonts instead of about 700 KB.
- Until a font arrives, use one of the computer that is as wide, so that lines stay where they are.
- Make links in tables large enough for a finger, and name each table after its heading, in the language of the page.
- Open with the banner that beonux.com, the wiki and the press room share: the headline, two buttons, and the laptop with its display.
- Use the lighter Periwinkle of the other sites on dark pages, `#ACB2FF`.
- Follow the links between our own files and look for one version in all places, in `make check`. Add a citation, hooks and a container for editors.
- Give every benchmark a limit. A figure over it fails, here and in CI.
- Explain the site in `docs/`: how to use and write it, how it is built, what was decided, what comes from elsewhere, and how to check a signature.
- Make releases that anybody can build again: the site as one archive, its checksums, and a record of who built it. A trial runs on every change of the build.
- Hold every function to the limits of the standards, and the number of packages to what it is.
