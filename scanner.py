import subprocess
from pathlib import Path

# # Get the list of the all user packages installed
# package_list = subprocess.run(['adb', 'shell', 'pm', 'list', 'packages', '-3'], capture_output=True, text=True)

# # Split the output into lines and extract package names
# package_names = [line.split(':')[1] for line in package_list.stdout.splitlines()]

# # Reading path for apk
# for package in package_names:
#     #Get the apk path for each package
#     apk_path = subprocess.run(['adb', 'shell', 'pm', 'path', package], capture_output=True, text=True)

#     #Export the apk file to the local machine
#     remote_paths = [
#         line.removeprefix('package:')
#         for line in apk_path.stdout.splitlines()
#     ]
   
#     # Make folder to store the apk files
#     package_folder = Path("apks") / package
#     package_folder.mkdir(parents=True, exist_ok=True)
        
#      # Pull the apk files from the device to the computer
#     for remote_path in remote_paths:
#         subprocess.run(['adb', 'pull', str(remote_path), str (package_)])
     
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