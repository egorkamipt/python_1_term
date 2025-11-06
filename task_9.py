from sys import exc_info
from traceback import extract_tb
def force_load(title):
    file_title = title + ".py"
    with open(file_title, "r") as file:
        size = len(file_line)
        file_line = file.readlines()
        for i in range(size):
            try:
                exec(''.join(file_line), globals())
            except Exception as e:
                traceback = exc_info()[2:]
                file_line.pop(extract_tb(*traceback)[-1][1] - 1)
            except SyntaxError as e:
                file_line.pop(e.lineno - 1)
    ldict = {}
    exec(''.join(file_line), globals(), ldict)
    return ldict