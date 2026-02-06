import time

def follow(thefile):
    """
    Generator function that yields new lines in a file
    
    Args:
        thefile: The file object to follow
    """
    # TODO: Implement the file following logic (tail -f)
    # Hint: seek to the end of the file initially if needed
    thefile.seek(0, 2)
    while True:
        line = thefile.readline()
        if not line:
            time.sleep(0.1)
            continue
        yield line
