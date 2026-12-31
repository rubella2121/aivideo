# The Last Verdict · Episode 01 production files

The full screenplay, audio, English subtitles and shot plan run for 96 seconds. The separate 45.5-second prologue has a full edit in the prologue folder. Three silent Wan 2.2 motion takes are in takes. The complete episode still needs picture generation. The reference frames are starting images. This folder is a portable Node project using selected Open Generative AI engine modules. It is not an importable Electron or Vibe Workflow project.

## Recut the 45.5-second prologue

The two exported MP4 files play on their own. The prologue folder also lets you recut the short on a CPU with no service, API key, model weights or Blender installation. Extract the whole archive before starting. The footage includes rendered performances for the soldier, Mara and the mechanic, depth passes for the layered shots, the three Wan takes and a stereo mix. The new prologue ends at the bell mystery. The longer screenplay adds the full challenge, rules and outcome.

Use Python 3.11 or 3.12, FFmpeg with libass, ffprobe, Open Sans Semibold and Noto Serif. With these dependencies available, run the following from the prologue folder. The full list of numbers renders every segment in order. Each number identifies its first frame. Rebuild only changed segments by moving their old MP4 files out of the renders folder. The textless 720 by 1280 intermediate and both release versions go to exports. The larger captioned version is upscaled. This is a CPU edit and can take several minutes.

```sh
python -m pip install numpy opencv-python-headless
python reel.py 0 59 122 175 245 286 310 369 412 473 524 560 585 648 708 768
python release.py encode
```

Change timing and camera moves in reel.py, effects in optics.py and words in release.py. The audio is a finished mix, so moving story beats also requires an audio edit. The character poses are baked into the edit. Recreating those performances from scratch would require the neural models. Shot 02 shows a grip tightening on the bell. Shots 09 and 11 carry Thor's entrance and the attack. Some court, battlefield and factory shots use depth and motion effects on artwork. The dialogue animation is approximate.

## Full episode files

- Episode-01.md contains the shooting script and series rules.
- Episode-01.wav is the stereo mix at 48 kHz. Episode-01.en.srt contains the spoken words.
- edit.json contains 32 shots. Times use 24 fps. The first frame is inclusive and the stop frame is exclusive. The last 42 frames carry the title.
- frames contains 16 vertical starting images based on the original designs. Some setups recur in the edit.
- guide contains isolated lines for the on-camera speakers. Voice-over and the Judge's fixed clay mask have no mouth animation.
- settings contains relative-path LTX-2.3 settings built with Open Generative AI's Wan2GP catalog. The runner resolves the media on this computer and uses the Wan2GP audio prompt option AS for visible speech. The dialogue must still be checked for timing on generated footage.

## Optional 96-second episode render

Use Node.js 22 or newer. Run the commands from this folder. Only the first command runs on a machine without an inference engine.

```sh
node render.cjs check
node render.cjs dry 05
node render.cjs render 05
node render.cjs render
python assemble.py
```

The check rebuilds the portable settings and checks the timing, files, dimensions and frame counts. Dry and render require a separate Wan2GP installation with a compatible GPU, LTX-2.3 22B distilled and its supporting models. Set WAN2GP_DIR to its installation folder and WAN2GP_PYTHON to the path of that installation's Python executable. Wan2GP may download model files. A four-gigabyte laptop GPU is unlikely to suit this render. No API keys are included.

The runner uses the upstream CLI wrapper. Each shot gets a jobs directory and an MP4 under renders. Existing MP4s in renders are preserved. The three motion takes have separate 16 fps timing and are provided for reference. They are not substituted into the full 24 fps cut. Review hand contacts, continuity, the kneeling beat, captions and speech on the generated clips before delivery. Assembly requires Python 3 and FFmpeg including libass and x264, with Noto Serif and Open Sans Semibold installed. It refuses to fill missing shots with stills. The assembled cut uses the supplied mix instead of model-generated sound. It writes Episode-01.mp4.

## Provenance

- Open Generative AI, MIT license, selected modules under oga. Revision d7c7de53ab0478069c22dba733507d0fb9f0ae38 from https://github.com/anil-matcha/open-generative-ai
- Wan2GP command line reference at https://github.com/deepbeepmeep/Wan2GP/blob/main/docs/CLI.md
- The short uses two Wan 2.2 image-to-video takes from https://huggingface.co/spaces/prithivMLmods/Wan2.2-Fast with new photographic designs derived from the original project art. The footage was retimed and graded separately. The four established Sound voices provide dialogue, with both original and new readings.
- The moving hand insert uses https://huggingface.co/spaces/linoyts/wan2-2-i2v-rCM . The portrait performances use https://github.com/KwaiVGI/LivePortrait with ONNX models from https://huggingface.co/myn0908/Live-Portrait-ONNX and manually assigned face regions. The depth model is https://huggingface.co/onnx-community/depth-anything-v2-small . No network connection is needed to play the clips or re-edit the prologue.
- The foley uses edited, filtered field recordings with layered impacts, fitted reverberation and pitch changes. No transition sweeps or music are used.
- Thunder by NPS/Jennifer Jerrett from https://www.nps.gov/yell/learn/photosmultimedia/sounds-thunder.htm
- Storm thunderbolts by stephan, public domain, https://commons.wikimedia.org/wiki/File:Storm_thunderbolts.ogg
- Rain by ジダネ, public domain, https://commons.wikimedia.org/wiki/File:Rain.ogg
- Rain and thunder by Caesar, public domain, https://commons.wikimedia.org/wiki/File:Rain_and_thunder.ogg
- Water by gradha, public domain, https://commons.wikimedia.org/wiki/File:Bathtub_water_splashes.ogg
- Metal by stephan, public domain, https://commons.wikimedia.org/wiki/File:Putting_down_thin_metal_object.ogg
- Ghanta, leather mallet by the_very_Real_Horst, CC0, https://commons.wikimedia.org/wiki/File:274316_the-very-real-horst_ghanta-leather-mallet-2015-05-16.wav
