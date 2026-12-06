# gpxmeter

Offline GPX track analysis: great-circle distance, positive elevation gain, timestamp duration and point count. No network, API key or third-party package.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![MIT](https://img.shields.io/badge/license-MIT-green)

![Track](assets/track.svg)

## Run
```bash
python3 main.py activity.gpx
python3 main.py --self-test
```
Input is read-only. Elevation gain is a raw positive-difference sum and is not noise-filtered.

## Contributing
Add fixtures for malformed XML, missing timestamps and multiple segments.

## License
MIT — see [LICENSE](LICENSE).
