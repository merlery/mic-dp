# Releasing a new version of mic-dp

The package is published on PyPI as `mic-dp` (https://pypi.org/project/mic-dp). The import name is `mic_dp`.

## One-time setup

1. Create an account on https://pypi.org and ask a current owner to add you under
   Manage > Collaborators of the `mic-dp` project (role Owner or Maintainer).
2. Create an API token on PyPI (Account settings > API tokens), scoped to the project `mic-dp`.
   Keep the token out of the repository. Do not commit a `.pypirc` or `.env` file.

## Release steps

1. Update the version in two places, with the same value: `setup.py` (`version=`) and `mic_dp/__init__.py`
   (`__version__`). PyPI does not accept a version that was uploaded before.
2. Commit the change.
3. Build in a clean environment:

   ```bash
   python -m pip install --upgrade build twine
   rm -rf build dist *.egg-info        # Windows: rmdir /s /q build dist mic_dp.egg-info
   python -m build
   ```

4. Check that the wheel contains the code. This step matters: releases 0.3 to 0.3.2 were uploaded without the
   `mic_dp` package inside, because `mic_dp/__init__.py` was missing.

   ```bash
   python -m zipfile -l dist/mic_dp-*.whl     # must list mic_dp/__init__.py and mic_dp/core.py
   python -m twine check dist/*
   ```

5. Test the wheel in a new virtual environment:

   ```bash
   python -m venv /tmp/mic-dp-test && . /tmp/mic-dp-test/bin/activate
   pip install dist/mic_dp-*.whl
   python -c "import mic_dp; print(mic_dp.__version__); from mic_dp import noise_scaling_MIC"
   ```

6. Upload (user name `__token__`, password: the API token):

   ```bash
   python -m twine upload dist/*
   ```

7. Tag the release and push the tag:

   ```bash
   git tag -a v0.3.3 -m "mic-dp 0.3.3"
   git push origin main v0.3.3
   ```

8. Install from PyPI in a new environment and repeat the import test: `pip install mic-dp==0.3.3`.
