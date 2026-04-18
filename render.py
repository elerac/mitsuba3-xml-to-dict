import argparse
from pathlib import Path

import numpy as np
import mitsuba as mi

from mitsuba3_xml_to_dict import mitsuba3_xml_to_dict

mi.set_variant("scalar_rgb")


def compare_scene(
    scene_path: str | Path,
    spp: int = 16,
    write_images: bool = False,
    output_dir: str | Path | None = None,
) -> dict[str, float | bool]:
    scene_path = Path(scene_path).resolve()

    xml_scene = mi.load_file(str(scene_path), optimize=False)  # type: ignore
    xml_image = mi.render(xml_scene, seed=1234, spp=spp)
    xml_np = np.array(xml_image, dtype=np.float32)

    scene_dict = mitsuba3_xml_to_dict(scene_path)
    dict_scene = mi.load_dict(scene_dict, optimize=False)  # type: ignore
    dict_image = mi.render(dict_scene, seed=1234, spp=spp)
    dict_np = np.array(dict_image, dtype=np.float32)

    abs_diff = np.abs(xml_np - dict_np)

    rmse = float(np.sqrt(np.mean((xml_np - dict_np) ** 2)))
    max_diff = float(np.max(abs_diff))
    max_rel_diff = float(np.max(abs_diff / np.maximum(np.abs(xml_np), 1e-8)))

    if write_images:
        target_dir = Path(output_dir).resolve() if output_dir is not None else scene_path.parent
        target_dir.mkdir(parents=True, exist_ok=True)
        mi.util.write_bitmap(str(target_dir / "xml_render.exr"), xml_image)
        mi.util.write_bitmap(str(target_dir / "dict_render.exr"), dict_image)

    return {
        "rmse": rmse,
        "max_diff": max_diff,
        "max_rel_diff": max_rel_diff,
        "exact_match": bool(np.array_equal(xml_np, dict_np)),
        "matched": bool(np.allclose(xml_np, dict_np, rtol=1e-5, atol=1e-6)),
    }


def main():
    parser = argparse.ArgumentParser(description="Render a scene from XML and dict representations and compare the results.")
    parser.add_argument("scene_path", type=str, help="Path to the Mitsuba 3 XML scene file.")
    parser.add_argument("--spp", type=int, default=16, help="Samples per pixel for rendering (lower = faster but noisier).")
    parser.add_argument("--write-images", action="store_true", help="Write XML and dict EXR images.")
    parser.add_argument("--output-dir", type=str, default=None, help="Directory where images are written (defaults to the scene directory).")
    args = parser.parse_args()

    scene_path = Path(args.scene_path).resolve()
    print(scene_path)

    result = compare_scene(
        scene_path,
        spp=args.spp,
        write_images=args.write_images,
        output_dir=args.output_dir,
    )

    if args.write_images:
        target_dir = Path(args.output_dir).resolve() if args.output_dir is not None else scene_path.parent
        print(f"Wrote images to: {target_dir}")

    print(f"RMSE: {result['rmse']:.6e}")
    print(f"Max Absolute Difference: {result['max_diff']:.6e}")
    print(f"Max Relative Difference: {result['max_rel_diff']:.6e}")
    print(f"Exact Match: {result['exact_match']}")
    print(f"Matched: {result['matched']}")


if __name__ == "__main__":
    main()
