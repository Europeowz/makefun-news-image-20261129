// news-image-20261129 entry (Node 22, standard library only): the image is
// entry.png beside this file, drawn in this session by draw.py, and the
// program copies it to /output/entry.png. The copy is byte-for-byte, so two
// runs write identical output.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL('./entry.png', import.meta.url), join(outDir, 'entry.png'));
console.error(`main.ts: copied entry.png to ${join(outDir, 'entry.png')}`);
