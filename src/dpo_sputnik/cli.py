import argparse
from pathlib import Path

from rasterio.errors import RasterioError

from dpo_sputnik.mask import write_mask
from dpo_sputnik.scene import Scene


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Urban park vegetation analysis")
    commands = parser.add_subparsers(dest="command", required=True)
    mask = commands.add_parser("mask", help="Build a vegetation GeoTIFF for a scene")
    mask.add_argument("--scene", type=Path, required=True, help="Path to scene.json")
    mask.add_argument("--threshold", type=float, required=True)
    mask.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        scene = Scene.from_manifest(args.scene)
        if args.output.resolve() == args.scene.resolve():
            raise ValueError("Output must be distinct from scene.json")
        write_mask(scene, args.threshold, args.output)
    except (OSError, RasterioError, ValueError) as error:
        parser.error(str(error))
