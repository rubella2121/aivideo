# The Last Verdict · 01 · Fourth cut

This version keeps the voices, narrative, timing, lettering and close-up dialogue animation of the 80-second third cut. Seven shots have additional animation. The same original character art supplies the textures. This is a hybrid of animated illustration and 3D meshes. The bodies are rigged for individual shots, so turning them around freely will expose unpainted surfaces.

| Frames, inclusive | Scene | Changes |
|---|---|---|
| 0–33 | Battlefield | Articulated fall, shoulder, wrist, hand and fingers. Independent scarf and moving grass. |
| 134–166 | Mechanic | Three steps, hand tools, reflected pose and shadow. |
| 636–691 | Factory | Travel between rows of cylindrical chambers, lights switching on in depth. |
| 999–1045 | Court | Three seals with brass gimbals and a reflection. The wide-shot Judge has lip movement. |
| 1143–1185 | Front ranks | Staggered head movement and opening eyes with amber light from the court. |
| 1474–1524 | First seal | Thor steps down onto the causeway. The hammer settles behind the motion of his wrist. |
| 1657–1673 | Charge | A leap into the strike with the soldier bracing on the lower steps. |

sync.py adds contact sounds to the existing mix. The two recording sources used for the extra contacts are stephan's Putting down thin metal object and gradha's Bathtub water splashes. See the version 3 README for links and other credits. The existing narration comes forward as Thor enters. The entire dialogue timeline and all 31 caption timings remain unchanged.

## Rebuilding from the saved project

Start in /workspace/film, with the third cut and its working files available. The render commands below regenerate the seven camera takes, then four changed sections. The other four sections are copied directly from version 3. The export step overwrites the two version 4 video files. The sync step also writes the revised script and subtitle files.

```bash
export PYTHONPATH="$PWD/pkg:$PWD/src:$PWD/v3" OPENBLAS_NUM_THREADS=1 WIDTH=1080
python3 v4/build.py
g++ -std=c++17 -Ofast -march=native -fPIC -shared -Iv3 v4/points.cpp -o v4/procession.so
python3 v4/take.py fall walk hall decree awaken god launch
python3 v4/sync.py
python3 v4/export.py 0 2 4 6 join
python3 v4/qc.py
```
