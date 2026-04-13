def save_to_file(filename, cipher, public_key):
    with open(filename, "w") as f:
        f.write(str(public_key) + "\n")
        f.write(" ".join(map(str, cipher)))

def read_from_file(filename):
    with open(filename, "r") as f:
        public_key = eval(f.readline())
        cipher = list(map(int, f.readline().split()))
    return public_key, cipher
