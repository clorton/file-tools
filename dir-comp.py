#!/usr/bin/env python3
from argparse import ArgumentParser
from hashlib import md5, sha1, sha256, blake2b
from pathlib import Path


def main(dir1: str, dir2: str, algorithm: str = "blake2b") -> None:

    dir1 = Path(dir1)
    dir2 = Path(dir2)

    algorithm = algorithm.lower()

    algo = {
        "md5": md5,
        "sha1": sha1,
        "sha256": sha256,
        "blake2b": blake2b
    }[algorithm]

    if not dir1.is_dir() or not dir2.is_dir():
        raise ValueError("Both dir1 and dir2 must be valid directories.")

    files1 = {f.name for f in dir1.iterdir() if f.is_file()}
    files2 = {f.name for f in dir2.iterdir() if f.is_file()}

    only_in_dir1 = files1 - files2
    only_in_dir2 = files2 - files1
    in_both = files1 & files2

    print("\nFiles in both directories:")
    all_same = True
    for f in in_both:
        hash1 = get_hash(dir1 / f, algo)
        hash2 = get_hash(dir2 / f, algo)
        same = hash1 == hash2
        status = ["DIFFER", "MATCH"][same]
        print(f"  {f}: {status}")
        all_same = all_same and same

    print("\nOverall comparison result:", "ALL FILES MATCH" if all_same else "SOME FILES DIFFER")

    print("\nFiles only in dir1:")
    for f in only_in_dir1:
        print(f"  {f}")

    print("\nFiles only in dir2:")
    for f in only_in_dir2:
        print(f"  {f}")

    return


def get_hash(file_path: Path, algo) -> str:
    with file_path.open("rb") as file:
        hasher = algo()
        while chunk := file.read(512):
            hasher.update(chunk)

    return hasher.hexdigest()


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("-d1", "--dir1", required=True, help="First directory to compare")
    parser.add_argument("-d2", "--dir2", required=True, help="Second directory to compare")
    parser.add_argument("-a", "--algorithm", default="MD5", help="Hash algorithm to use for file comparison")

    args = parser.parse_args()

    main(args.dir1, args.dir2, args.algorithm)
