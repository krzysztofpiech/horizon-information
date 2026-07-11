# Archived source-paper files

This directory is reserved for frozen copies of the source paper used by the project.

## Required files

- `Michalski_Dragan_2026_arXiv_2512.24424v2.pdf`
- optional: `Michalski_Dragan_2026_arXiv_2512.24424v2_source.zip`
- `SOURCE_METADATA.md`
- `SHA256SUMS.txt`

## Version rule

All analyses must identify the exact source version. The current project baseline is:

- arXiv identifier: `2512.24424v2`
- title: *Detection of quantum entanglement across the event horizon*
- authors: Patryk Michalski and Andrzej Dragan
- version date: 2026-07-07
- journal reference: *Physical Review A* 114, 012420 (2026)

Do not replace a frozen version silently. If arXiv publishes v3, store it as a separate file and update the metadata and checksum file.

## Licensing and attribution

The arXiv record identifies the paper as licensed under CC BY 4.0. Preserve author names, title, arXiv identifier, version number and license notice. Do not modify the archived PDF.

## Current status

The metadata and directory structure are ready. The binary PDF has not yet been committed because it must be supplied locally or uploaded manually. Once supplied, compute its SHA-256 checksum and record it in `SHA256SUMS.txt`.
