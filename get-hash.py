#!/usr/bin/env python3
from argparse import ArgumentParser
from hashlib import md5, sha1, sha256, blake2b
from pathlib import Path


def main(filespec: str, algorithm: str = "MD5") -> None:

    algorithm = algorithm.lower()
    if algorithm not in ["md5", "sha1", "sha256", "blake2b"]:
        raise ValueError(f"{algorithm} not recognized. Please use one of ['md5', 'sha1', 'sha256', 'blake2b']")
    
    algos = {
        "md5": md5,
        "sha1": sha1,
        "sha256": sha256,
        "blake2b": blake2b
    }

    for filename in Path.cwd().glob(filespec):
        if not filename.is_file():
            continue
        with filename.open("rb") as file:
            algo = algos[algorithm]()
            while chunk := file.read(512):
                algo.update(chunk)
            print(f"{filename}: {algo.hexdigest()}")

    return


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("-f", "--filespec", default="*")
    parser.add_argument("-a", "--algorithm", default="MD5")

    args = parser.parse_args()

    main(args.filespec, args.algorithm)
