# Awesome GeoContext [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of projects that read, write, or are built on **[GeoContext](https://geocontext.info)** 

This list collects the tools that **produce** that format, the engine and spec that **consume** it, and real maps published with it. Contributions welcome — see [Contributing](#contributing).

## Contents

- [The engine and format spec](#the-engine-and-format-spec)
- [Authoring and editing tools](#authoring-and-editing-tools)
- [Maps and datasets in the wild](#maps-and-datasets-in-the-wild)
- [Contributing](#contributing)
- [License](#license)

## The engine and format spec

The core that turns a `geocontext.json` into a map, and the specification that defines it.

- [geocontext-front](https://github.com/ohm-geocontext/geocontext-front) — The GeoContext engine: it reads a `geocontext.json` from any public GitHub repo (served over jsDelivr) and renders an interactive, plugin-driven map. Every basemap and data format is a small library contributors can add. Apache-2.0.
- [Format specification — `FORMAT.md`](https://github.com/ohm-geocontext/geocontext-front/blob/rewrite/angular-latest/FORMAT.md) — The complete `geocontext.json` schema: top-level fields, datasource types, layer types, backgrounds, DEM/terrain, and `detail` panels with media.
- [geocontext.info](https://geocontext.info) — Project home: the idea behind GeoContext, a copy-paste quick start, and links to the viewer and spec.
- [Live viewer](https://www.openhistorymap.org/geocontext-front/) — The hosted engine. Open any public repo's map at `…/geocontext-front/<user>/<repo>/map`.

## Authoring and editing tools

Tools that write the format, so you don't have to hand-edit JSON.

- [geocontext-app](https://github.com/ohm-geocontext/geocontext-app) — A cross-platform desktop editor (Tauri v2 + SvelteKit) for GeoContext repositories: forms for datasources and layers, GeoJSON and Shapefile import, a live MapLibre preview, inline validation against the spec, and one-click GitHub sync.
- [geocontext-qgis](https://github.com/ohm-geocontext/geocontext-qgis) — The "GeoContext Sync" QGIS plugin: export the current map view as `gcx.json` + `datasets/*.geojson` and save it locally or push it straight to a GitHub repository via system git. GPL-3.0. ([QGIS plugin listing](https://plugins.qgis.org/plugins/geocontext_qgis/))
- [geocontextcreator](https://github.com/openhistorymap/geocontextcreator) — A QGIS plugin for authoring GeoContext map definitions from a QGIS project.
- [qgis2geocontext](https://github.com/openhistorymap/qgis2geocontext) — A QGIS plugin that exports a map to a self-contained OpenLayers/Leaflet webmap. *(Predecessor of the GeoContext Sync plugin.)*

## Maps and datasets in the wild

Public repositories that publish a `geocontext.json` / `gcx.json` and render as a live map.

- [Archeolucia/theatres](https://github.com/Archeolucia/theatres) - Ancient theatres mapped from a `gcx.json` repository; the engine's official worked example. [Open the map ›](https://geocontext.info/geocontext-front/Archeolucia/theatres/map)
- [Domasław 10/11/12 and Chrzanów 4](https://github.com/openhistorymap/domaslaw) — A Lusatian Urnfield cemetery near Wrocław rebuilt from its open 2022 source catalogue (IAE PAN, CC BY-SA 3.0 PL): 1,548 features on a schematic excavation-grid plan, with catalogue cards, 999 plates and a Storybook narration. [Open the map ›](https://geocontext.info/geocontext-front/openhistorymap/domaslaw/map)
- [Gazetteer of Markets and Fairs in England and Wales to 1516](https://github.com/openhistorymap/gazetteer-markets-fairs) — Samantha Letters' gazetteer (Centre for Metropolitan History, IHR; CC BY 4.0) recovered from its 2013 website: 2,415 places and 5,531 markets and fairs mapped from their National Grid references, with a Storybook narration. [Open the map ›](https://geocontext.info/geocontext-front/openhistorymap/gazetteer-markets-fairs/map)
- [Valle Trebba](https://github.com/openhistorymap/valle_trebba) - The Ferrara University excavation of the Valle Trebba. [Open the map ›](https://geocontext.info/geocontext-front/openhistorymap/valle_trebba/map)
- **Your map here.** Published a `geocontext.json`? Add it — see [Contributing](#contributing).

## Contributing

Contributions are welcome! Please read the [contribution guidelines](CONTRIBUTING.md) first.

In short: open a pull request that adds your entry to the right section, keep entries alphabetical-ish within a section, and use the format `- [Name](url) — Description.`. Every map listed under *Maps and datasets in the wild* should point at a **public** repository that contains a working `geocontext.json` or `gcx.json`.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the contributors to this list have waived all copyright and related or neighboring rights to this work. See [`LICENSE`](LICENSE).
