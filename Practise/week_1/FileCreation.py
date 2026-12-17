text = """This is a sample text file created using Python.
You can write multiple lines of text to this file."""

with open("sample_text_file.txt", "w") as file:
    file.write(text)