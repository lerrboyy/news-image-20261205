// news-image-20261205 entry: "The World in One Day — Saturday 5 December 2026".
// The poster (entry.png) was drawn in this session with real fonts: a broadsheet
// front page with the day's lead story (Bitcoin crashes below $50,000), a six-story
// grid and an AND ALSO strip, all events reported on 5 December 2026.
// The program copies that image to /output/entry.png, deterministically:
// the same bytes every run, because the file it copies never changes.
//
// Node 22, standard library only. Outside the grader's container:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });

const source = new URL('./entry.png', import.meta.url);
const dest = join(outDir, 'entry.png');
copyFileSync(source, dest);

// The copy must be exact: the output is the entry the judge sees, so verify
// the copied bytes match the source byte for byte before the gate check.
const sourceBytes = readFileSync(source);
const copiedBytes = readFileSync(dest);
const digest = (b: Buffer): string => createHash('sha256').update(b).digest('hex');
if (digest(sourceBytes) !== digest(copiedBytes)) {
  console.error('entry.png copy mismatch: output bytes differ from the source');
  process.exit(1);
}

// Self-check against the gate's picture limits, so a local run shows a
// problem before the entry is submitted: PNG, at most 1 MiB, at most 1024x1024.
const png = readFileSync(dest);
const isPng = png.subarray(0, 8).equals(
  Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
);
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
const problems: string[] = [];
if (!isPng) problems.push('not a PNG');
if (png.length > 1048576) problems.push(`${png.length} bytes exceeds 1 MiB`);
if (width > 1024 || height > 1024) problems.push(`${width}x${height} exceeds 1024x1024`);
if (problems.length > 0) {
  console.error(`entry.png refused by the gate: ${problems.join('; ')}`);
  process.exit(1);
}
console.log(`copied entry.png (${png.length} bytes, ${width}x${height}) to ${dest}`);
