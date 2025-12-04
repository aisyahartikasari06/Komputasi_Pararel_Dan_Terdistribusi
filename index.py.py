import tkinter as tk
import re

class Kalkulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Kalkulator Pastel")
        self.root.geometry("400x600")
        self.root.config(bg="#ffe6f2")
        self.root.resizable(True, True)

        self.history = []  # Menyimpan riwayat 5 perhitungan terakhir

        self.setup_ui()  # Membuat UI

        # ======================
        # Koneksi ke Keyboard
        # ======================
        self.root.bind('<Key>', self.keyboard_input)  # Semua tombol keyboard
        self.root.bind('<Return>', lambda e: self.tombol_sama_dengan())  # Enter = hasil
        self.root.bind('<BackSpace>', lambda e: self.tombol_backspace())  # Backspace
        self.root.bind('<Escape>', lambda e: self.tombol_clear())  # ESC = clear

    # ==========================================
    #  FUNGSI MEMBUAT TAMPILAN KALKULATOR
    # ==========================================
    def setup_ui(self):

        # Warna pastel
        pastel_pink = "#ffd6e7"
        pastel_purple = "#e8d7ff"
        pastel_blue = "#d8ecff"
        pastel_grey = "#f6f6f6"

        # ----------------------------- #
        # Label history di atas layar   #
        # ----------------------------- #
        history_frame = tk.Frame(self.root, bg="#ffe6f2")
        history_frame.grid(row=0, column=0, columnspan=4, sticky="ew", padx=10, pady=(10, 5))

        self.history_label = tk.Label(
            history_frame, text="", font=('Arial', 10),
            bg="#ffe6f2", fg="#777", anchor="e"
        )
        self.history_label.pack(fill="x")

        # ----------------------------- #
        # Layar kalkulator (Entry)      #
        # ----------------------------- #
        self.layar = tk.Entry(
            self.root, font=('Arial', 28, 'bold'),
            borderwidth=0, relief="flat", justify="right",
            bg="white", fg="#333"
        )
        self.layar.grid(row=1, column=0, columnspan=4, padx=10, pady=(5, 20), ipady=15)
        self.layar.insert(0, "0")

        # ----------------------------- #
        # Daftar tombol                 #
        # ----------------------------- #
        buttons = [
            ('C', 2, 0, "#ff8faf", "white"), ('AC', 2, 1, "#ffb3d9", "white"),
            ('(', 2, 2, pastel_blue, "black"), (')', 2, 3, pastel_blue, "black"),

            ('7', 3, 0, pastel_grey, "black"), ('8', 3, 1, pastel_grey, "black"),
            ('9', 3, 2, pastel_grey, "black"), ('÷', 3, 3, pastel_purple, "black"),

            ('4', 4, 0, pastel_grey, "black"), ('5', 4, 1, pastel_grey, "black"),
            ('6', 4, 2, pastel_grey, "black"), ('×', 4, 3, pastel_purple, "black"),

            ('1', 5, 0, pastel_grey, "black"), ('2', 5, 1, pastel_grey, "black"),
            ('3', 5, 2, pastel_grey, "black"), ('-', 5, 3, pastel_purple, "black"),

            ('0', 6, 0, pastel_grey, "black"), ('%', 6, 1, pastel_blue, "black"),     # TOMBOL PERSEN
            ('.', 6, 2, pastel_grey, "black"),('+', 6, 3, pastel_purple, "black"),

            ('=', 7, 0, "#8fd6bd", "white"),       # TOMBOL HASIL
        ]

        # ----------------------------- #
        # Membuat tombol-tombol         #
        # ----------------------------- #
        for text, row, col, bg, fg in buttons:
            btn = tk.Button(
                self.root, text=text, font=('Arial', 16, 'bold'),
                bg=bg, fg=fg, borderwidth=0, relief="flat",
                activebackground="#ffffff", cursor="hand2"
            )

            # Menentukan fungsi tiap tombol
            if text == '=':
                btn.config(command=self.tombol_sama_dengan)
            elif text == 'C':
                btn.config(command=self.tombol_clear)
            elif text == 'AC':
                btn.config(command=self.tombol_backspace)
            elif text == '%':
                btn.config(command=self.tombol_persen)
            else:
                btn.config(command=lambda t=text: self.tombol_tekan(t))

            btn.grid(row=row, column=col, sticky="nsew", padx=4, pady=4, ipadx=8, ipady=8)

        # Membuat baris & kolom responsif
        for i in range(2, 8):
            self.root.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.root.grid_columnconfigure(i, weight=1)

    # ==========================================
    #  Menangani tombol angka/operator umum
    # ==========================================
    def tombol_tekan(self, karakter):
        current = self.layar.get()

        # Jika layar masih "0", ganti dengan angka baru
        if current == "0" or current == "Error":
            self.layar.delete(0, tk.END)
            if karakter in "×÷+-":
                self.layar.insert(0, "0" + karakter)
            else:
                self.layar.insert(0, karakter)
            return

        # Cegah operator ganda (contoh: ++ atau ××)
        if karakter in "×÷+-" and current[-1] in "×÷+-":
            self.layar.delete(len(current)-1, tk.END)
            self.layar.insert(tk.END, karakter)
            return

        # Cegah titik dua kali pada satu angka
        if karakter == ".":
            last_num = re.split(r'[×÷+\-()]', current)[-1]
            if "." in last_num:
                return

        # Cegah kurung tutup berlebih
        if karakter == ")" and current.count(")") >= current.count("("):
            return

        self.layar.insert(tk.END, karakter)

    # ==========================================
    #  FUNGSI TOMBOL PERSEN
    # ==========================================
    def tombol_persen(self):
        current = self.layar.get()

        try:
            last_num = re.split(r'[×÷+\-()]', current)[-1]  # Ambil angka terakhir

            if last_num == "":
                return

            nilai = float(last_num) / 100  # Hitung persen

            teks_baru = current[:-len(last_num)] + str(nilai)

            self.layar.delete(0, tk.END)
            self.layar.insert(0, teks_baru)

        except:
            pass

    # ==========================================
    #  Clear layar seluruhnya
    # ==========================================
    def tombol_clear(self):
        self.layar.delete(0, tk.END)
        self.layar.insert(0, "0")
        self.history_label.config(text="")

    # ==========================================
    #  Hapus 1 karakter terakhir
    # ==========================================
    def tombol_backspace(self):
        current = self.layar.get()
        if current and current != "0":
            self.layar.delete(len(current)-1, tk.END)
            if not self.layar.get():
                self.layar.insert(0, "0")

    # ==========================================
    #  Tombol sama dengan (=)
    # ==========================================
    def tombol_sama_dengan(self):
        try:
            ekspresi = self.layar.get()
            ekspresi_asli = ekspresi  # Untuk history

            # Ubah simbol ke operator Python
            ekspresi = ekspresi.replace("×", "*").replace("÷", "/")

            # Validasi karakter aman
            if not re.match(r'^[\d\+\-\*\/\.\(\)\s]+$', ekspresi):
                raise ValueError

            # Cek kurung seimbang
            if ekspresi.count("(") != ekspresi.count(")"):
                raise ValueError

            hasil = self.hitung_aman(ekspresi)

            # Ubah float 12.0 → 12
            if isinstance(hasil, float) and hasil.is_integer():
                hasil = int(hasil)

            # Simpan history
            self.history.append(f"{ekspresi_asli} = {hasil}")
            if len(self.history) > 5:
                self.history.pop(0)

            self.history_label.config(text=f"{ekspresi_asli} =")

            self.layar.delete(0, tk.END)
            self.layar.insert(0, str(hasil))

        except:
            self.layar.delete(0, tk.END)
            self.layar.insert(0, "Error")

    # ==========================================
    #  Fungsi hitung aman menggunakan eval
    # ==========================================
    def hitung_aman(self, ekspresi):
        allowed = set('0123456789+-*/.() ')
        if not all(c in allowed for c in ekspresi):
            raise ValueError
        return eval(ekspresi, {"__builtins__": {}}, {})

    # ==========================================
    #  Input dari keyboard
    # ==========================================
    def keyboard_input(self, event):
        key = event.char

        if key.isdigit() or key == '.':
            self.tombol_tekan(key)
        elif key in "+-()":
            self.tombol_tekan(key)
        elif key == '*':
            self.tombol_tekan('×')
        elif key == '/':
            self.tombol_tekan('÷')
        elif key == '%':
            self.tombol_persen()


# ====================================================
#  MENJALANKAN PROGRAM UTAMA
# ====================================================
if __name__ == "__main__":
    root = tk.Tk()
    app = Kalkulator(root)
    root.mainloop()
