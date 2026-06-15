from tkinter import *
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import os

from algorithms import rle, huffman, lzw, jpeg

root = Tk()
root.title("Studi Komparasi 4 Algoritma Kompresi")
root.geometry("1100x800")

# Keterangan: Setup area galeri gambar dengan horizontal scrollbar
gallery_frame = Frame(root)
gallery_frame.pack(pady=10, fill=X, padx=20)

canvas = Canvas(gallery_frame, height=160)
scrollbar_x = Scrollbar(gallery_frame, orient=HORIZONTAL, command=canvas.xview)
canvas.configure(xscrollcommand=scrollbar_x.set)

scrollbar_x.pack(side=BOTTOM, fill=X)
canvas.pack(side=TOP, fill=BOTH, expand=True)

inner_frame = Frame(canvas)
canvas.create_window((0, 0), window=inner_frame, anchor="nw")

def configure_scroll(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

inner_frame.bind("<Configure>", configure_scroll)

img_refs = []

# Keterangan: Setup tabel komparasi ukuran dan persentase
tree_frame = Frame(root)
tree_frame.pack(pady=10, fill=BOTH, expand=True, padx=20)

scrollbar_y = Scrollbar(tree_frame)
scrollbar_y.pack(side=RIGHT, fill=Y)

columns = ("Nama File", "Algoritma", "Sebelum (KB)", "Sesudah (KB)", "Perubahan (%)")
tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15, yscrollcommand=scrollbar_y.set)

for c in columns:
    tree.heading(c, text=c)
    if c == "Nama File":
        tree.column(c, width=200, anchor=W)
    else:
        tree.column(c, width=150, anchor=CENTER)

tree.pack(side=LEFT, fill=BOTH, expand=True)
scrollbar_y.config(command=tree.yview)


def tampil(nama_file, algoritma, before, after):
    if before == 0:
        persen_str = "0.00"
    else:
    
        persen = ((after - before) / before) * 100
        
        if persen > 0:
            persen_str = f"+{persen:.2f}"
        else:
        
            persen_str = f"{persen:.2f}"
            
    tree.insert('', END, values=(nama_file, algoritma, f"{before:.2f}", f"{after:.2f}", persen_str))

def process_files():
    paths = filedialog.askopenfilenames(
        title="Pilih Minimal 10 File BMP",
        filetypes=[("BMP Files", " *.bmp")]
    )
    
    if not paths:
        return
        
    if len(paths) < 10:
        messagebox.showwarning("Peringatan", f"Baru memilih {len(paths)} file. Studi ini membutuhkan minimal 10 file.")

    tree.delete(*tree.get_children())
    for widget in inner_frame.winfo_children():
        widget.destroy()
    img_refs.clear()
    
    os.makedirs('output', exist_ok=True)

    # Menampilkan semua gambar ke galeri
    for i, path in enumerate(paths):
        try:
            img = Image.open(path)
            img.thumbnail((150, 150))
            photo = ImageTk.PhotoImage(img)
            img_refs.append(photo) 
            
            lbl = Label(inner_frame, image=photo)
            lbl.grid(row=0, column=i, padx=5, pady=5)
        except Exception:
            pass

    # Iterasi kompresi dengan urutan abjad: Huffman -> JPEG -> LZW -> RLE
    for path in paths:
        filename = os.path.basename(path)
        safe_name = filename.replace(" ", "_")
        before = os.path.getsize(path) / 1024

        # 1. Huffman
        out_huff = f'output/{safe_name}.huff'
        size_huff = huffman.compress(path, out_huff) / 1024
        tampil(filename, "Huffman", before, size_huff)

        # 2. JPEG
        out_jpg = f'output/compressed_{safe_name}'
        size_jpg = jpeg.compress(path, out_jpg, quality=40) / 1024
        tampil(filename, "JPEG", before, size_jpg)

        # 3. LZW
        out_lzw = f'output/{safe_name}.lzw'
        size_lzw = lzw.compress(path, out_lzw) / 1024
        tampil(filename, "LZW", before, size_lzw)
        
        # 4. RLE
        out_rle = f'output/{safe_name}.rle'
        size_rle = rle.compress(path, out_rle) / 1024
        tampil(filename, "RLE", before, size_rle)
btn = Button(root, text="Pilih Gambar BMP", font=('Arial', 12, 'bold'), command=process_files, bg="#0078D7", fg="white", padx=20, pady=5)
btn.pack(pady=20)

root.mainloop()