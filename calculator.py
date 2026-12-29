def tambah(a, b):
    """Mengembalikan hasil penjumlahan dua angka."""
    return a + b


def kurang(a, b):
    """Mengembalikan hasil pengurangan dua angka."""
    return a - b


def kali(a, b):
    """Mengembalikan hasil perkalian dua angka."""
    return a * b


def bagi(a, b):
    """Mengembalikan hasil pembagian dua angka."""
    if b == 0:
        raise ValueError("Tidak bisa membagi dengan nol")
    return a / b
