import subprocess

def run_nmap():
    command = ["nmap", "-p", "22", "--script=banner", "scanme.nmap.org"]
    process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    stdout, stderr = process.communicate()

    if process.returncode != 0:
        print(f"Error occurred: {stderr.decode().strip()}")
    else:
        print(stdout.decode().strip())

run_nmap()
