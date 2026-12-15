import os

def create_file(file_name):
    if os.path.basename(file_name) != file_name or not file_name:
        return "Invalid file name!"

    try:
        with open(file_name, "x") as file:
            file.write("")
        return "File created successfully!"
    except FileExistsError:
        return "File already exists!"


def write_file(file_name, data):
    try:
        with open(file_name, "w") as file:
            file.write(data)
        return "Data written successfully!"
    except OSError as error:
        return str(error)


def read_file(file_name):
    try:
        with open(file_name, "r") as file:
            return file.read()
    except FileNotFoundError:
        return "File not found!"


def append_file(file_name, data):
    try:
        with open(file_name, "a") as file:
            file.write(data + "\n")
        return "Data appended successfully!"
    except OSError as error:
        return str(error)