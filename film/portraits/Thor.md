# The Last Verdict · Thor
## Character study 02

Open **Thor-Study-02.blend** in Blender 4.3.2 or newer. Blender 4.3.2 was used for the build. All three texture maps are packed. The file runs without add-ons or external scripts. For instant review, open **Thor-Review.html** in a browser. Use the two comparison buttons to see the original concept illustration or the previous model beside any new render.

Inside Blender, choose the **Rendering** workspace and press **Home** over the image to fit it. Use the image selector to browse the packed portraits and technical views. Image 03 is the earlier Blender model and image 16 is the original concept illustration.

## Inspect the model

The Blender viewport starts in Solid shading. Use **Z → Rendered** to inspect materials, **F12** to render and **Numpad 0** to toggle the camera. Drag with the middle mouse button to orbit. The eyelids, irises and skin have more detail in the render than in Solid shading.

Type a frame number in the timeline to load a camera and lighting preset. The timeline is a set of still views.

| Frame | View |
| --- | --- |
| 1 | Low-angle storm portrait, wind and rain |
| 25 | Front at rest, dry studio |
| 49 and 73 | Left and right three-quarter cameras |
| 97 and 121 | Left and right profiles |
| 145 | Rear hair and mantle |
| 169 | Brow, eyes and mouth |
| 193 | Moustache, beard, braid and keeper |
| 217 | Hairline |
| 241 | Armor and clasp |
| 265 | Low-angle studio portrait |

The clay and wireframe images are separate diagnostic renders. The wireframe shows the facial quads with the final subdivision modifier turned off. The base of the neck terminates inside the costume.

## Make a variation

Select **00 THOR | Portrait controls** in the Outliner and expand **Object Properties → Custom Properties**.

- **Expression** blends from the resting sculpt at 0 to the compressed brow and lip at 1.
- **Gaze horizontal** and **Gaze vertical** rotate the two eyes in degrees relative to their modeled orientation.
- **Wind** interpolates between the settled groom and the windblown locks. The displacement uses Geometry Nodes and a vector stored per hair point.
- **Rain** changes the roughness of the skin, iron and straps. **Storm** switches the sky, lightning, rain streaks and individual droplets on or off and changes studio light levels. Use 0 or 1 for Storm.

The preset keys override manual changes when the frame changes. To keep a variant, save a copy and insert keys on the controller at your chosen frame. The Anatomy, Eyes, Groom, Costume, Detail, Lighting and Squall collections let you isolate individual components. The brows are in Groom.

## What is included

The upper torso has a 72,597-vertex facial and neck mesh, editable native hair curves, three woven beard sections, separate shaped plates, a fur mantle and a bronze clasp. The close-up shading combines 2048 × 2048 color and normal textures, a new 4096 × 4096 facial relief texture, painted regions generated from the facial geometry and procedural material detail. The final crown adjustment used Cycles render regions. Intel Open Image Denoise processed the assembled renders with their normal and albedo passes. For a fast local preview, set the resolution scale to 35% and the sample count to 16. For final images use more samples and enable Cycles denoising if available.

This is a portrait asset for visual development. The eye surface approximates the cornea with a shaped cap and a clear coat. The groom is posed. Individual filaments and garment layers can overlap, especially at the shoulders or between the wind presets. The storm set is framed for the first camera. The project contains no full body, hand, hammer, speech rig, cloth simulation, ocean simulation or animated performance.

## Asset credits

The sculpt began with the previous Thor model for The Last Verdict. The original head used CC0 geometry and morph targets from the [MakeHuman project](https://github.com/makehumancommunity/makehuman), including contributions by Manuel Bastioni and the MakeHuman team. The packed face regions use CC0 textures by jartur69 and Mindfront from the [MakeHuman Community skin collection](https://files2.makehumancommunity.org/asset_packs/skins02/). Modeling, custom materials, guides, geometry and lighting were built directly with Blender Python. The gallery includes the original Blender render for comparison.
