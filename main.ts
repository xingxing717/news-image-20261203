// news-image-20261203 entry (Node 22, standard library only).
//
// The entry image is the entry.png beside this file, drawn ahead of time by
// render.py (pure Pillow, deterministic). This program only copies it to the
// scorer's output directory. It never re-renders: the scorer filesystem is
// read-only and re-rendering there fails run_completes.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, fstatSync, openSync, readSync, closeSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(src, join(outDir, 'entry.png'));

// Gate limits (reference only — the gate, not this program, enforces them):
// at most 1 MiB, at most 1024x1024 px, whole PNG or JPEG.
const fd = openSync(src, 'r');
try {
  const size = fstatSync(fd).size;
  const head = Buffer.alloc(Math.min(size, 32));
  readSync(fd, head, 0, head.length, 0);
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = pngSig.every((v, i) => head[i] === v);
  if (size > 1048576) console.error(`picture cap: entry.png is ${size} bytes (max 1048576)`);
  if (!isPng) console.error('picture: entry.png is not a PNG');
  else {
    const w = head.readUInt32BE(16);
    const h = head.readUInt32BE(20);
    if (w > 1024 || h > 1024) console.error(`picture cap: entry.png is ${w}x${h} (max 1024x1024)`);
  }
} finally {
  closeSync(fd);
}
