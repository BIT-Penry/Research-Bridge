"""Build a new vault ZIP from reviewed files and pinned upstream releases."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import io
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "Research Bridge/"
VERSION = "1.1.1"
FOLDERS = ("Excalidraw", "收件箱", "论文笔记", "调研报告", "闲谈杂记/日常笔记")
PLUGINS = json.loads((ROOT / "plugins.lock.json").read_bytes())


def verify(data, digest, path):
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"Checksum mismatch in {path}")
    return data


def load_plugin(item, cache):
    key, spec = item
    repo, version = spec["repo"], spec["version"]
    if not (re.fullmatch(r"[\w.-]+/[\w.-]+", repo) and
            re.fullmatch(r"\d+\.\d+\.\d+", version) and re.fullmatch(r"[\w-]+", key)):
        raise ValueError(key)
    files = {}
    for name, digest in spec["files"].items():
        if name not in {"main.js", "manifest.json", "styles.css"}:
            raise ValueError(name)
        if cache:
            data = (cache / key / name).read_bytes()
        else:
            url = f"https://github.com/{repo}/releases/download/{version}/{name}"
            request = Request(url, headers={"User-Agent": "Research-Bridge/" + VERSION})
            with urlopen(request, timeout=120) as response:
                data = response.read(32 * 1024 * 1024)
        files[name] = verify(data, digest, key + "/" + name)
    manifest = json.loads(files["manifest.json"])
    if manifest["id"] != key or manifest["version"] != version or not files["main.js"]:
        raise ValueError(f"Invalid release for {key}")
    return {f".obsidian/plugins/{key}/{name}": data for name, data in files.items()}


def build(cache):
    # Never include unreviewed vault files, even if someone opened template/ in Obsidian.
    files = {}
    for path, digest in json.loads((ROOT / "vault.lock.json").read_bytes()).items():
        source = ROOT / path
        if not source.resolve().is_relative_to(ROOT) or source.is_symlink():
            raise ValueError(path)
        data = verify(source.read_bytes(), digest, path)
        if path.startswith("template/"):
            name = path[len("template/"):]
        else:
            name = "附件/许可/" + path
            if path == "THIRD-PARTY.md":
                data = data.replace(b"(template/.obsidian/", b"(../../.obsidian/")
        files[name] = data
    local = ".obsidian/plugins/research-day-night/"
    if (json.loads(files[local + "manifest.json"])["id"] != "research-day-night"
            or not files[local + "main.js"] or not files[local + "styles.css"]):
        raise ValueError("Invalid bundled day/night plugin")
    enabled = set(json.loads(files[".obsidian/community-plugins.json"]))
    if enabled != set(PLUGINS) | {"research-day-night"}:
        raise ValueError("Community plugins and lock file disagree")
    with ThreadPoolExecutor(max_workers=4) as pool:
        for plugin in pool.map(lambda item: load_plugin(item, cache), PLUGINS.items()):
            files.update(plugin)
    for folder in FOLDERS:
        files[folder + "/"] = b""
    buffer = io.BytesIO()
    with ZipFile(buffer, "w") as archive:
        for name, data in sorted(files.items()):
            info = ZipInfo(PREFIX + name)
            info.create_system = 3
            info.external_attr = (0o40755 << 16 | 0x10) if name.endswith("/") else 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=6)
    with ZipFile(buffer) as archive:
        if archive.testzip():
            raise ValueError("ZIP integrity check failed")
    path = ROOT / "dist" / f"Research-Bridge-{VERSION}.zip"
    path.parent.mkdir(exist_ok=True)
    path.write_bytes(buffer.getvalue())
    checksum = sha256(buffer.getvalue()).hexdigest()
    (path.parent / "SHA256SUMS.txt").write_text(f"{checksum}  {path.name}\n", encoding="utf-8")
    print(f"{len(PLUGINS)} community plugins + 1 local plugin, {len(files)} entries, SHA256 {checksum}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, help="Offline directory with <plugin-id>/<release-file>")
    build(parser.parse_args().cache)

