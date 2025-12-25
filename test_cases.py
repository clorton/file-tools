#!/usr/bin/env python3

from pathlib import Path

# Create two directories with the same files (both names and content).
def make_dirs_same(base_path: Path, file_count: int) -> tuple[Path, Path]:
    dir1 = base_path / "dir_same_1"
    dir2 = base_path / "dir_same_2"
    dir1.mkdir(parents=True, exist_ok=True)
    dir2.mkdir(parents=True, exist_ok=True)

    for i in range(file_count):
        file_name = f"file_{i:03}.bin"
        create_test_file(dir1, file_name)
        create_test_file(dir2, file_name)

    return dir1, dir2

# Create two directories with different files (both names and content).
def make_dirs_different(base_path: Path, file_count: int) -> tuple[Path, Path]:
    dir1 = base_path / "dir_diff_1"
    dir2 = base_path / "dir_diff_2"
    dir1.mkdir(parents=True, exist_ok=True)
    dir2.mkdir(parents=True, exist_ok=True)

    for i in range(file_count):
        file_name1 = f"file_{i:03}_A.bin"
        file_name2 = f"file_{i:03}_B.bin"
        create_test_file(dir1, file_name1)
        create_test_file(dir2, file_name2)

    return dir1, dir2

# Create two directories with some files the same (name and content) and some different (name and content).
def make_dirs_mixed(base_path: Path, file_count: int) -> tuple[Path, Path]:
    dir1 = base_path / "dir_mixed_1"
    dir2 = base_path / "dir_mixed_2"
    dir1.mkdir(parents=True, exist_ok=True)
    dir2.mkdir(parents=True, exist_ok=True)

    for i in range(file_count):
        if i % 3 == 0:
            file_name = f"file_{i:03}.bin"
            create_test_file(dir1, file_name)
            create_test_file(dir2, file_name)
        else:
            file_name1 = f"file_{i:03}_A.bin"
            file_name2 = f"file_{i:03}_B.bin"
            create_test_file(dir1, file_name1)
            create_test_file(dir2, file_name2)

    return dir1, dir2

# Create two directories with some files the same (name and content), some files with the same name but different content, and some files only in one or the other directory.
def make_dirs_varied(base_path: Path, file_count: int) -> tuple[Path, Path]:
    dir1 = base_path / "dir_varied_1"
    dir2 = base_path / "dir_varied_2"
    dir1.mkdir(parents=True, exist_ok=True)
    dir2.mkdir(parents=True, exist_ok=True)

    for i in range(file_count):
        if i % 4 == 0:
            file_name = f"file_{i:03}.bin"
            create_test_file(dir1, file_name)
            create_test_file(dir2, file_name)
        elif i % 4 == 1:
            file_name = f"file_{i:03}.bin"
            create_test_file(dir1, file_name, source=hash_for(file_name + "_1"))
            create_test_file(dir2, file_name, source=hash_for(file_name + "_2"))
        elif i % 4 == 2:
            file_name1 = f"file_{i:03}_A.bin"
            create_test_file(dir1, file_name1)
        else:
            file_name2 = f"file_{i:03}_B.bin"
            create_test_file(dir2, file_name2)

    return dir1, dir2

# Function to create a file in a given directory with 1k of data cryptographically derived from its name.
def create_test_file(dir_path: Path, file_name: str, source: int = None) -> None:
    file_path = dir_path / file_name

    contents = source if source is not None else hash_for(file_name)
    contents = (contents * 64)[:1024]  # Ensure contents is 1k

    with file_path.open("wb") as f:
        data = contents.encode('utf-8')
        f.write(data)

    return


def hash_for(string: str) -> str:
    return f"{hex(hash(string))[-16:].upper():0>16}"


if __name__ == "__main__":
    base_test_path = Path("./test_dirs")
    base_test_path.mkdir(parents=True, exist_ok=True)

    make_dirs_same(base_test_path, 16)
    make_dirs_different(base_test_path, 16)
    make_dirs_mixed(base_test_path, 16)
    make_dirs_varied(base_test_path, 16)
