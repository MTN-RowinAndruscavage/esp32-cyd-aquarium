Import("env")
import os

framework_dir = env.PioPlatform().get_package_dir("framework-arduinoespressif32")
libs_dir = os.path.join(framework_dir, "libraries")

extra = []
for name in ["FS", "Network"]:
    p = os.path.join(libs_dir, name, "src")
    if os.path.isdir(p):
        extra.append(p)

env.Append(CPPPATH=extra)
