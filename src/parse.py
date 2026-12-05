def parsing(filename: str | None) -> dict | None:
    if filename is None:
        return None
    parsing = {}
    file = open(filename, "r")
    content = file.read().split('\n')
    for eachline in content:
        if not eachline.strip():
            continue
        line = eachline.split(';')
        parsing[int(line[0])] = {
            "name": line[1],
            "age": int(line[2]),
            "city": line[3],
            "score": int(line[4])
        }
    print(parsing)
    return parsing
