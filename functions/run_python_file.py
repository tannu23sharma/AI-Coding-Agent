import os
import subprocess
import sys
from google.genai import types

def run_python_file(working_directory: str, file_path: str, args = []):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
            
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: "{file_path}" is not in the working directory'

    if not os.path.isfile(abs_file_path):
        return f'Error: "{file_path}" is not a file'

    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a python file'

    try:
        final_args = [sys.executable, file_path]
        final_args.extend(args)
        output = subprocess.run(
            final_args,
            cwd=abs_working_dir,
            timeout=30,
            capture_output = True
            )
        final_string =f"""
            STDOUT:{output.stdout}
            STDERR:{output.stderr}
            Exit code: {output.returncode}
        """
        if output.stdout == "" and output.stderr == "":
            final_string = "No output produced\n"
        if output.returncode != 0:
            final_string += f"Process exited with code {output.returncode}" 
        return final_string
    except Exception as e:
        return f'Error: excuting python file: {e}'
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python code in the file, accepts additional CLI args as optional array.",
    parameters= types.Schema(
        type = types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type= types.Type.STRING,
                description= "The file to run relaive to working directory"
            ),
            "args": types.Schema(
                type= types.Type.ARRAY,
                description="Optional array of strings to  be used as the CLI args",
                items=types.Schema(
                    type=types.Type.STRING,
                )
            ),
        },
    ),
)
