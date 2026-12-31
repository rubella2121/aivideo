# The Last Verdict
## Character studies for episode 01, Let Me Stay Dead

Open **The-Last-Verdict-Cast.blend** in Blender. The project was built and tested in Blender 4.3.2. The textures and portrait references are packed in the project. No extensions, external scripts or paid services are required.

### View the cast on your computer

- In **Layout**, choose a character from the Scene menu in the top bar. The file opens on Thor in Solid shading for responsive editing. The eyes, skin and metal look different in this view because it omits the final shaders. Press **Z** and choose **Rendered** to see the studio lighting.
- In **Rendering**, hover over the image and press **Home** to fit the cast sheet. Choose images 01 through 05 from the image selector to see the finished portraits. Image 06 shows three more views of Thor.
- Each scene has four cameras. Enter frame **1** for the main portrait, **25** for the front, **49** for the opposite angle or **73** for the profile. These are camera switches. Use **Numpad 0** to toggle the camera view and drag the middle mouse button to orbit.
- Select the numbered **Bust and gaze** object in the Outliner. In **Object Properties → Custom Properties**, adjust the two gaze angles in degrees. Set both to zero to restore the original expression. Rotating the object turns the whole bust.
- Press **F12** to render the active camera. For a faster test set resolution to 35% and Cycles render samples to 16. The bundled portraits used additional noise reduction and sharpening. Your own renders will differ slightly.

### Scope

Thor, the Soldier, Mara, the Mechanic and the First Judge are head and shoulder models. Their hair, eyes, clothing, accessories and lights are editable. They have no full bodies, armatures, mouth controls or performance animation. Close side views can reveal overlaps where strands, collars and armor meet. The separate files in the Individual folder each contain one bust and four cameras. Use the combined file for gaze controls, camera markers and the gallery.

### Sources

The facial geometry uses the CC0 hm08 base mesh and morph targets from [MakeHuman](https://github.com/makehumancommunity/makehuman), with work by Manuel Bastioni and the MakeHuman contributors. The characters have additional modeling, asymmetry, eyes, custom hair, materials, costumes and accessories.

The packed facial texture regions use CC0 MakeHuman Community assets. The [male skin collection](https://files2.makehumancommunity.org/asset_packs/skins02/) supplied jartur69’s middle-aged Slavic male texture for Thor and Mindfront’s Aksel texture for the Soldier, with normal detail for both. The [female skin collection](https://files2.makehumancommunity.org/asset_packs/skins01/) supplied Cutoff3d’s enhanced Indian female texture for Mara and onlytheghosts’ young Eurasian female texture for the Mechanic. The First Judge has a procedural surface.

Rendered in Blender Cycles. Portraits were processed with Intel Open Image Denoise and ImageMagick.
