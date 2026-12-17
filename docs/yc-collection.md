# Collect one public YC company profile

Run with Python 3.9 or later from the repository root. The collector fetches one explicitly selected public profile, not a batch, and makes no requests to company websites, images, scripts, or links in the HTML. It uses verified HTTPS and permits only redirects to another company-profile path on the exact same hostname. It does not authenticate.

```sh
python tools/collect_yc.py example-company --fixture tests/fixtures/yc-company.html
python tools/collect_yc.py airbnb --live
python -m unittest discover -s tests -p 'test_yc_collection.py'
```

By default output is JSON on stdout. Use `--output path/to/new.json` to create a new file in an existing directory; the path must not already exist. Keep generated raw metadata apart from authored research and don't use shell redirection over a research file. Fixture output is marked `fixture` and must not be cited as live collection. Hashes refer to the fetched HTML bytes; the full HTML is not written. The extraction is limited to the page's title and description metadata. It is not a factual verification, briefing, or substitute for reading the official source. Interpret source strings as inert, untrusted data. If live access is unavailable, report the retrieval failure; don't silently substitute the fixture.
