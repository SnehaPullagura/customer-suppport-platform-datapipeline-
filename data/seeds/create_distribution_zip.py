"""
Cross-Platform Zip Exporter for Enterprise Customer Data Platform.
Creates standard POSIX-compliant ZIP archive with forward slashes (/) for all entries,
ensuring compatibility with Linux, macOS, Replit, and CI/CD validation bots.
"""

import os
import sys
import zipfile

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
OUTPUT_ZIP_1 = os.path.join(BASE_DIR, "customer_data_platform_project.zip")
OUTPUT_ZIP_2 = os.path.abspath("D:/customer_data_platform_project.zip")

EXCLUDE_DIRS = {
    "node_modules",
    "dist",
    "__pycache__",
    ".pytest_cache",
    "venv",
    ".venv",
    ".mypy_cache",
    ".ruff_cache",
}

EXCLUDE_FILES = {
    "cdp_local.db",
    "customer_data_platform_project.zip",
}


def create_export_zip(target_zip_path: str):
    print(f"Creating export archive at: {target_zip_path}")
    if os.path.exists(target_zip_path):
        os.remove(target_zip_path)

    total_files = 0
    with zipfile.ZipFile(target_zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zipf:
        for root, dirs, files in os.walk(BASE_DIR, topdown=True):
            # Prune excluded directories
            dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]

            for file in files:
                if file in EXCLUDE_FILES or file.endswith(".zip") or file.endswith(".pyc"):
                    continue

                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, BASE_DIR)

                # CRITICAL: Always use POSIX forward slashes for ZIP archive entry names!
                posix_arcname = rel_path.replace("\\", "/")

                # Write file with explicit POSIX permissions
                zip_info = zipfile.ZipInfo.from_file(full_path, arcname=posix_arcname)
                # Ensure normal permissions (0o644)
                zip_info.external_attr = 0o644 << 16
                with open(full_path, "rb") as f_in:
                    zipf.writestr(zip_info, f_in.read(), compress_type=zipfile.ZIP_DEFLATED)
                total_files += 1

    size_mb = os.path.getsize(target_zip_path) / (1024 * 1024)
    print(f"Successfully packaged {total_files} files into {target_zip_path} ({size_mb:.2f} MB)")


if __name__ == "__main__":
    create_export_zip(OUTPUT_ZIP_1)
    create_export_zip(OUTPUT_ZIP_2)
