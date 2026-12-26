# Design notes

- Preserve input data; operations should not mutate caller-owned frames.
- Report missingness; never silently impute missing values.
- Arabic normalization is a matching aid, not entity resolution.
- The package is local-first and makes no network requests.
- APIs should remain small and composable.

## Limitations
- Coordinate checks use numeric ranges and optional rectangular bounding boxes, not official administrative borders.
- Duplicate detection is key-based; fuzzy matching is out of scope for the MVP.
- Normalization needs broader review across dialects and orthographic conventions.
- HTML output is a compact quality summary, not a full exploratory analysis report.
