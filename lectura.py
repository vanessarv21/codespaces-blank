class F:
    def read (self, filename):
        with open(filename, mode="r", encoding="utf-8") as f:
            for linea in f:
                print(linea.strip())
    def write(self, filanme):
        with open(filanme, "r", encoding="utf-8") as f:
            f.write("ENCABEZADO\n")
            f.writelines (["linea 1\n", "linea 2\n", "linea 3\n", ])
f = F()
f.read("notes.txt")
f.write("notes.txt")
