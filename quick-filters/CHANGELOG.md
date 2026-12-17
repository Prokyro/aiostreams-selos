# Quick Filters by Resolution

## 1.0.1 (2026-12-16)

- Added **Debrid** and **Usenet** before the nine resolution filters. Debrid matches the AIOStreams `debrid` type. Usenet matches `usenet` and `stremio-usenet`. Both include cached and uncached results.
- [Prokyo | AIO](https://community.aiostreams.org/i/55gg3r5f9d/prokyo-aio) 1.2.1 includes the [two zero-score ranked expressions](https://raw.githubusercontent.com/Prokyro/aiostreams-selos/main/quick-filters/stream-types.json). Other profiles can add these expressions separately. They distinguish results from mixed services such as TorBox and AIOStreams without guessing from filenames or service names.
- All nine resolution filters work as before, including on profiles without the expressions.

## 1.0.0 (2026-12-06)

- Initial release with 9 resolution-based quick filters, ranging from 4K (2160p) to 144p.
