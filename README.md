<div align="center">

# 🌌 Milky Way Explorer

**[Open the live site → milky-way-explorer.pages.dev](https://milky-way-explorer.pages.dev)**

[![License: MIT](https://img.shields.io/badge/license-MIT-yellow.svg)](LICENSE)

### Zoom from the Space Station to the Milky Way and the galaxies beyond, all in one 3D view.

<a href="https://milky-way-explorer.pages.dev"><img src="docs/images/galaxy.jpg" alt="The Milky Way seen from above, with its spiral arms, its bright centre and a marker for the Sun" width="900"></a>

Sister project of **[Comet Tracker](https://github.com/celticwebdesign/Comet-Tracker)** and **[Sol Eclipse Tracker](https://github.com/celticwebdesign/Sol-Eclipse-Tracker)**.

</div>

---

## What it does

- **One continuous zoom.** Planets and moons, nearby stars, the whole Milky Way, then the galaxies around it.
- **Click or search for anything** to fly there and read about it.
- **Guided tour** through the highlights.
- **Constellations in 3D.** 36 figures, seen from Earth or from the side, where their stars turn out to be nowhere near each other.
- **Real satellites.** The Space Station, Hubble, Tiangong, GPS and geostationary satellites, placed from current tracking data.
- **Space probes** such as Voyager and James Webb, on their NASA/JPL paths.
- **Tonight's sky.** Choose your town to see the stars, planets, Moon and satellites above you, and when the Space Station passes over. Your town is kept in your browser only.
- **Follow my phone.** In Tonight's sky on a phone, the view turns to wherever you point it, with directions to anything you pick from the list.
- **Camera.** Also on a phone: constellation lines, names and planets drawn over what the camera sees. The picture never leaves the phone.
- **Meteor showers.** The 11 main showers of the year: when each one peaks, the best time to look and how many to expect from your town.
- **Red light.** Turns the whole page red, to protect your night vision outside.
- **Sizes compared.** Planets, moons, stars, galaxies and spacecraft side by side at one scale, in ready-made line-ups or any two you choose.
- **Time control.** Run time forwards or back and watch everything move.

<img src="docs/images/tonight.jpg" alt="Tonight's sky from London at 05:42, with the International Space Station crossing Hercules and a panel giving the times of the pass" width="900">

## Run it on your computer

It is one file, `index.html`, with nothing to install. It needs an internet connection for Three.js, satellite.js and the font.

```bash
python3 -m http.server 8347 --bind 127.0.0.1
```

Then open <http://localhost:8347>.

## How it is hosted

Cloudflare Pages redeploys the live site on every push to `main`:

| Setting | Value |
|---|---|
| Framework preset | None |
| Build command | `mkdir -p dist && cp index.html LICENSE-d3-celestial.txt dist/` |
| Build output directory | `dist` |

## Satellite data

Satellites are only placed for about 10 days either side of their tracking data in low orbits, and 30 days for GPS and geostationary ones. The live site fetches newer data from CelesTrak by itself. `refresh-satellites.py` updates the set built into the page, which is used when that fetch isn't possible.

## How accurate is it?

| Check | Result |
|---|---|
| Hubble's direction from two cities, against JPL Horizons, over 3 days | within 0.003° |
| Space Station passes over London, against NASA's published path, over 9 days | within about 15 seconds |
| Moon's direction from four cities, 1905 to 2049, against JPL Horizons | within 0.08° |
| Planets, same test | within about 0.02° |
| Meteor shower peaks in five years from 1901 to 2049, against Comet Tracker | within 8 minutes |

Meteor rates are for the peak night under a very dark sky, so expect fewer. Satellite brightness is a rough estimate. The place of the Moon and Mars orbiters along their orbits is illustrative.

## Credits

- Planet, moon and spacecraft positions: [NASA/JPL Horizons](https://ssd.jpl.nasa.gov/horizons/)
- Satellite tracking data: US Space Force, through [CelesTrak](https://celestrak.org)
- Constellation data: [d3-celestial](https://github.com/ofrohn/d3-celestial) ([licence](LICENSE-d3-celestial.txt))
- Star details: SIMBAD, CDS Strasbourg
- Meteor showers: [International Meteor Organization](https://www.imo.net), 2026 Meteor Shower Calendar
- Widths of stars and spacecraft: Wikipedia
- Built with [Three.js](https://threejs.org) and [satellite.js](https://github.com/shashwatak/satellite-js)

## Licence

[MIT](LICENSE) for the code. The constellation data keeps its own licence, in [LICENSE-d3-celestial.txt](LICENSE-d3-celestial.txt).
