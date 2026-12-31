# The Last Verdict · I Heard Your Prayer

This ten-second scene follows the original Thor from the second character study. The video uses the face, groom and costume from that Blender model and adds animated limbs, a hammer, a grip, lip movement, blinking and a storm at the water's edge. The hero is based on Norse mythology.

## Review the cut

Use `Thor.mp4` for the clean master or `Thor-Subtitled.mp4` for the version with the line visible. Both versions play at 24 fps in a 1080 × 1920 frame. `Thor.en.srt` contains only the dialogue.

`Prayer.blend` opens at the speaking close-up. Press Shift + Left Arrow to go to frame 1. Scrub in Solid mode on a laptop with limited RAM. The scene uses Blender 4.3.2, packed textures and packed sound. No external services or add-ons are required to inspect it.

| Blender frames | Action |
| --- | --- |
| 1–48 | A step disturbs the water. The hammer stirs. |
| 49–111 | The hammer turns and lands in the hand at frame 82. |
| 112–174 | Thor looks up and speaks. |
| 175–240 | The storm charges the hammer. Thor swings down. |

The camera cuts are timeline markers. Collection 08 contains the controls for the articulated segments and the fingers. The face uses expression, jaw, rounding and blink keys. The rig was built for these movements, with separate pieces under the armor. It is not a general-purpose deformation rig. The cloth, beard and hair respond to authored motion. Some overlaps are visible under the mantle and around the grip. The soundtrack is a single stereo strip.

Use the MP4 to judge the final lighting and effects. F12 uses Blender's native lights, rain, materials and water plane. The finished water, dynamic reflections, electrical discharge, particle effects, motion blur and grade are calculated separately by the C++ renderer using Blender surface data and camera transforms.

## Rebuild in this workspace

The build requires the second Thor study in `../work/north.blend`, its textures and relief map, existing studio audio in `../../snd`, and the generated foley takes in `../work/fall`. Keep the original voice and sound assets with the working project. Temporary frames and binary exports use about 1.7 GB in `/dev/shm/prayer`. The scripts use Blender, GCC with OpenMP, FFmpeg with Rubber Band, libass, x264, Noto Serif, Python, OpenCV, NumPy, SciPy and SoundFile.

```bash
cd /workspace/film/portraits/fall
export PYTHONPATH=/workspace/film/pkg
export OPENBLAS_NUM_THREADS=1
mkdir -p /dev/shm/prayer
python3 mix.py
python3 textures.py
bash build
PYTHONPATH="" blender -b -t 2 ../../../output/prayer/Prayer.blend --python-exit-code 1 -P qc.py
bash frames
bash release
```

The commands replace the generated project and the two MP4s. Save edits separately first. In the renderer and the mix, frame zero corresponds to Blender frame 1. For a camera-only test, `bash update` refreshes just the motion tables and `python3 viewmotion.py` prints the projected positions. The full build restores the Blender animation to the same keys.

The face is derived from the CC0 MakeHuman geometry and morphs. The CC0 skin resources are by jartur69 and Mindfront. See the credits in [Thor study 02](../Thor.md) for source links.
