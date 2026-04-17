# Mitsuba 3 XML to Python Dict

Convert a Mitsuba 3 XML scene file into the equivalent Python dictionary format used by `mi.load_dict()`.

This repository provides a small utility for users who want to work with Mitsuba 3 scenes programmatically in Python while starting from existing XML scene descriptions.

## Usage 

```python
import mitsuba as mi
from mitsuba3_xml_to_dict import mitsuba3_xml_to_dict

mi.set_variant("scalar_rgb")

scene_path = "scene.xml"

scene_dict = mitsuba3_xml_to_dict(scene_path)
scene = mi.load_dict(scene_dict)
image = mi.render(xml_scene, spp=16)

# For comparison, loading the original XML directly would be:
# xml_scene = mi.load_file(scene_path)
# xml_image = mi.render(xml_scene, spp=16)
```

## Evaluation

The converter was evaluated on 32 scenes from the official Mitsuba 3 gallery:
https://mitsuba.readthedocs.io/en/stable/src/gallery.html

### Evaluation setup

- **Scenes**: 32 gallery scenes
- **Samples per pixel**: spp=16
- **Random seed**: seed=1234

For each scene, the rendered image from the converted Python dictionary was compared against the rendered image from the original XML scene.

### Metrics

- **RMSE**: Root Mean Squared Error over all pixels and channels. Lower is better; 0 indicates a perfect match.
- **Max Abs Diff**: Maximum absolute difference observed in any pixel/channel.
- **Max Rel Diff**: Maximum relative difference, normalized by signal magnitude.
- **Exact Match**: True only if every pixel value matches exactly, bit-for-bit.
- **Matched**: True if the two rendered images are numerically close within the tolerance rtol=1e-5, atol=1e-6.

### Results

The results below show that the converted scenes match the original XML renders extremely closely across all tested gallery scenes.

| Mitsuba 3 Gallery Name | RMSE | Max Abs Diff | Max Rel Diff | Exact Match | Matched |
|---|---:|---:|---:|---|---|
| Bathroom | 1.650420e-08 | 5.722046e-06 | 2.866784e-07 | False | True |
| Salle de bain | 3.242315e-08 | 2.288818e-05 | 3.133574e-07 | False | True |
| Bedroom | 6.877053e-09 | 1.907349e-06 | 3.560741e-07 | False | True |
| Pontiac GTO 67 | 3.641712e-10 | 2.384186e-07 | 3.238691e-07 | False | True |
| Japanese Classroom | 1.109136e-09 | 9.536743e-07 | 3.276178e-07 | False | True |
| Coffee Maker | 6.438874e-10 | 2.384186e-07 | 3.328412e-07 | False | True |
| Cornell Box | 1.239372e-09 | 1.907349e-06 | 3.115184e-07 | False | True |
| Curly hair | 3.758312e-10 | 2.384186e-07 | 3.335286e-07 | False | True |
| The Breakfast Room | 7.162049e-10 | 2.384186e-07 | 3.221601e-07 | False | True |
| Dragon | 1.112430e-09 | 4.768372e-07 | 2.189445e-07 | False | True |
| Fur ball | 1.252497e-10 | 5.960464e-08 | 3.480952e-07 | False | True |
| Glass of water | 9.537143e-10 | 3.576279e-07 | 3.506264e-07 | False | True |
| Hair curls | 5.978823e-11 | 4.470348e-08 | 2.869599e-07 | False | True |
| Victorian Style House | 1.542984e-09 | 4.768372e-07 | 3.222873e-07 | False | True |
| Country Kitchen | 4.828658e-09 | 3.814697e-06 | 2.736189e-07 | False | True |
| Lamp | 8.643880e-10 | 4.768372e-07 | 3.211197e-07 | False | True |
| Lego Bulldozer | 1.900096e-10 | 5.960464e-08 | 2.649141e-07 | False | True |
| Grey & White Room | 1.418273e-08 | 7.629395e-06 | 3.436593e-07 | False | True |
| The White Room | 7.383586e-09 | 3.814697e-06 | 3.031253e-07 | False | True |
| Modern Living Room | 1.304772e-09 | 3.576279e-07 | 3.247447e-07 | False | True |
| Material preview | 1.724671e-09 | 3.576279e-07 | 3.115064e-07 | False | True |
| Sci-Fi Rover | 0.000000e+00 | 0.000000e+00 | 0.000000e+00 | True | True |
| Spaceship | 1.534307e-10 | 5.960464e-08 | 2.931715e-07 | False | True |
| Wooden Staircase | 9.052794e-10 | 2.384186e-07 | 3.035153e-07 | False | True |
| Modern Hall | 1.718020e-09 | 9.536743e-07 | 3.005403e-07 | False | True |
| Straight hair | 1.937212e-10 | 1.192093e-07 | 2.535840e-07 | False | True |
| Teapot | 1.322323e-09 | 9.536743e-07 | 3.250139e-07 | False | True |
| Teapot full | 8.647680e-10 | 4.768372e-07 | 3.071071e-07 | False | True |
| Veach Ajar | 3.801371e-09 | 1.907349e-06 | 2.856936e-07 | False | True |
| Veach bidir | 2.432276e-09 | 1.430511e-06 | 3.380327e-07 | False | True |
| Veach MIS | 3.650529e-09 | 1.430511e-06 | 3.306942e-07 | False | True |
| Volumetric caustics | 1.245332e-09 | 9.536743e-07 | 3.479423e-07 | False | True |
