import os
import subprocess
import sys

def run_python_file(working_directory, file_path, args=[]):
    
    full_path = os.path.join(working_directory, file_path)
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(full_path)
    
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'
    if not abs_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        cmd = [sys.executable, abs_file_path]
        if args:
            cmd.extend(args)
        completed_process = subprocess.run(
            cmd,
            capture_output=True,
            timeout=30,
            cwd=abs_working_dir,
            text=True,
            check=True
        )
    except subprocess.CalledProcessError as e:
        return f'STDOUT:\n{e.stdout} \nSTDERR:\n{e.stderr}' + f"Process existed with code {e.returncode}"

    except Exception as e:
        return f'Error: executing Python file: {e}'
    output = []
    if completed_process.stdout:
        output.append(f"STDOUT: \n{completed_process.stdout}")
    if completed_process.stderr:
        output.append(f"STDERR:\n{completed_process.stderr}")

    return "\n".join(output) if output else "No output produced."
    