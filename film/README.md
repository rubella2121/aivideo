# The Last Verdict · Episode 01

The captioned version, title-only version, subtitle file and cover are in ../output/episode-01. The final script is ../the-last-verdict-ep01-final.md. Images 1 through 12 are the approved episode frames. The three PNG sheets in src supply 12 new poses and inserts, numbered 13 through 24 in reading order.

## Picture

The film is limited animation. A C++ renderer projects subdivided textured surfaces using a perspective camera, with local depth and movement controls for each shot. The face motion uses landmarks and a speech amplitude envelope. It does not model every lip shape. Most of the movement comes from the camera, cuts between poses, rain, wind, reflections, sparks, and light changes. The surface materials, most shadows, cloud forms and reflected scenery are painted into the artwork.

The edit is in src/direct.py. Shot tuples hold the time in seconds, plate number, and the entry and exit camera transforms. Each transform gives the center point in a 941 by 1672 reference frame, magnification and roll in radians. The program renders 1440 frames at 24 fps.

## Audio

The four cast voices are represented by the recorded dialogue in the audio pack. Account-specific voice identifiers are kept local. The mechanic stays silent. Sound provided the original recorded stems, and the cast and mix scripts select, edit, and process the spoken takes. For a future recast, replace the voice cues in src/cast.py with approved performances and update the mouth envelope before rendering. No service key is needed for local re-renders.

## Local rebuild

Start in /workspace/film. Keep the current exports or copy them elsewhere before rebuilding. The shell commands below replace the generated versions.

```bash
export PYTHONPATH="$PWD/pkg"
export OPENBLAS_NUM_THREADS=1
g++ -Ofast -std=c++17 -fPIC -shared -march=native src/stage.cpp -o src/stage.so
python3 src/cast.py
python3 src/mix.py
python3 src/lettering.py
WIDTH=1080 python3 src/direct.py 0 1440 cache/picture.mp4
bash src/deliver.sh
bash src/quality.sh
```

The delivery process uses local FFmpeg with libass and H.264. OpenMontage is installed in ../openmontage and its local audio probe and frame sampler were used for verification. The visual sampler command is below.

```bash
PYTHONPATH=../openmontage ../openmontage/.venv/bin/python src/check.py cache/picture.mp4 cache/qc
```

## Episode 01 revision 2

The two V2 exports use the same mix, subtitles and cover. The original captioned and clean masters remain available. For this revision, a 3D hammer with a wet, textured iron head, a copper band, and a wood handle sweeps past the camera. The contact shot has projected water droplets and a single continuous stop. It uses the same camera timing on either side of the replacement.

The replacement covers frames 1310 through 1392, inclusive, at 24 fps. Rebuild after producing the original masters in cache/final-captioned.mp4 and cache/final-credits.mp4. The script checks the keyframe boundaries and preserves all original audio packets. The frame numbers assume the existing 60-second edit.

```bash
export PYTHONPATH="$PWD/pkg"
g++ -std=c++17 -Ofast -march=native -fPIC -shared src/stage-final.cpp -o src/stage-final.so
g++ -std=c++17 -O3 -ffast-math -march=native -fPIC -shared src/iron.cpp -o src/iron.so
WIDTH=1080 OPENBLAS_NUM_THREADS=1 python3 src/finalshot.py
```
