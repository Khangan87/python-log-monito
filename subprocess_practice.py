import subprocess
result = subprocess.run(
    ["ps", "-A"],
    capture_output=True,
    text=True
)
print("Running processes:", result.stdout)
print("return code:", result.returncode)

