// Entry for news-image-20261126: one image summing up the world news of
// Thursday 26 November 2026 (Thanksgiving Day).
//
// entry.png, shipped next to this file, is the finished front page: a
// supertanker struck by a mine in the Strait of Hormuz (and Houthi strikes
// on Saudi Arabia's Jizan port), Russian missiles hitting a Kyiv shopping
// centre, US tariffs on 14 economies, and six briefs — the Cairo tanker
// blast that killed 31, the Gaza strikes, the Bogor mine flood, the Macy's
// parade postponed, the synagogue-plot arrests in Germany, and UK net
// migration falling to 77,000. The page is drawn with Python PIL (flat
// artwork plus PIL text, so every word stays legible); see build_image.py
// for the generator. All this program does is copy that file to
// /output/entry.png, where the grader looks for it.
//
// Copying a fixed file is deterministic: every run reads the same bytes
// and writes the same bytes, so the grader's two offline runs agree
// exactly. Nothing here touches the network, the clock, or any random
// source. The shipped entry.png is a 1024x1024 PNG of about 156 KiB,
// inside the gate's 1 MiB and 1024x1024 limits, so the gate passes it
// on to the judge.
//
// Try it locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const source = new URL('./entry.png', import.meta.url);
copyFileSync(source, join(outDir, 'entry.png'));
