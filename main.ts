// news-image-20261204 entry (Node 22, standard library only).
// The image beside this file sums up the world news of Friday 4 December 2026
// as a one-page front page; the program copies it to /output/entry.png.
// Front page refreshed on 5 December 2026: it now leads with the ballistic
// missile strike on Kyiv of 4 December and adds the Sarov nuclear centre
// blast, the Papua riot toll and John Bolton's sentencing of the same day.
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const source = new URL('./entry.png', import.meta.url);
const target = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');

copyFileSync(source, target);

// The gate allows at most 1 MiB (1048576 bytes); fail loudly if the shipped
// image ever grows past it instead of writing an entry the gate would refuse.
const bytes = statSync(source).size;
if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes, over the 1 MiB gate limit`);
  process.exitCode = 1;
} else {
  console.log(`copied entry.png (${bytes} bytes, within the 1 MiB gate limit) to ${target}`);
}
