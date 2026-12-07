# england-river-levels

A tiny Git scraper for up to 100 current river-level measurements from the
Environment Agency. This is a sample from the API, not a complete census;
Git history records changes in `data/latest.json`.

Run locally with `python scrape.py`. Run tests with
`python -m unittest discover -s tests -v`. GitHub Actions refreshes the
snapshot every six hours and can also be started manually.

Source: [Environment Agency flood monitoring API](https://environment.data.gov.uk/flood-monitoring/doc/reference).
Data is published under the Open Government Licence.
