# Changelog

Each update the Windows installer delivers has a higher version, so it installs over the old one as an upgrade. Your data in `%LOCALAPPDATA%\Workflow Hub` is kept.

## 0.5.0

- **Stylised parts:** cel shading with heavy ink outlines on every part and board, and more detail: printed labels (SG90, MG996R, HC-SR04, L298N, OLED…), servo horn holes and screws, heatsink fins and terminal screws on the L298N, a vented grille on the DHT22, mounting holes, and the buzzer as a small module with its own header.
- **Jumper wires:** every wire now sits in a plug on each pin (standing up on headers, pointing out of a part's side) and runs in one smooth outlined arch between them, lifted over anything in its way.
- **Frosted glass theme:** a third theme next to light and dark. Panels are clear, untinted frosted glass with a thin light edge and white buttons, and the app window turns to acrylic so your desktop wallpaper shows through and supplies all the colour. Switch it with the theme button at the bottom of the sidebar (light → dark → glass). On Windows versions without acrylic, the glass sits on a plain dark background. Text on white selections, badges and ticks is dark so it stays readable, and the page behind a pop-up no longer shows through it.
- **Project menu:** the “…” menu now opens on top of the cards below it, in every theme.

## 0.4.1

- **Fullscreen viewer:** a fullscreen button on the 3D bench and the schematic fills the screen with the view. Esc or the button returns. Switching between Board, Project and Schematic stays fullscreen.
- **Roomier Wiring tab:** Overview and pins.h now sit in two wide cards under the 3D view (board facts beside warnings and parts), and the side panel keeps Wires and Pinout with more width. Clicking a part shows its pins in the side panel.

## 0.4.0

- **New Wiring tab in real 3D:** your board and parts on a drawing-board bench, with the real wires from your project as cables in space.
  - **Fills the window:** the bench runs to the bottom of the window and across its full width, the parts fill the view, and the bench stays in place while you scroll the side panel.
  - **Free camera:** drag to orbit, right-drag to move, scroll or pinch to zoom. Buttons turn the bench by 90°, zoom, and jump to an angled, top or front view.
  - **Click any part** (or its name tag) for a close-up: the camera flies to it, the other parts fade, and every pin is labelled with the board pin it goes to and its signal name. **Back to bench** returns to where you were.
  - **Board view** explains the board with callout cards (USB, chip, pin rows, buttons). Hover any pin to see what it can do and what's wired to it.
  - **Project view** places every part around the board without overlaps. Name tags never cover a part or another tag, at any angle or zoom.
  - **Schematic view:** a clean circuit drawing next to Board and Project, in the style of Tinkercad's. The board is a chip block, parts are drawn as symbols (button, buzzer, motor) or labelled blocks, wires run straight with right-angle bends and never cross the board, and an I²C bus is drawn as one line with junction dots. Power and ground pins get the usual arrow and ground symbols. Click a wire to trace it, click a part to see its pins, drag to move, scroll to zoom.
  - **Wires never pass through parts:** each cable leaves its pin, climbs over anything in its way and drops straight onto the board pin. A pin on the far side of a part has its lead wrapped around the part, like a real cable.
  - **Move a wire:** click it, then click the pin you want; pins.h updates. The pin picker works in the Wires panel and in a part's pin list.
  - **Pin names:** analog pins on Arduino boards read A4 instead of DA4.
  - **Side panel:** Overview (board facts, warnings, parts, or the selected part's pins), Pinout, Wires and pins.h.
  - **All four boards** and 15 parts have 3D models, kept as data in the board files and handbook chapters. Computers without WebGL get the flat angled drawing instead.
- **I²C pins stay free for I²C parts:** new wires no longer land on SDA/SCL (GPIO 21/22 on the ESP32) unless nothing else is free. A plain signal already on a bus pin gets its own warning that says where to move it; I²C parts sharing the bus are fine.

## 0.3.0

- **Automatic updates:** when a new version is out, a banner offers **Install and restart**; one click downloads it, checks its signature, installs and reopens the app. **Settings → Updates** shows your version and checks on demand.
- This is the last version you install by hand.

## 0.2.0

- **Docs page:** official doc sites (Arduino, ESP32 Arduino core, PlatformIO, Expo, React Native, Supabase, Next.js, Tauri) read live in a hub window. **Find pages** searches them online for free and one small Haiku call picks the best 3-5 pages. Save any page for Ask docs.
- **New project** shows the docs for the board or stack you pick.
- **Docs bar** on every project: the docs for its board, parts and stack, updated as you add parts.
- The Supabase starter snippet now ships with the app.

## 0.1.0

- First Windows installer: roadmap sessions 1-12, Start menu app with a bundled engine (no Python needed).
