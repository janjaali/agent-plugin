"""Fails when the plugin version differs between the places that name it.

plugin.json is the reference. The Copilot CLI marketplace file must repeat its
version. The Claude Code marketplace file may leave versions out, but any it
sets must match. A release tag, when passed as the first argument, must be the
version prefixed by "v".
"""
import json
import re
import sys


def load(path):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def marketplace_versions(path):
    marketplace = load(path)
    yield f"{path} metadata.version", marketplace["metadata"].get("version")
    for index, plugin in enumerate(marketplace["plugins"]):
        yield f"{path} plugins[{index}].version", plugin.get("version")


version = load("plugin.json")["version"]
errors = []

if not re.fullmatch(r"\d+\.\d+\.\d+", version):
    errors.append(f"plugin.json version {version!r} is not MAJOR.MINOR.PATCH")

for place, found in marketplace_versions(".github/plugin/marketplace.json"):
    if found != version:
        errors.append(f"{place} is {found!r}, expected {version!r}")

for place, found in marketplace_versions(".claude-plugin/marketplace.json"):
    if found is not None and found != version:
        errors.append(f"{place} is {found!r}, expected {version!r}")

if len(sys.argv) > 1 and sys.argv[1] != f"v{version}":
    errors.append(f"tag is {sys.argv[1]!r}, expected 'v{version}'")

for error in errors:
    print(f"::error::{error}")

if errors:
    sys.exit(1)

print(f"All versions are {version}.")
