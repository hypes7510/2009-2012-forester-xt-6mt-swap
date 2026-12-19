from pathlib import Path
import struct

path = Path(r"L:\downloads\5-60 and pull test.Mp4")


def atoms(handle, start, end):
    position = start
    while position + 8 <= end:
        handle.seek(position)
        raw = handle.read(8)
        if len(raw) < 8:
            break
        size, kind = struct.unpack(">I4s", raw)
        header = 8
        if size == 1:
            size = struct.unpack(">Q", handle.read(8))[0]
            header = 16
        elif size == 0:
            size = end - position
        if size < header or position + size > end:
            break
        yield position, size, kind.decode("latin1"), header
        position += size


def find_children(handle, parent, kinds):
    p, size, _, header = parent
    return [atom for atom in atoms(handle, p + header, p + size) if atom[2] in kinds]


with path.open("rb") as handle:
    top = list(atoms(handle, 0, path.stat().st_size))
    moov = next(atom for atom in top if atom[2] == "moov")
    mvhd = find_children(handle, moov, {"mvhd"})[0]
    handle.seek(mvhd[0] + mvhd[3])
    version = handle.read(1)[0]
    handle.read(3)
    if version == 1:
        handle.read(16)
        timescale = struct.unpack(">I", handle.read(4))[0]
        duration = struct.unpack(">Q", handle.read(8))[0]
    else:
        handle.read(8)
        timescale = struct.unpack(">I", handle.read(4))[0]
        duration = struct.unpack(">I", handle.read(4))[0]
    print("movie_seconds", duration / timescale, "timescale", timescale)
    for index, trak in enumerate(find_children(handle, moov, {"trak"}), 1):
        mdia = find_children(handle, trak, {"mdia"})[0]
        hdlr = find_children(handle, mdia, {"hdlr"})[0]
        handle.seek(hdlr[0] + hdlr[3] + 8)
        handler = handle.read(4).decode("latin1")
        mdhd = find_children(handle, mdia, {"mdhd"})[0]
        handle.seek(mdhd[0] + mdhd[3])
        version = handle.read(1)[0]
        handle.read(3)
        if version == 1:
            handle.read(16)
            track_scale = struct.unpack(">I", handle.read(4))[0]
            track_duration = struct.unpack(">Q", handle.read(8))[0]
        else:
            handle.read(8)
            track_scale = struct.unpack(">I", handle.read(4))[0]
            track_duration = struct.unpack(">I", handle.read(4))[0]
        print("track", index, handler, "seconds", track_duration / track_scale, "timescale", track_scale)
