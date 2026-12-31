# Thor study 02 build notes

The release is self-contained. These steps document the development setup in the shared workspace. Run the scripts from the portraits directory. Preserve the original individual model at ../../output/models/Thor.blend and the original reference image in generated_images. The model generator imports only the earlier head mesh with its UVs.

Blender 4.3.2 and its embedded Python handle modeling and Cycles rendering. The external image pipeline uses Python 3.12, NumPy, the OpenEXR module in work/tools, ImageMagick 7, Open Sans, Noto Serif and Intel Open Image Denoise 2.5.1. Node.js checks the standalone viewer. The output goes to ../../output/thor. The final export replaces the previous study 02 deliverables. Use a copy when trying new geometry.

```bash
python3 north_relief.py
bash makefinal
bash north-finish
bash comb
bash reshoot
bash north-export
```

The final comb adjusts the curve positions along the front of the crown. Apply it once to the freshly built model. The reshoot stage uses Cycles render regions for the affected part of each camera, joins the RGB, normal and albedo passes to the untouched tiles and denoises each assembled view.

The assembly is separated into the sculpt, eyes, groom, mail, weather, cameras and packaging. The controller uses native Blender drivers and pose keys. No add-on is required. The working blend file in work/north.blend is the version without the packed image gallery. The unprocessed EXR files are disposable once the denoised proofs have been verified.
