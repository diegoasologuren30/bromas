import subprocess

subprocess.Popen(
   ["/bin/bash","-c", "echo hola mundo"],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL
)
