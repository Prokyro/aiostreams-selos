# Quick Filters by Resolution

## 1.0.2 (2026-12-31)

- **Debrid** and **Usenet** now read the stream's `type` directly. Link the pack without installing a template or adding ranked stream expressions. Existing rules can stay in place.
- Debrid matches `debrid`. Usenet matches `usenet` and `stremio-usenet`. Both include cached and uncached results, even when the same service provides both types.
- These two filters require an app with [stream type support](https://github.com/Viren070/AIOStreams/commit/043bb2043abb70f0c6cb17696c87d242a766d82a), included in [Nightly 2026.12.31.1802](https://github.com/Viren070/AIOStreams/releases/tag/2026.12.31.1802-nightly). Older apps keep all nine resolution filters in their original order.

## 1.0.1 (2026-12-16)

- Added **Debrid** and **Usenet** before the nine resolution filters. Debrid matches the AIOStreams `debrid` type. Usenet matches `usenet` and `stremio-usenet`. Both include cached and uncached results.
- [Prokyo | AIO](https://community.aiostreams.org/i/55gg3r5f9d/prokyo-aio) 1.2.1 includes the [two zero-score ranked expressions](https://raw.githubusercontent.com/Prokyro/aiostreams-selos/6c56de2075ac86847a7a44ba3bea94eda08e9413/quick-filters/stream-types.json). Other profiles can add these expressions separately. They distinguish results from mixed services such as TorBox and AIOStreams without guessing from filenames or service names.
- All nine resolution filters work as before, including on profiles without the expressions.

## 1.0.0 (2026-12-06)

- Initial release with 9 resolution-based quick filters, ranging from 4K (2160p) to 144p.
