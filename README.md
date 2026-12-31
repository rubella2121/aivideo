# The Last Verdict

A soldier asks to stay dead. When the gods condemn humanity for bringing him back, he discovers a wire like his own beneath a god’s armor.

**Season 1 contains spoilers.** The published prologue is the 80-second **V3** cut. The remaining 33 reels are planned across eleven duels. The links below distinguish the current story from earlier animation and character tests.

## Start here

- [Reels 2–4 visual references](output/season-1/references/fight-01/README.md) · [Ten PNGs and the continuity guide](output/season-1/references/fight-01) · [Fixed visual descriptions](output/season-1/references/fight-01/continuity.json)
- **[Season 1 bible](output/season-1/bible/The-Last-Verdict-Season-1-Bible.md)** · [40-page PDF](output/season-1/bible/The-Last-Verdict-Season-1-Bible.pdf) · [Editable Word edition](output/season-1/bible/The-Last-Verdict-Season-1-Bible.docx)
- [Spoiler-free bio and 34 captions](output/season-1/bible/Social-Captions.txt)
- [Read the published prologue](output/episode-01/The-Last-Verdict-E01-V3.md) · [Download the V3 video](https://github.com/rubella2121/aivideo/releases/download/season-1-archive/The-Last-Verdict-E01-V3.mp4) · [English subtitles](output/episode-01/The-Last-Verdict-E01-V3.en.srt)

## Earlier planning files

- [Season 1 story and results](film/verdict/Season-1.md) · [Editable Word overview](output/season-1/The-Last-Verdict-Season-1.docx)
- [Reels 2–4 dialogue and action](film/verdict/Reels-02-04.md) · [Editable Word draft](output/season-1/Reels-02-to-04-Continuity-Draft.docx)
- [Earlier caption draft](film/verdict/Season-1-captions.md)

## Downloads

- [All media and source packs](https://github.com/rubella2121/aivideo/releases/tag/season-1-archive) · [Download index](MEDIA.md) · [SHA-256 checksums](SHA256SUMS)

## Production archive

| Folder | What is inside |
| --- | --- |
| [film/src](film/src) and [film](film/README.md) | First two illustrated edits, C++ renderer and sound tools |
| [film/v3](film/v3/README.md) | The published edit, including facial cues, timing, captions and audio credits |
| [film/v4](film/v4/README.md) and [film/v5](film/v5/PROJECT.md) | Alternate staging and a CPU-rendered 3D test |
| [film/portraits](film/portraits/Model-guide.md) | Blender cast studies, textures, [Thor study](film/portraits/north-build.md) and [motion test](film/portraits/fall/README.md) |
| [film/verdict](film/verdict/README.md) | Separate prologue experiment, assembly tools and a longer shot plan. The complete 96-second picture remains unfinished. |
| [output/first-duel](output/first-duel) | Superseded two-reel draft and earlier tournament proposals |
| [output/season-1](output/season-1) | Season bible, overview and first-duel files |

The released V3 cut is the reference for Reel 1. For Reels 2–34, use the season bible when earlier drafts differ. Files labelled private in the archive are writers’ notes with spoilers. This repository and the release files are public.

## Working with assets

Download just the media you need from the release. For editing, extract the Visual Source Assets, Production Audio and Blender Source Assets ZIPs at the root of a fresh clone. They recreate the relative paths used by the scripts. The V5 project and separate prologue production ZIPs are self-contained projects with their own instructions. Some older scripts expect the original Linux paths under `/workspace` and may replace existing exports. Work in a fresh copy.

To verify a full download on Linux from the repository root, run

```sh
gh release download season-1-archive --repo rubella2121/aivideo --dir downloads
(cd downloads && sha256sum -c ../SHA256SUMS)
```

## Sources and dependencies

[OpenMontage](https://github.com/openmontageinc/openmontage/tree/cdf36a075870201b164c1d865c00dbf7243c9ac0) was used for checks. The later prologue project uses selected [Open Generative AI](https://github.com/anil-matcha/open-generative-ai/tree/d7c7de53ab0478069c22dba733507d0fb9f0ae38) modules. See the individual project guides for dependencies, source credits and asset licenses. Original service identifiers, credentials, external reference reels, installed packages and temporary renders are excluded.
