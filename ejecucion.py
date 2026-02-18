import subprocess

comando = subprocess.run(["echo","hola todos"], capture_output=True, text=True)

print("salida:")
print(comando.stdout)
