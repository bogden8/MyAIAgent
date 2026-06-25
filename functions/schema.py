from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the complete text content of the specified file inside the permitted working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
             "file_path": types.Schema(
                 type=types.Type.STRING,
                 description="The path of the file to read, relative to the working directory",
             ),
        },
        required=["file_path"],
    ),
)


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python script file within the working directory and returns its outputs errorrs",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
              "file_path": types.Schema(
                  type=types.Type.STRING,
                  description="The relative path to the Python file to run",

              ),

              "args": types.Schema(
                  type=types.Type.ARRAY,
                  items=types.Schema(type=types.Type.STRING),
                  description="Optional list of string arguments to pass to the script execution",
              ),
        },
        required=["file_path"],
    ),
)



schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Creates a new file or overwrites an existing file with the specified text content inside the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
             "file_path":types.Schema(
                 type=types.Type.STRING,
                 description="The relative destination path where the file will be written",

             ),
             "content": types.Schema(
                 type=types.Type.STRING,
                 description="The text content to save into the file",
             ),
        },
        required=["file_path", "content"],
    ),
)
