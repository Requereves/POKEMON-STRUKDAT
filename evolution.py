
import json


class NodeEvolution:
    def __init__(self, nama):
        self.nama = nama
        self.children = []


class EvolutionTree:
    def __init__(self):
        self.root = None
        self.nodes = {}

    def loadEvolution(self):
        with open("data/evolution.json", "r") as file:
            data = json.load(file)

        # Membuat seluruh node
        for item in data:
            self.nodes[item["nama"]] = NodeEvolution(item["nama"])

        childNames = []

        # Menghubungkan parent dan child
        for item in data:
            parent = self.nodes[item["nama"]]

            for namaChild in item["evolusi"]:
                if namaChild in self.nodes:
                    parent.children.append(self.nodes[namaChild])
                    childNames.append(namaChild)

        # Menentukan root
        for nama in self.nodes:
            if nama not in childNames:
                self.root = self.nodes[nama]
                break

    def tampilkanEvolution(self, node=None, level=0):
        if node is None:
            node = self.root

        if node is None:
            return

        print("  " * level + "|-- " + node.nama)

        for child in node.children:
            self.tampilkanEvolution(child, level + 1)

    def cariEvolution(self, node, nama):
        if node is None:
            return None

        if node.nama.lower() == nama.lower():
            return node

        for child in node.children:
            hasil = self.cariEvolution(child, nama)

            if hasil is not None:
                return hasil

        return None

    def cariNode(self, nama):
        return self.nodes.get(nama)

    def tampilkanJalur(self, nama):
        node = self.cariNode(nama)

        if node is None:
            print("Pokemon tidak ditemukan!")
            return

        print("\nJalur evolusi", nama, ":")

        if len(node.children) == 0:
            print(nama, "tidak memiliki evolusi lanjutan.")
        else:
            for child in node.children:
                print(nama, "->", child.nama)
