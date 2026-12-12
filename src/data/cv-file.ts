// Server-only (uses node:fs): import from .astro frontmatter, never from a client <script>.
// Reads the CV's real size at build time, so the label stays right after the PDF is reprinted.
import { statSync } from 'node:fs';
import { join } from 'node:path';
import { person } from './site';

const bytes = statSync(join(process.cwd(), 'public', person.cv)).size;
const size = bytes >= 1024 * 1024 ? `${(bytes / 1024 / 1024).toFixed(1)} MB` : `${Math.round(bytes / 1024)} KB`;

/** e.g. "PDF, 208 KB" */
export const cvMeta = `PDF, ${size}`;
