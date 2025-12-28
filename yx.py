#!/usr/bin/env python3
"""
YX - Your eXtensions organizer
A simple CLI tool to organize files in directories
"""

import os
import shutil
import argparse
from pathlib import Path
from collections import defaultdict
from datetime import datetime


class FileOrganizer:
    """Organize files in a directory by various criteria"""

    def __init__(self, directory: str, dry_run: bool = False):
        self.directory = Path(directory)
        self.dry_run = dry_run

        if not self.directory.exists():
            raise ValueError(f"Directory {directory} does not exist")
        if not self.directory.is_dir():
            raise ValueError(f"{directory} is not a directory")

    def organize_by_extension(self, create_others: bool = True):
        """Organize files by their extensions into subdirectories"""
        files_by_ext = defaultdict(list)

        # Collect files
        for item in self.directory.iterdir():
            if item.is_file():
                ext = item.suffix.lower() if item.suffix else '.no_extension'
                files_by_ext[ext].append(item)

        # Create directories and move files
        moved_count = 0
        for ext, files in files_by_ext.items():
            # Clean up extension name for folder
            folder_name = ext[1:] if ext.startswith('.') else ext
            if folder_name == 'no_extension' and not create_others:
                continue

            target_dir = self.directory / folder_name

            if self.dry_run:
                print(f"[DRY RUN] Would create directory: {target_dir}")
                for file in files:
                    print(f"[DRY RUN] Would move: {file.name} -> {target_dir / file.name}")
                moved_count += len(files)
            else:
                target_dir.mkdir(exist_ok=True)
                for file in files:
                    target_path = target_dir / file.name
                    # Handle name conflicts
                    counter = 1
                    while target_path.exists():
                        stem = file.stem
                        target_path = target_dir / f"{stem}_{counter}{file.suffix}"
                        counter += 1

                    shutil.move(str(file), str(target_path))
                    print(f"Moved: {file.name} -> {target_path.relative_to(self.directory)}")
                    moved_count += 1

        return moved_count

    def organize_by_size(self, small_mb: float = 1, large_mb: float = 10):
        """Organize files by size into small/medium/large subdirectories"""
        small_bytes = small_mb * 1024 * 1024
        large_bytes = large_mb * 1024 * 1024

        files_by_size = {'small': [], 'medium': [], 'large': []}

        # Collect files
        for item in self.directory.iterdir():
            if item.is_file():
                size = item.stat().st_size
                if size < small_bytes:
                    files_by_size['small'].append(item)
                elif size < large_bytes:
                    files_by_size['medium'].append(item)
                else:
                    files_by_size['large'].append(item)

        # Create directories and move files
        moved_count = 0
        for category, files in files_by_size.items():
            if not files:
                continue

            target_dir = self.directory / category

            if self.dry_run:
                print(f"[DRY RUN] Would create directory: {target_dir}")
                for file in files:
                    size_mb = file.stat().st_size / (1024 * 1024)
                    print(f"[DRY RUN] Would move: {file.name} ({size_mb:.2f}MB) -> {target_dir / file.name}")
                moved_count += len(files)
            else:
                target_dir.mkdir(exist_ok=True)
                for file in files:
                    target_path = target_dir / file.name
                    counter = 1
                    while target_path.exists():
                        stem = file.stem
                        target_path = target_dir / f"{stem}_{counter}{file.suffix}"
                        counter += 1

                    shutil.move(str(file), str(target_path))
                    size_mb = file.stat().st_size / (1024 * 1024)
                    print(f"Moved: {file.name} ({size_mb:.2f}MB) -> {target_path.relative_to(self.directory)}")
                    moved_count += 1

        return moved_count

    def list_files(self, show_size: bool = False, show_date: bool = False):
        """List all files in the directory with optional details"""
        files = [f for f in self.directory.iterdir() if f.is_file()]

        if not files:
            print("No files found in directory")
            return

        print(f"\nFiles in {self.directory}:")
        print("-" * 60)

        for file in sorted(files):
            info = [file.name]

            if show_size:
                size = file.stat().st_size
                if size < 1024:
                    info.append(f"{size}B")
                elif size < 1024 * 1024:
                    info.append(f"{size/1024:.1f}KB")
                else:
                    info.append(f"{size/(1024*1024):.1f}MB")

            if show_date:
                mtime = datetime.fromtimestamp(file.stat().st_mtime)
                info.append(mtime.strftime("%Y-%m-%d %H:%M"))

            print("  ".join(info))


def main():
    parser = argparse.ArgumentParser(
        description="YX - Your eXtensions organizer: Organize files in directories",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  yx organize -d ~/Downloads -m extension
  yx organize -d ~/Downloads -m size --dry-run
  yx list -d ~/Documents --size --date
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Command to execute')

    # Organize command
    organize_parser = subparsers.add_parser('organize', help='Organize files in a directory')
    organize_parser.add_argument('-d', '--directory', default='.',
                                help='Directory to organize (default: current directory)')
    organize_parser.add_argument('-m', '--method', choices=['extension', 'size'],
                                default='extension',
                                help='Organization method (default: extension)')
    organize_parser.add_argument('--dry-run', action='store_true',
                                help='Show what would be done without making changes')
    organize_parser.add_argument('--small-mb', type=float, default=1,
                                help='Size threshold for small files in MB (for size method)')
    organize_parser.add_argument('--large-mb', type=float, default=10,
                                help='Size threshold for large files in MB (for size method)')

    # List command
    list_parser = subparsers.add_parser('list', help='List files in a directory')
    list_parser.add_argument('-d', '--directory', default='.',
                           help='Directory to list (default: current directory)')
    list_parser.add_argument('--size', action='store_true',
                           help='Show file sizes')
    list_parser.add_argument('--date', action='store_true',
                           help='Show modification dates')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    try:
        if args.command == 'organize':
            organizer = FileOrganizer(args.directory, dry_run=args.dry_run)

            if args.method == 'extension':
                count = organizer.organize_by_extension()
                action = "Would move" if args.dry_run else "Moved"
                print(f"\n{action} {count} file(s)")
            elif args.method == 'size':
                count = organizer.organize_by_size(args.small_mb, args.large_mb)
                action = "Would move" if args.dry_run else "Moved"
                print(f"\n{action} {count} file(s)")

        elif args.command == 'list':
            organizer = FileOrganizer(args.directory)
            organizer.list_files(show_size=args.size, show_date=args.date)

    except Exception as e:
        print(f"Error: {e}")
        return 1

    return 0


if __name__ == '__main__':
    exit(main())
