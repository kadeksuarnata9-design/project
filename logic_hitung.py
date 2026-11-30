
"""
logic_hitung.py
Bagian 4 dari aplikasi kalkulator terminal.

Tugas: menerima ekspresi dalam bentuk POSTFIX (hasil dari logic prioritas)
lalu menghitung hasil akhirnya.

Contoh:
    infix   : 3 + 4 * 2
    postfix : ['3', '4', '2', '*', '+']
    hasil   : 11
"""

OPERATOR = ['+', '-', '*', '/', '^', '%']


def hitung_operasi(a, b, op):
    """Menghitung satu operasi: a (op) b"""
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            raise ZeroDivisionError("Tidak bisa membagi dengan nol")
        return a / b
    elif op == '%':
        if b == 0:
            raise ZeroDivisionError("Tidak bisa modulo dengan nol")
        return a % b
    elif op == '^':
        return a ** b
    else:
        raise ValueError(f"Operator tidak dikenal: {op}")


def hitung_postfix(postfix):
    """
    Menghitung ekspresi postfix menggunakan stack.

    Aturan:
    - Jika token adalah angka  -> masukkan (push) ke stack
    - Jika token adalah operator -> ambil 2 angka teratas (pop),
      hitung, lalu masukkan hasilnya kembali ke stack
    - Di akhir, isi stack tinggal 1 angka = hasil akhir
    """
    stack = []

    for token in postfix:
        if token in OPERATOR:
            if len(stack) < 2:
                raise ValueError("Ekspresi tidak valid (operand kurang)")
            b = stack.pop()   # angka kedua (kanan)
            a = stack.pop()   # angka pertama (kiri)
            stack.append(hitung_operasi(a, b, token))
        else:
            try:
                stack.append(float(token))
            except ValueError:
                raise ValueError(f"Token tidak valid: {token}")

    if len(stack) != 1:
        raise ValueError("Ekspresi tidak valid")

    hasil = stack[0]
    # tampilkan sebagai bilangan bulat jika tidak ada desimal (11.0 -> 11)
    if hasil == int(hasil):
        return int(hasil)
    return hasil


# ---- Uji coba (hanya jalan kalau file ini dijalankan langsung) ----
if __name__ == "__main__":
    print(hitung_postfix(['3', '4', '2', '*', '+']))        # 11
    print(hitung_postfix(['10', '2', '/', '3', '-']))       # 2
    print(hitung_postfix(['2', '3', '^']))                  # 8
    print(hitung_postfix(['1.5', '2', '*']))                # 3