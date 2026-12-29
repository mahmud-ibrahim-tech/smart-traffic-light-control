# Third-party notices and dependency review

Review date: 29 December 2026.

This repository contains the project's own source and generated assets plus references to external libraries. Dependencies are installed separately via requirements.txt; this does not transfer their copyright to Mahmud Ibrahim.

## Principal dependencies

Library | Upstream license information (not exact wheel clearance) | Source
--- | --- | ---
streamlit | Apache-2.0 | https://github.com/streamlit/streamlit/blob/develop/lib/pyproject.toml
pandas | BSD-3-Clause | https://github.com/pandas-dev/pandas/blob/main/LICENSE

Python standard library components remain governed by their applicable license. GitHub Actions checkout/setup-python and the GitHub/Streamlit hosting services are external services and retain their own terms.

## Declared requirements

```text
altair==6.4.0
anyio==4.16.0
attrs==26.1.0
certifi==2026.11.20
charset-normalizer==3.5.3
click==8.5.1
h11==0.16.0
idna==3.22
itsdangerous==2.2.0
Jinja2==3.1.6
jsonschema==4.26.0
jsonschema-specifications==2025.9.1
MarkupSafe==3.0.4
narwhals==2.31.0
numpy==2.5.5
packaging==26.4
pandas==3.1.2
pillow==13.0.0
protobuf==7.37.1
pyarrow==26.0.1
pydeck==0.9.4
python-dateutil==4.0.0
python-multipart==0.0.37
referencing==0.37.0
requests==2.34.2
rpds-py==2026.9.1
starlette==1.11.2
streamlit==1.69.0
typing_extensions==4.16.0
tzdata==2026.6
urllib3==2.8.1
uvicorn==0.58.0
watchdog==7.1.1
websockets==17.4
```

All declared, transitive and bundled package license terms must be reviewed for the actual resolved versions/platform before distribution of binaries, containers, or commercial use. Some wheels include components under additional licenses. Retain all required notices. Run `python scripts/license_inventory.py` in the installed environment to list metadata, then inspect the corresponding license files; UNKNOWN or ambiguous declarations are not approved automatically. This report does not certify third-party compliance. See [source and asset record](SOURCE_PROVENANCE.md).

Hosted application: [data handling notice](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/privacy.html) · [Streamlit provider privacy notice](https://streamlit.io/privacy-policy).

## Reproducible CI inventory — 29 December 2026

The installed-package metadata is recorded in [DEPENDENCY_LICENSES.tsv](DEPENDENCY_LICENSES.tsv) (CI job 162173053848; 35 distributions, including CI tooling). Installation and `pip check` passed. This is a point-in-time environment inventory, not a rights clearance. In particular certifi declares MPL-2.0; retain its applicable notices and review file-level source obligations if distributing modified covered files or bundled artifacts. Streamlit declares Apache-2.0, but the simple filename scan detected zero license files in the installed distribution; consult upstream license and notices before redistributing. NumPy, pandas and other binary wheels may carry additional bundled terms. Do not publish a container or copied dependency bundle without checking these terms and preserving all required notices. No project license is changed by this inventory.
