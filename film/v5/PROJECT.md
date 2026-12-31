# The Last Verdict · Let Me Stay Dead
## Local animation project · Episode 01 · V5

The short runs for 90 seconds at 24 fps. The models, movement, sets, camera cuts, water, lighting and effects are created in C++ and rendered on the CPU. The project includes the stereo mix and timed facial cues. It does not require a paid account. The project uses the finished soundtrack, so individual dialogue takes and sound effects are not independently editable in this package.

### Local rendering

Use GNU/Linux with Bash, a C++17 version of g++, Python 3.9 or higher, and FFmpeg with libass, libx264 and the AAC encoder. Install Open Sans and Noto Serif to match the lettering. After extracting the package, run this in a terminal from the extracted directory.

```bash
bash render-film.sh
```

This writes two MP4 files to the export directory. Rendering is CPU intensive and needs room for intermediate videos. The working frames are 576 × 1024. The final pass enlarges them with a Lanczos filter and renders the titles and dialogue captions at 1080 × 1920. Use a fresh copy or retain a backup before rebuilding, since the render replaces intermediate files and exports in this directory.

To render only Thor’s entrance at preview size, use the following commands from the same folder. The preview is silent and unlettered.

```bash
bash comp main
bash run main 288 1714 1848 landing
```

To change the working resolution, set WIDTH to a multiple of 18. For example, use `WIDTH=1080 bash render-film.sh` for a native full-HD render. Expect longer processing times at higher resolutions. The delivered edit uses 576. Different compilers, font installations, rerenders of the corrected shots and encoder versions can cause small differences in the result.

### Editing the scene

- main.cpp selects each shot. Time t is in seconds. The dialogue clock rt resumes at 35.958 seconds after the ten-second oath.
- world.h and render.h define the geometry, textures, camera, shadow mapping, fog, sky, reflective water, lighting, particles and image processing.
- actor.h controls bones and poses, inverse kinematics, clothing, hands, hammer, cable cutters and bell. head.h deforms the face, eyes, eyebrows, jaw and hair. The binary cues file stores the facial timing sampled from the original dialogue.
- play.h covers the opening, the bell and the mechanic. court.h covers the trial. duels.h includes the oath, Mara’s entrance and the three seals. choice.h covers the resurrection and consent. storm.h covers the duel and cliffhanger.
- clean.ass holds the titles. sub.ass holds both the titles and the spoken captions. The English SRT also works with the clean export. The film uses a final stereo mix at 48 kHz in mix.wav.
- deliver.py applies the output grade, scaling, lettering and compression. It exports a captioned cut and a version with titles only.

### Sources and acknowledgments

The five character models use the [canonical face geometry](https://github.com/google-ai-edge/mediapipe/blob/master/mediapipe/modules/face_geometry/data/canonical_face_model.obj) distributed by the MediaPipe authors. The original geometry is included as face.obj under the Apache License, Version 2.0. See Apache-2.0.txt. The renderer changes the proportions and expressions at runtime. The animation uses original designs for the characters and the mythological Thor. No clips from the reference videos or anime are embedded.

The voice and sound performances and original score were produced with Sound. The lip timing builds on Rhubarb Lip Sync. Three additional recordings are edited into the mix.

- [Putting down thin metal object](https://commons.wikimedia.org/wiki/File:Putting_down_thin_metal_object.ogg) by stephan, public domain
- [Bathtub water splashes](https://commons.wikimedia.org/wiki/File:Bathtub_water_splashes.ogg) by gradha, public domain
- [Ghanta, leather mallet](https://commons.wikimedia.org/wiki/File:274316_the-very-real-horst_ghanta-leather-mallet-2015-05-16.wav) by the_very_Real_Horst, CC0
