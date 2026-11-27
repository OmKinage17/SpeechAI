"""Read-only dataset audit; writes only the four named audit results.

Runtime dependencies: Python standard library and soundfile. No model imports,
checkpoint deserialization, audio decoding, inference, or original-file writes.
"""
from __future__ import annotations

import ast
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import re
import statistics
from collections import Counter, defaultdict
from datetime import datetime, timezone

import soundfile as sf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "model_evaluation" / "results"
PARAMS = "wpm filler_count stammer_count pause_count clarity wer".split()
AUDIO = {".wav", ".flac", ".mp3", ".ogg", ".opus", ".m4a", ".aac", ".aiff", ".aif", ".wma", ".webm"}
EXCLUDE = {"node_modules", "venv", ".venv", "env", "__pycache__", ".git", ".cache", "cache", "caches", "dist", "build", ".next", ".pytest_cache", ".mypy_cache", "site-packages"}
ALIASES = {"archive (8)": "UCLASS Stuttered Speech Clips (SEP-28k Format)", "archive (9)": "Libri_Stutter", "archive (10)": "Stuttering Events in Podcasts Dataset (SEP-28k)"}


def files(root):
    for parent, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d.lower() not in EXCLUDE and not Path(parent, d).is_symlink())
        for name in sorted(names):
            yield Path(parent, name)


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write_csv(name, rows, columns):
    with (OUT / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def permutation(n, seed=42):
    """NumPy legacy RandomState MT19937 + randomkit interval Fisher-Yates.

    sklearn ShuffleSplit uses this permutation, then ceil(n * .2) validation
    indices followed by the training indices. Python random.shuffle differs.
    """
    state = [seed]
    for i in range(1, 624):
        state.append((1812433253 * (state[-1] ^ (state[-1] >> 30)) + i) & 0xffffffff)
    pos = 624

    def uint32():
        nonlocal pos
        if pos == 624:
            for i in range(624):
                y = (state[i] & 0x80000000) | (state[(i + 1) % 624] & 0x7fffffff)
                state[i] = state[(i + 397) % 624] ^ (y >> 1) ^ (0x9908b0df if y & 1 else 0)
            pos = 0
        y = state[pos]
        pos += 1
        y ^= y >> 11
        y ^= (y << 7) & 0x9d2c5680
        y ^= (y << 15) & 0xefc60000
        return (y ^ (y >> 18)) & 0xffffffff

    result = list(range(n))
    for i in range(n - 1, 0, -1):
        mask = (1 << i.bit_length()) - 1
        j = uint32() & mask
        while j > i:
            j = uint32() & mask
        result[i], result[j] = result[j], result[i]
    return result


def identifiers(relative):
    stem = Path(relative).stem
    lower = relative.lower()
    if "uclass" in lower or "archive (8)" in lower:
        match = re.fullmatch(r"(.+)_(?:dysfluent|fluent)_\d+", stem, re.I)
        recording = match[1] if match else ""
        speaker = re.match(r"^([MF]_\d+)(?:_|$)", recording, re.I)
        return "UCLASS", "UCLASS:" + speaker[1] if speaker else "", "UCLASS:" + recording if recording else ""
    if "libri" in lower or "archive (9)" in lower:
        match = re.fullmatch(r"(\d+)-(\d+)-(\d+)", stem)
        return "LibriStutter", "Libri:" + match[1] if match else "", "Libri:" + match[1] + ":" + match[2] if match else ""
    if "podcast" in lower or "archive (10)" in lower:
        match = re.fullmatch(r"(.+)_(\d+)_(\d+)", stem)
        return "SEP-28k", "", "SEP:" + match[1] + ":" + match[2] if match else ""
    return "unknown", "", ""


def main():
    config = json.loads((ROOT / "model_evaluation/config.json").read_text())
    base = ROOT / "model_evaluation"
    data = (base / config["data_dir"]).resolve()
    metadata = data / config["metadata_file"]
    scaler_path = (base / config["scaler"]).resolve()
    checkpoint = (base / config["checkpoint"]).resolve()
    manifest = OUT / "validation_split_manifest.csv"

    def snapshot():
        paths = {metadata, scaler_path, checkpoint}
        paths.update(files(ROOT / "checkpoints"))
        for folder in ("frontend", "backend", "speech_scoring_model"):
            paths.update(p for p in files(ROOT / folder) if p.suffix.lower() not in AUDIO and p.suffix.lower() not in {".pyc", ".pyo"})
        paths.update(p for p in files(data) if p.suffix.lower() in {".csv", ".json", ".txt"})
        paths.update([manifest] if manifest.exists() else [])
        return {str(p.relative_to(ROOT)): {"bytes": p.stat().st_size, "sha256": digest(p)} for p in sorted(paths)}

    print("Hashing preservation snapshot...", flush=True)
    before = snapshot()
    rows = read_csv(metadata)
    assert permutation(10) == [8, 1, 5, 0, 7, 2, 9, 4, 3, 6], "RandomState compatibility self-check"
    order = permutation(len(rows))
    nval = math.ceil(len(rows) * .2)
    val, train = order[:nval], order[nval:]
    val_set = set(val)
    split = {i: "val" if i in val_set else "train" for i in range(len(rows))}
    labels, issues, groups = [], [], defaultdict(list)
    for i, row in enumerate(rows):
        values, errors = [], []
        for p in PARAMS:
            try:
                value = float(row.get(p, ""))
                if not math.isfinite(value):
                    raise ValueError("nonfinite")
            except (ValueError, TypeError):
                value = None
                errors.append(p)
            values.append(value)
        labels.append(values)
        if not errors:
            groups[tuple(values)].append(i)
        issues.append({"original_index": i, "audio_path": row.get("audio_path", ""), "source_dataset": row.get("source_dataset", ""), "split": split[i], "missing_or_invalid_labels": "|".join(errors), "missing_metadata_fields": "|".join(p for p in ("audio_path", "source_dataset") if not row.get(p, "").strip())})
    scaler = json.loads(scaler_path.read_text())
    checks = {}
    for j, p in enumerate(PARAMS):
        values = [labels[i][j] for i in train]
        if any(v is None for v in values):
            checks[p] = {"match": False, "reason": "invalid training label"}
            continue
        std = statistics.pstdev(values)
        stats = dict(means=statistics.fmean(values), stds=std if std > 1e-6 else 1.0, mins=min(values), maxs=max(values))
        checks[p] = {k: {"computed": v, "stored": scaler.get(k, {}).get(p), "absolute_difference": abs(v - scaler[k][p]) if p in scaler.get(k, {}) else None, "match": p in scaler.get(k, {}) and math.isclose(v, scaler[k][p], rel_tol=0, abs_tol=1e-8)} for k, v in stats.items()}
        checks[p]["match"] = all(item["match"] for item in checks[p].values())

    existing = read_csv(manifest) if manifest.exists() else []
    index_column = "original_index" if existing and "original_index" in existing[0] else "sample_id"
    manifest_check = {"exists": manifest.exists(), "index_column": index_column, "historical_original_manifest_available": False, "ordered_indices_match": [int(r.get(index_column, -1)) for r in existing] == val, "metadata_rows_match": len(existing) == nval and all(all(r.get(k) == rows[i].get(k) for k in rows[i]) for r, i in zip(existing, val))}
    print("Indexing and hashing all dataset audio; reading headers only...", flush=True)
    all_paths = list(files(data))
    by_name = defaultdict(list)
    for p in all_paths:
        by_name[p.name].append(p)

    def resolve(relative):
        direct = data / relative
        if relative and direct.exists():
            return direct, "direct"
        parts = Path(relative).parts
        if parts and parts[0] in ALIASES:
            alias = data / ALIASES[parts[0]] / Path(*parts[1:])
            if alias.exists():
                return alias, "alias"
        matches = by_name[Path(relative).name]
        return (matches[0], "unique_basename") if len(matches) == 1 else (None, "ambiguous_basename" if matches else "missing")

    refs = defaultdict(list)
    for i, row in enumerate(rows):
        path, method = resolve(row.get("audio_path", ""))
        issues[i].update(resolved_audio_path=str(path or ""), resolution=method)
        if path:
            refs[path].append(i)
    audio_paths = sorted({p for p in all_paths if p.suffix.lower() in AUDIO} | set(refs))
    inventory, hashes = [], defaultdict(list)
    overlaps = {"speaker_id": defaultdict(lambda: defaultdict(list)), "recording_id": defaultdict(lambda: defaultdict(list))}
    for number, path in enumerate(audio_paths):
        ids = refs[path]
        dataset, speaker, recording = identifiers(str(path.relative_to(data)))
        entry = dict(audio_path=str(path.relative_to(data)), source_dataset=dataset, metadata_indices="|".join(map(str, ids)), splits="|".join(sorted({split[i] for i in ids})), speaker_id=speaker, recording_id=recording, bytes=path.stat().st_size, sha256="", sample_rate="", channels="", frames="", duration_seconds="", format="", subtype="", header_status="ok", error="")
        try:
            entry["sha256"] = digest(path)
            hashes[entry["sha256"]].append(entry)
        except OSError as exc:
            entry.update(header_status="unreadable", error=str(exc))
        try:
            info = sf.info(str(path))
            entry.update(sample_rate=info.samplerate, channels=info.channels, frames=info.frames, duration_seconds=info.duration, format=info.format, subtype=info.subtype)
            if info.frames <= 0 or info.samplerate <= 0 or info.channels <= 0:
                entry["header_status"] = "empty_or_invalid_header"
        except (RuntimeError, OSError) as exc:
            entry.update(header_status="header_error_or_unsupported_format", error=str(exc))
        inventory.append(entry)
        for field in overlaps:
            if entry[field]:
                for i in ids:
                    overlaps[field][entry[field]][split[i]].append(i)
        for i in ids:
            issues[i].update(header_status=entry["header_status"], speaker_id=speaker, recording_id=recording)
        if (number + 1) % 5000 == 0:
            print(f"Audited {number + 1}/{len(audio_paths)} audio files", flush=True)
    duplicates = []
    cross_groups = 0
    for sha, entries in hashes.items():
        indices = {int(i) for e in entries for i in e["metadata_indices"].split("|") if i}
        cross = {split[i] for i in indices} == {"train", "val"}
        if len(entries) > 1 or len(indices) > 1:
            cross_groups += int(cross)
            duplicates.extend(dict(sha256=sha, audio_path=e["audio_path"], physical_files=len(entries), metadata_rows=len(indices), cross_train_val=cross, metadata_indices=e["metadata_indices"], splits=e["splits"]) for e in entries)
    for issue in issues:
        for key in ("header_status", "speaker_id", "recording_id"):
            issue.setdefault(key, "missing" if key == "header_status" else "")

    source_path = ROOT / "speech_scoring_model/prepare_unified_dataset.py"
    source = source_path.read_text(encoding="utf-8")
    definitions = {node.name: ast.get_source_segment(source, node) for node in ast.parse(source).body if isinstance(node, ast.FunctionDef) and node.name.startswith("process_archive_")}
    mixed = [ids for ids in groups.values() if {split[i] for i in ids} == {"train", "val"}]
    ambiguity = [{"targets": dict(zip(PARAMS, vector)), "rows": len(ids), "train_rows": sum(split[i] == "train" for i in ids), "val_rows": sum(split[i] == "val" for i in ids)} for vector, ids in groups.items() if len(ids) > 1]
    log_assignments = sum(math.log10(math.comb(len(ids), sum(split[i] == "val" for i in ids))) for ids in mixed)
    print("Rehashing preservation snapshot...", flush=True)
    after = snapshot()
    changed = [p for p in sorted(before.keys() | after.keys()) if before.get(p) != after.get(p)]
    report = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "All physical audio files under configured dataset root, including files absent from metadata; headers only, no inference or decoding.",
        "metadata": str(metadata), "metadata_rows": len(rows), "source_counts": dict(Counter(r.get("source_dataset", "") for r in rows)),
        "split": {"seed": 42, "validation_fraction": .2, "train_rows": len(train), "val_rows": len(val), "implementation": "stdlib reproduction of NumPy RandomState MT19937 permutation and sklearn ShuffleSplit", "config_matches": config["random_seed"] == 42 and config["validation_fraction"] == .2, "scaler_statistics": checks, "all_24_statistics_match": all(c["match"] for c in checks.values()), "validation_manifest": manifest_check,
                  "uncertainty": "Scaler statistics corroborate the reconstructed split of CURRENT metadata, not cryptographic proof of original row ordering or historical membership. No original training split manifest is available. Identical six-target vectors may exchange row identities across train/val without changing any scaler statistic. Distinct vectors can also share aggregate moments/extrema; additional ambiguity is not exhaustively enumerated. Existing evaluation manifest is a derived consistency check, not historical proof.",
                  "repeated_target_groups": ambiguity, "cross_split_identical_target_groups": len(mixed), "rows_in_cross_split_identical_target_groups": sum(map(len, mixed)), "indistinguishable_memberships_log10_lower_bound": log_assignments, "lower_bound_exact_definition": "Product over identical-target groups of binomial(group_size, current_validation_count); includes current assignment and ignores further aggregate-statistic collisions."},
        "audio": {"physical_files": len(inventory), "unreferenced_files": sum(not e["metadata_indices"] for e in inventory), "resolution_counts": dict(Counter(e["resolution"] for e in issues)), "header_status_counts": dict(Counter(e["header_status"] for e in inventory)), "missing_metadata_audio_rows": sum(not e["resolved_audio_path"] for e in issues), "rows_missing_or_invalid_labels": sum(bool(e["missing_or_invalid_labels"]) for e in issues), "rows_missing_metadata_fields": sum(bool(e["missing_metadata_fields"]) for e in issues), "duplicate_hash_groups": len({e["sha256"] for e in duplicates}), "cross_train_val_hash_groups": cross_groups, "hash_semantics": "SHA-256 of complete file bytes; differently encoded versions of the same waveform are not detected. Header success does not prove full payload decodability."},
        "identifiers": {"rules": "UCLASS recording = full prefix before _fluent/_dysfluent; speaker = anchored M/F_numeric subject token. Libri speaker/chapter parsed only from numeric speaker-chapter-utterance. SEP recording = show + episode parsed from show_episode_clip; speaker always unknown. These are filename identifiers, not verified real-person identities; unmatched names remain unknown.", "unknown_speaker_metadata_rows": sum(not e["speaker_id"] for e in issues), "unknown_recording_metadata_rows": sum(not e["recording_id"] for e in issues), "cross_split_overlap": {field: {key: dict(sides) for key, sides in values.items() if "train" in sides and "val" in sides} for field, values in overlaps.items()}},
        "ground_truth": {"source": str(source_path), "sha256": digest(source_path), "verbatim_target_definition_functions": definitions, "interpretation": "UCLASS counts derive from annotation fields; SEP stammer_count is rounded vote sum / 2, filler and pause are votes. UCLASS/SEP WPM estimates words in assumed 3 seconds. Libri WPM and pauses use annotation timing, fillers are fixed zero. All clarity and WER values are formula-derived proxies; WER is not transcript-alignment error. This audit validates metadata label presence/numeric finiteness, not raw-annotation agreement or clinical validity."},
        "preservation": {"algorithm": "SHA-256", "scope": "All non-audio files in frontend/backend/speech_scoring_model excluding dependency/cache/build directories and bytecode; all checkpoints directory files; configured checkpoint/scaler/metadata; dataset CSV/JSON/TXT annotations; existing validation manifest.", "before": before, "after": after, "changed_added_or_removed": changed, "all_preserved": not changed},
    }
    OUT.mkdir(exist_ok=True)
    write_csv("audio_inventory.csv", inventory, list(inventory[0]) if inventory else ["audio_path"])
    write_csv("duplicate_audio.csv", duplicates, ["sha256", "audio_path", "physical_files", "metadata_rows", "cross_train_val", "metadata_indices", "splits"])
    write_csv("ground_truth_audit.csv", issues, list(issues[0]))
    (OUT / "audit.json").write_text(json.dumps(report, indent=2, allow_nan=False), encoding="utf-8")
    print(json.dumps({"metadata_rows": len(rows), "train": len(train), "val": len(val), "all_scaler_stats_match": report["split"]["all_24_statistics_match"], "manifest": manifest_check, "audio": report["audio"], "overlapping_speakers": len(report["identifiers"]["cross_split_overlap"]["speaker_id"]), "overlapping_recordings": len(report["identifiers"]["cross_split_overlap"]["recording_id"]), "preserved": not changed}, indent=2))
    if changed:
        raise SystemExit("Preservation check failed; see audit.json")


if __name__ == "__main__":
    main()
