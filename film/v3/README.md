# The Last Verdict · Episode 01 · Version 3

Start in /workspace/film. The source art and 48 kHz recordings remain in the same paths as the earlier edits. Use the existing Python environment in pkg. The C++ libraries run locally on the CPU. Keep the originals for future cuts.

## Changes

The video is 80 seconds and 1,920 frames, vertically framed at 1080 × 1920. The edit in episode.py specifies the camera, timing, atmospheric cues and cuts. The 3D lake scene in lake.py uses segmented character surfaces, articulated limbs, a two-link leg solver, separate cloth and hair motion and a moving reflection. props.py constructs a bell from surfaces of revolution. cable.py projects an intact cable jacket into the close-up and times its break. The hammer model comes from the previous edit. Facial performances use the texture of the original art, a posed depth mesh, per-character jaw and eye landmarks, and a shaded mouth interior. Some shots have restricted movement and an illustrated appearance. There is no full rig for every angle.

story.py contains the new voice-over cues, the original dialogue timings and the English captions. Rhubarb Lip Sync 1.14.0 derives visemes from the isolated dialogue track. perform.py interpolates these poses on the audio clock, adding the measured speech envelope. sound.py contains the mix. The original score is edited to the new timing. There are no generic transition rushes in this mix.

## Recorded sounds

These source recordings supply edited effects. They are available on Wikimedia Commons.

- [Putting down thin metal object](https://commons.wikimedia.org/wiki/File:Putting_down_thin_metal_object.ogg) by stephan, public domain. Used for contact with the cutter, the cable and the court.
- [Bathtub water splashes](https://commons.wikimedia.org/wiki/File:Bathtub_water_splashes.ogg) by gradha, public domain. Selected transients supply footsteps, water movement and drops.
- [Ghanta, leather mallet](https://commons.wikimedia.org/wiki/File:274316_the-very-real-horst_ghanta-leather-mallet-2015-05-16.wav) by the_very_Real_Horst, CC0. An isolated strike is pitched and layered for the return bell.

The remaining weather, room tones, surf, breaths, original score and character performances are from the project's Sound recordings. The low pulse and impact accents are synthesized. The original dialogue performances are preserved and the soldier's voice-over uses the same saved voice.

## Rebuild

The following commands replace version 3 only. Run the original project setup first when moving the sources. The version 3 scripts expect the earlier stage.so and iron.so to be present. Retain the reference art and private voice files.

```bash
export PYTHONPATH="$PWD/pkg:$PWD/src" OPENBLAS_NUM_THREADS=1 WIDTH=1080
python3 v3/story.py
python3 v3/sound.py
python3 v3/subs.py
bash v3/cc.sh
g++ -std=c++17 -Ofast -march=native -fPIC -shared v3/points.cpp -o v3/points.so
g++ -std=c++17 -Ofast -march=native -fPIC -shared v3/geo.cpp -o v3/geo.so
python3 v3/master.py
python3 v3/replacements.py
python3 v3/encode.py
```

The captioned and clean exports share the same soundtrack. The clean export retains the character and episode titles. The English SRT follows the new 80-second timeline.
