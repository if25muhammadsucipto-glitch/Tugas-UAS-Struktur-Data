import csv, os

FILE = "data_buku.csv"
HEADER = ["id", "judul", "penulis", "stok"]

# ================= LINKED LIST =================
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def tambah(self, data):
        node = Node(data)
        if not self.head:
            self.head = node
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = node

    def tampil(self):
        data = []
        cur = self.head
        while cur:
            data.append(cur.data)
            cur = cur.next
        return data

    def cari(self, id_buku):
        cur = self.head
        while cur:
            if cur.data["id"] == id_buku:
                return cur.data
            cur = cur.next
        return None

    def hapus(self, id_buku):
        cur = self.head
        prev = None
        while cur:
            if cur.data["id"] == id_buku:
                if prev:
                    prev.next = cur.next
                else:
                    self.head = cur.next
                return True
            prev = cur
            cur = cur.next
        return False


# ================= QUEUE =================
class Queue:
    def __init__(self):
        self.data = []

    def enqueue(self, buku):
        self.data.append(buku)

    def dequeue(self):
        if self.data:
            return self.data.pop(0)
        return None

    def tampil(self):
        return self.data


# ================= CSV =================
def load_csv(ll):
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(HEADER)
        return

    with open(FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            ll.tambah(row)

def save_csv(ll):
    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(ll.tampil())


# ================= FITUR =================
def generate_id(ll):
    return "B" + str(len(ll.tampil()) + 1).zfill(3)

def tambah_buku(ll):
    data = {
        "id": generate_id(ll),
        "judul": input("Judul Buku   : "),
        "penulis": input("Penulis      : "),
        "stok": input("Stok         : ")
    }
    ll.tambah(data)
    save_csv(ll)
    print("Buku berhasil ditambahkan!")

def lihat_buku(ll):
    data = ll.tampil()
    if not data:
        print("Data buku kosong.")
    else:
        for b in data:
            print(b["id"], "-", b["judul"], "-", b["penulis"], "- Stok:", b["stok"])

def cari_buku(ll):
    id_buku = input("Masukkan ID buku: ")
    buku = ll.cari(id_buku)
    if buku:
        print("Ditemukan:", buku)
    else:
        print("Buku tidak ditemukan.")

def update_buku(ll):
    id_buku = input("Masukkan ID buku: ")
    buku = ll.cari(id_buku)

    if buku:
        buku["judul"] = input("Judul baru   : ")
        buku["penulis"] = input("Penulis baru : ")
        buku["stok"] = input("Stok baru    : ")
        save_csv(ll)
        print("Data berhasil diupdate!")
    else:
        print("Buku tidak ditemukan.")

def hapus_buku(ll):
    id_buku = input("Masukkan ID buku: ")
    if ll.hapus(id_buku):
        save_csv(ll)
        print("Data berhasil dihapus!")
    else:
        print("Buku tidak ditemukan.")

def sorting_buku(ll):
    data = ll.tampil()
    data.sort(key=lambda x: x["judul"])
    print("Hasil sorting berdasarkan judul:")
    for b in data:
        print(b["id"], "-", b["judul"])

def antrean_pinjam(ll, q):
    id_buku = input("Masukkan ID buku yang ingin dipinjam: ")
    buku = ll.cari(id_buku)

    if buku:
        q.enqueue(buku)
        print("Buku masuk antrean peminjaman.")
    else:
        print("Buku tidak ditemukan.")

def proses_pinjam(q):
    buku = q.dequeue()
    if buku:
        print("Peminjaman diproses:", buku["judul"])
    else:
        print("Antrean kosong.")


# ================= MAIN PROGRAM =================
def main():
    ll = LinkedList()
    q = Queue()

    load_csv(ll)

    while True:
        print("\n=== SISTEM PERPUSTAKAAN ===")
        print("1. Tambah Buku")
        print("2. Lihat Buku")
        print("3. Cari Buku")
        print("4. Update Buku")
        print("5. Hapus Buku")
        print("6. Sorting Buku")
        print("7. Tambah Antrean Pinjam")
        print("8. Proses Peminjaman")
        print("9. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            tambah_buku(ll)
        elif pilih == "2":
            lihat_buku(ll)
        elif pilih == "3":
            cari_buku(ll)
        elif pilih == "4":
            update_buku(ll)
        elif pilih == "5":
            hapus_buku(ll)
        elif pilih == "6":
            sorting_buku(ll)
        elif pilih == "7":
            antrean_pinjam(ll, q)
        elif pilih == "8":
            proses_pinjam(q)
        elif pilih == "9":
            save_csv(ll)
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid!")


main()