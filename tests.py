from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def main():
    working_dir = "calculator"
    #root_contents = get_files_info(working_dir)
    #print(root_contents)
    #pkg_contents = get_files_info(working_dir, "pkg")
    #print(pkg_contents)

    #file = get_file_content(working_dir, "lorem.txt")
    #print(file)
    #print(get_file_content(working_dir, "main.py"))
    #print(get_file_content(working_dir, "pkg/calculator.py"))
    #print(get_file_content(working_dir, "/bin/cat"))
    
    #print(write_file(working_dir, "lorem.txt", "Hello, This is the overwritten content"))
    #print(write_file(working_dir, "tmp/text.txt", "Hello, This is allowed"))
    #print(write_file(working_dir, "/tmp/text.txt", "Hello, This is not allowed"))

    #print(run_python_file(working_dir, "main.py"))
    #print(run_python_file(working_dir, "tests.py"))
    print(run_python_file(working_dir, "main.py", ["5 + 2"]))

main()