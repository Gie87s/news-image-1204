import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = join(import.meta.dirname ?? '.', 'entry.png');
const dest = join(outputDir, 'entry.png');

copyFileSync(src, dest);
