from __future__ import annotations

import collections
import csv
import hashlib
import json
import shutil
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

PROJECT = Path('A:/<user>/Documents/ChatGPT/New project')
OUTPUTS = PROJECT / 'outputs'
DEST = OUTPUTS / 'subaru-all-data-20261207'
MASTER = OUTPUTS / 'tcu-sensor-plots-20261009/TC emulation.csv'
WORKBOOK = OUTPUTS / 'tcu-sensor-plots-20261009/tcu_sensor_review.xlsx'


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(8 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    with MASTER.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
        columns = list(reader.fieldnames or [])
    ids = [r['record_id'] for r in rows]
    assert len(ids) == len(set(ids)), 'Duplicate master record IDs'
    known_ids = set(ids)
    linked = [r for r in rows if r.get('correlated_logger_record_id')]
    assert all(r['correlated_logger_record_id'] in known_ids for r in linked)
    roles = dict(collections.Counter(r['record_role'] for r in rows))
    sensors = dict(collections.Counter(r['sensor'] for r in rows))
    assert len(rows) == 5409
    assert roles['logger_context'] == 5189
    with zipfile.ZipFile(WORKBOOK) as book:
        assert book.testzip() is None
        doc = ET.fromstring(book.read('xl/workbook.xml'))
        ns = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
        sheets = [s.attrib['name'] for s in doc.findall('m:sheets/m:sheet', ns)]
        charts = len([n for n in book.namelist() if '/charts/' in n and Path(n).name.startswith('chart') and n.endswith('.xml')])
        assert charts == 4, 'Expected four preserved native charts'

    for p in [MASTER, WORKBOOK]:
        target = DEST / p.name
        shutil.copy2(p, target)
        assert digest(p) == digest(target)
    preview = OUTPUTS / 'tcu-sensor-plots-20261009/qa_overview.png'
    shutil.copy2(preview, DEST / 'Sensor graphs preview.png')

    files: dict[str, Path] = {}
    folders = ['tcu-sensor-plots-20261009', 'tcu-review-20261003', '5297-video', '5298-video', '5306-video']
    for folder in folders:
        root = OUTPUTS / folder
        for p in sorted(root.rglob('*')):
            relative = p.relative_to(root)
            if 'node_modules' in relative.parts or '__pycache__' in relative.parts:
                continue
            if p.is_file():
                files['project/' + p.relative_to(PROJECT).as_posix()] = p
    exact_names = {
        '5297-5298_review.md', 'analyze_logger_segments.py', 'analyze_sensor_sources.py',
        'create_legacy_promotions.py', 'make_video_contact_sheets.py',
        'prepare_selected_frame_review.py', 'probe_mp4.py', 'rotate_selected_frames.py',
        'select_video_plot_points.py',
    }
    for p in sorted(OUTPUTS.iterdir()):
        if p.is_file() and (p.name.lower().startswith('tcu') or p.name in exact_names):
            files['project/' + p.relative_to(PROJECT).as_posix()] = p

    originals = [
        (Path('L:/downloads/5-60 and pull test.Mp4'), 'original_sources/videos/5-60 and pull test.Mp4'),
        (Path('A:/<user>/Desktop/WIRING SYSTEM SECTION.zip'), 'original_sources/manuals/WIRING SYSTEM SECTION.zip'),
        (Path('A:/<user>/Desktop/subie/USDM Forester FSM 2010.zip'), 'original_sources/manuals/USDM Forester FSM 2010.zip'),
        (Path('A:/<user>/Desktop/subie/USDM WRX-STI FSM 2015 (VA).zip'), 'original_sources/manuals/USDM WRX-STI FSM 2015 (VA).zip'),
    ]
    missing_originals = [
        'IMG_5297.Mp4', 'IMG_5298.mp4', 'IMG_5306.Mp4',
        'romraiderlog_20261002_193704.csv', 'romraiderlog_hhhh_20261005_060915.csv',
    ]
    recovered_path = DEST / 'recovered_original_sources.json'
    if recovered_path.exists():
        recovered = json.loads(recovered_path.read_text(encoding='utf-8'))
        for item in recovered:
            p = Path(item['path'])
            assert p.is_file()
            section = 'videos' if p.suffix.lower() == '.mp4' else 'logs'
            originals.append((p, 'original_sources/' + section + '/' + p.name))
            missing_originals = [n for n in missing_originals if n.lower() != p.name.lower()]
    for p, archived in originals:
        if p.is_file():
            files[archived] = p

    readme = f'''SUBARU TCU PROJECT - ALL AVAILABLE DATA
Packaged December 7, 2026 (America/Los_Angeles).

START WITH THESE FILES
1. project/outputs/tcu-sensor-plots-20261009/TC emulation.csv
   Complete master: {len(rows):,} records, {len(columns)} columns.
2. project/outputs/tcu-sensor-plots-20261009/tcu_sensor_review.xlsx
   Existing visual review: {len(sheets)} sheets and {charts} native scatter charts.
   This workbook predates the final master merge. Use the master CSV for ALL rows.
3. project/outputs/tcu-sensor-plots-20261009/qa_overview.png
   Quick preview of the existing graphs.

MASTER RECORD COUNTS
{json.dumps(roles, indent=2)}

5,189 rows are logger context, not 5,189 independent electrical measurements.
The other 220 rows include legacy overlaps and uncertainty. These are not 220
independent confirmed plot points. Blank readings remain unknown, not zero.
The 39 legacy_frame_overlap rows are retained history, not additional tests.
Front electrical observations have waveform voltage/frequency and Fluke AC fields
where readable; metadata records their different probe references.
Three turbine observations remain separate: 596 ohms key-off (isolation unknown);
777.2 Hz / max 9 V / min -0.73 V / RMS 5.6 V at approximately 1,200 ENGINE RPM;
and 2.4-2.7 VAC in Neutral. Actual turbine RPM for those observations is unknown.
Rear speeds exist in logger data. No rear electrical waveform has been supplied
and verified in the master. No finalized emulator calibration is established.

WHAT IS INCLUDED
- All five preserved Subaru evidence folders: both review folders and the three
  older video-frame folders, including saved frames, transcripts/audio, tabular
  records, QA views, original analysis scripts, and alignment records.
- Project evidence/handoff/conversation records and Subaru analysis scripts.
- Original long driving video and the full Forester and STI reference archives
  where located, plus the separate full wiring-system archive.
- manifest.json: original current paths, ZIP paths, byte sizes and SHA-256 hashes.
- validation.json: master counts, ID/reference checks and workbook structure.

OLDER ORIGINAL FILES NOT LOCATED IN THE CHECKED SOURCE LOCATIONS
{chr(10).join('- ' + n for n in missing_originals) if missing_originals else 'None.'}
The saved frames, transcriptions and master logger records remain available.
The master includes original logger fields in source_raw_json. A missing original
CSV is not silently replaced by a file labeled as an original.

HOW TO READ THE EVIDENCE
- Preserve source_session and record_id when filtering or sharing records.
- source_raw_json, measurement_raw and candidate fields preserve original claims.
- Before/after speeds, timing windows and gap fields show alignment limitations.
- Automatic scope readings can be stale; see notes and scope_statistics_may_be_stale.
- Old frequency alternatives and conflicting voltage readings remain unresolved.
- The new video's alignment is approximately +8.25 s with refresh uncertainty;
  the old IMG_5306 session has its own logger and alignment. Do not mix sessions.
- Older notes and protocols are historical documents and can contain superseded
  pin-color or setup assumptions. Consult the preserved factory diagrams.
- Historical absolute C-drive paths are unchanged in the records. Current source
  files are on A: and L:. The manifest maps current sources to portable ZIP paths.
- This package copies existing data without changing the measurements/workbook.

No unrelated game, model-runtime or dependency directories are included.
'''
    readme_path = DEST / 'START_HERE.txt'
    readme_path.write_text(readme, encoding='utf-8')
    validation = {
        'master_rows': len(rows), 'master_columns': len(columns),
        'record_roles': roles, 'sensor_labels': sensors,
        'unique_record_ids': len(set(ids)), 'resolved_logger_links': len(linked),
        'workbook_sheets': sheets, 'workbook_chart_count': charts,
        'missing_original_source_filenames': missing_originals,
        'master_copy_sha256_matches': True, 'workbook_copy_sha256_matches': True,
        'spreadsheet_values_modified': False,
    }
    validation_path = DEST / 'validation.json'
    validation_path.write_text(json.dumps(validation, indent=2), encoding='utf-8')
    files['START_HERE.txt'] = readme_path
    files['validation.json'] = validation_path

    print(json.dumps({'stage': 'hashing', 'files': len(files), 'source_bytes': sum(p.stat().st_size for p in files.values())}), flush=True)
    manifest = []
    for i, (archived, p) in enumerate(sorted(files.items()), 1):
        manifest.append({'zip_path': archived, 'source_path': str(p), 'bytes': p.stat().st_size, 'sha256': digest(p)})
        if i % 500 == 0:
            print(json.dumps({'stage': 'hashing', 'done': i}), flush=True)
    manifest_path = DEST / 'manifest.json'
    manifest_path.write_text(json.dumps({'packaged_on': '2026-12-07', 'files': manifest, 'missing_original_source_filenames': missing_originals}, indent=2), encoding='utf-8')
    files['manifest.json'] = manifest_path

    archive = DEST / 'Subaru_TCU_all_available_data_2026-12-07.zip'
    incompressible = {'.jpg', '.jpeg', '.png', '.mp4', '.zip', '.xlsx'}
    with zipfile.ZipFile(archive, 'w', allowZip64=True) as out:
        for i, (archived, p) in enumerate(sorted(files.items()), 1):
            method = zipfile.ZIP_STORED if p.suffix.lower() in incompressible else zipfile.ZIP_DEFLATED
            out.write(p, archived, compress_type=method, compresslevel=1)
            if i % 500 == 0 or p.suffix.lower() == '.mp4':
                print(json.dumps({'stage': 'packaging', 'done': i, 'last_file': archived}), flush=True)
    print(json.dumps({'stage': 'validating_archive', 'bytes': archive.stat().st_size}), flush=True)
    with zipfile.ZipFile(archive) as check:
        assert len(check.namelist()) == len(files)
        assert check.testzip() is None, 'Archive CRC failure'
        archived_master = 'project/outputs/tcu-sensor-plots-20261009/TC emulation.csv'
        assert hashlib.sha256(check.read(archived_master)).hexdigest() == digest(MASTER)
    report = {**validation, 'archive': str(archive), 'archive_bytes': archive.stat().st_size, 'archive_entries': len(files), 'archive_crc_check': 'passed'}
    (DEST / 'package_result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(report), flush=True)


if __name__ == '__main__':
    main()
