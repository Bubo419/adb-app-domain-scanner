import subprocess
import zipfile
import shutil
import csv
import sys
from pathlib import Path

# Check if ADB is installed and accessible
try:
    # Get the list of the all user packages installed
    package_list = subprocess.run(['adb', 'shell', 'pm', 'list', 'packages', '-3'], capture_output=True, text=True, check=True)

    # Split the output into lines and extract package names
    package_names = [line.split(':')[1] for line in package_list.stdout.splitlines()]
    print(f"\033[32mNumber of user packages: {len(package_names)}\033[0m")

    # Reading path for apk
    for package in package_names:
        #Get the apk path for each package
        apk_path = subprocess.run(['adb', 'shell', 'pm', 'path', package], capture_output=True, text=True, check=True)

        #Export the apk file to the local machine
        remote_paths = [
            line.removeprefix('package:')
            for line in apk_path.stdout.splitlines()
        ]
    
        # Make folder to store the apk files
        package_folder = Path("apks") / package
        package_folder.mkdir(parents=True, exist_ok=True)

         # Pull the apk files from the device to the computer
        for remote_path in remote_paths:
            subprocess.run(['adb', 'pull', str(remote_path), str (package_folder)], check=False)
except FileNotFoundError:
    print("\033[31mError: ADB was not found. Install Android Platform Tools and add adb to PATH.\033[0m")
    sys.exit(1)
except subprocess.CalledProcessError as error:
    details = error.stderr.strip() if error.stderr else str(error)
    print(f"\033[31mError: an ADB command failed: {details}\033[0m")
    sys.exit(1)

print("\033[32mAPK files exported successfully.\033[0m")

# Changing the domains file based on the existence of the testing file
domains_local_file = Path('domains.local.txt')
domains_public_file = Path('domains.txt')

if domains_local_file.exists():
    domains_folder = domains_local_file
else:
    domains_folder = domains_public_file

# Extracting the domains from the configuration file
with open(domains_folder, 'r') as file:
    all_domains = file.read().splitlines()
    all_domains = [domain for domain in all_domains if not domain.strip().startswith("#")]

results: list[dict[str, str]] = []

# Indexing apk files form subfolders
print("\033[32mScan started...\033[0m")
for apk_folder in Path("apks").iterdir():
    print(f"Scanning folder: {apk_folder.name}")
    for apk_file in apk_folder.glob("*.apk"):
        # Scanning each APK file
        with zipfile.ZipFile(apk_file, "r") as archive:
            for entry in archive.infolist():
                data = archive.read(entry)
                code = data.decode("utf-8", errors="replace")
                # Comparing code with domains
                for domain in all_domains:
                    if domain.lower() in code.lower():
                        print("Found package with domain")
                        results.append({
                            "Package": apk_folder.name,
                            "ApkFile": apk_file.name,
                            "Entry": entry.filename,
                            "Domain": domain
                        })

if len(results) > 0:
    # Exporting the results to a CSV file
    print(f"\033[32mCompleted, {len(results)} hits found.\033[0m")
    with open("scan_results.csv", "w", newline="", encoding="utf-8") as output_file:
        writer = csv.DictWriter(output_file, fieldnames=["Package", "ApkFile", "Entry", "Domain"])
        writer.writeheader()
        writer.writerows(results)
        print('Results exported to "scan_results.csv" in the current directory.')
else:
    print("\033[32mCompleted with no hits found.\033[0m")

# Deleting the temporary folder with APK files
shutil.rmtree("apks")
print("Script completed successfully.")