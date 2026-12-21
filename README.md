# ADB in-app domains scanner
This python utility pull packages downloaded by user from android device, scans it for integrated domains find matches with your configured domains and export it to CSV table.

## Requirements
- [Installed ADB](https://developer.android.com/tools/releases/platform-tools) and available from `PATH`
- Android device with [allowed USB debugging](https://developer.android.com/tools/adb#Enabling), connected and authorized in ADB
- Installed Python 3

## How it works 
1. Get list of installed user packages with `adb shell pm list packages -3`.
2. Get their path in system with `adb shell pm path`.
3. Pull each APK file into a temporary `apks/` directory.
4. Read every APK and try to find matching domains with your configuration in `domains.txt`
5. Writes matches intro `scan_results.csv` file.
6. Removes `apks/` dir.

## Usage

### Instalation 
Clone git repo directly form github using:
```bash
git clone https://github.com/Bubo419/adb-app-domain-scanner.git
```
Or download zipped file with github GUI.

### Configure domains
Open [domains.txt](domains.txt) file and write domains for what you want scan. Write one domain per line without # (domains starting on # will be ignored):
```domains.txt
example.com
api.example.com
```
### Start scanning
1. Make sure you have the correctly connected your device via ADB (after typing `adb devices` in your shell you will should see `status device`) and configured `domains.txt`.
2. Start the script in your terminal using: `python scanner.py`.
3. Wait for finish, it can take a while. 
4. Script ends after you get `Script completed successfully.` message in terminal

**🟠 Don't disconnect your device from pc while scan is running.**

### Domains table
The script exports matching domains and application where is domain found in intro `scan_results.csv`. Table contains this columns:

| Column | Description |
|---|---|
| `Package` | Name of package in Android |
| `ApkFile` | Name of APK file |
| `Entry` | Path inside the APK |
| `Domain` | Matched configured domain |

## Important notices 
- Script scans only packages installed by user.
- Match is case-insensitive.
- A match constitutes textual evidence, not proof that the domain is active.
- Script is completely local.

## License 
This project is licensed under the [MIT](LICENSE).