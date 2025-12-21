import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pygame
import random 
import os 

pygame.mixer.init()

# =========================================================================
# BAGIAN 1: DEFINISI CLASS DAN DATA INTERNAL
# =========================================================================

class Makanan:
    """Class untuk mendefinisikan properti setiap makanan."""
    def __init__(self, nama, waktu, mood, tekstur, rasa, gambar, deskripsi):
        self.Nama = nama
        # Kriteria disimpan sebagai list of string
        self.Waktu = [w.strip() for w in waktu.split(',')]
        self.Mood = [m.strip() for m in mood.split(',')]
        self.Tekstur = [t.strip() for t in tekstur.split(',')]
        self.Rasa = [r.strip() for r in rasa.split(',')]
        self.Gambar = gambar
        self.Deskripsi = deskripsi

# DATABASE MAKANAN INTERNAL
DATA_MAKANAN = [
    Makanan("Tomyum", "Malam", "Sedih", "Kuah", "Asam", "food pict/tomyum.jpg", "Sup pedas asam khas Thailand dengan aroma serai dan perasan jeruk nipis."),
    Makanan("Koloke", "Malam", "Senang", "Kuah", "Asam", "food pict/koloke.jpg", "Ayam goreng tepung dengan saus asam manis ala Chinese food."),
    Makanan("Nasi Goreng", "Malam", "Sedih", "Kering", "Gurih", "food pict/nasi goreng.jpg", "Nasi yang digoreng dengan bumbu kecap dan rempah, disajikan dengan telur atau lauk lain."),
    Makanan("Sushi", "Malam", "Senang", "Kering", "Asam", "food pict/sushi.jpg", "Makanan Jepang berbahan nasi cuka yang digulung dengan ikan, sayuran, atau seafood."),
    Makanan("Sayur Asem", "Pagi", "Senang", "Kuah", "Asam", "food pict/sayur asem.jpg", "Sup sayuran segar bercita rasa asam dari asam jawa, khas Indonesia."),
    Makanan("Soto", "Pagi", "Sedih", "Kuah", "Gurih", "food pict/soto.jpg", "Sup berkuah kuning atau bening berisi daging/ayam dengan rempah khas Nusantara."),
    Makanan("Asam Pindang", "Pagi", "Senang", "Kuah", "Asam", "food pict/asam pindang.jpg", "Ikan berkuah pedas asam segar, populer di Sumatera."),
    Makanan("Fish n Chips", "Pagi", "Sedih", "Kering", "Gurih", "food pict/fish n chips.jpg", "Ikan fillet goreng tepung yang renyah dengan kentang goreng."),
    Makanan("Nasi Uduk", "Pagi", "Senang", "Kering", "Gurih", "food pict/nasi uduk.jpg", "Nasi yang dimasak dengan santan dan rempah, disajikan dengan lauk pauk."),
    Makanan("Bubur Ayam", "Pagi", "Sedih", "Kuah", "Gurih", "food pict/bubur ayam.jpg", "Bubur nasi dengan kuah kaldu dan aneka topping, cocok untuk sarapan."),
    Makanan("Nasi Kuning", "Pagi", "Senang", "Kering", "Gurih", "food pict/nasi kuning.jpg", "Nasi yang dimasak dengan kunyit dan santan, disajikan dengan lauk pauk."),
    Makanan("Rendang", "Siang", "Sedih", "Kering", "Pedas", "food pict/rendang.jpg", "Masakan daging sapi khas Minang dengan bumbu kaya rempah yang dimasak lama."),
    Makanan("Gudeg", "Siang", "Senang", "Kuah", "Manis", "food pict/gudeg.jpg", "Nangka muda yang dimasak dengan santan dan gula merah, khas Yogyakarta."),
    Makanan("Ayam Betutu", "Siang", "Sedih", "Kering", "Pedas", "food pict/ayam betutu.jpg", "Ayam yang dimasak dengan bumbu pedas khas Bali, dimasak dalam daun pisang."),
    Makanan("Mie Kuah", "Malam", "Sedih", "Kuah", "Gurih", "food pict/mie kuah.jpg", "Mie berkuah gurih dengan tambahan sayuran dan protein seperti telur/ayam."),
    Makanan("Cilok", "Malam", "Senang", "Kuah", "Pedas", "food pict/cilok.jpg", "Aci dicolok dengan saus kacang pedas yang kental."),
    Makanan("Kebab", "Siang", "Sedih", "Kering", "Gurih", "food pict/kebab.jpg", "Daging panggang yang dibungkus tortilla dengan sayuran dan saus."),
    Makanan("Burger", "Siang", "Senang", "Kering", "Gurih", "food pict/burger.jpg", "Roti berisi daging dan sayuran segar, dilengkapi keju dan saus."),
    Makanan("Sayur Lodeh", "Siang", "Sedih", "Kuah", "Gurih", "food pict/sayur lodeh.jpg", "Sayuran dengan kuah santan gurih, khas Indonesia."),
    Makanan("Seblak", "Malam", "Sedih", "Kuah", "Pedas", "food pict/seblak.jpg", "Kerupuk basah dengan kuah pedas kencur dan aneka topping."),
    Makanan("Pizza", "Malam", "Senang", "Kering", "Gurih", "food pict/pizza.jpg", "Roti bundar dengan topping saus tomat, keju, dan daging/sayuran."),
    Makanan("Capcay", "Siang", "Senang", "Kuah", "Gurih", "food pict/capcay.jpg", "Tumis sayuran dengan kuah kental ala Chinese food."),
    Makanan("Lumpia", "Siang", "Sedih", "Kering", "Gurih", "food pict/lumpia.jpg", "Dadar tipis berisi rebung dan sayuran, digoreng atau basah."),
    Makanan("Ronde", "Malam", "Sedih", "Kuah", "Manis", "food pict/ronde.jpg", "Minuman hangat berisi bola-bola tepung berisi kacang dan kuah jahe."), 
    Makanan("Kolak", "Siang", "Senang", "Kuah", "Manis", "food pict/kolak.jpg", "Kuah santan dengan pisang/ubi/labu yang manis."),
    Makanan("Klepon", "Siang", "Sedih", "Kering", "Manis", "food pict/klepon.jpg", "Bola-bola ketan berisi gula merah yang meledak di mulut."),
    Makanan("Surabi", "Siang", "Senang", "Kering", "Manis", "food pict/surabi.jpg", "Pancake tradisional dari tepung beras, dimasak dengan arang."),
    Makanan("Puding", "Malam", "Senang", "Kering", "Manis", "food pict/puding.jpg", "Dessert lembut dan manis dengan berbagai rasa buah."),
    Makanan("Es Campur", "Malam", "Sedih", "Kuah", "Manis", "food pict/es campur.jpg", "Es serut dengan aneka buah, agar-agar, dan sirup."),
    Makanan("Es Buah", "Pagi", "Senang", "Kuah", "Manis", "food pict/es buah.jpg", "Potongan buah dengan sirup dan es, segar untuk pagi hari."),
    Makanan("Cendol", "Pagi", "Sedih", "Kuah", "Manis", "food pict/cendol.jpg", "Es santan dengan tepung beras hijau dan gula merah cair."),
    Makanan("Es Krim", "Siang", "Sedih", "Kering", "Manis", "food pict/es krim.jpg", "Dessert dingin dan lembut, cocok untuk cuaca panas."),
    Makanan("Donat", "Siang", "Senang", "Kering", "Manis", "food pict/donat.jpg.jpeg", "Roti goreng manis dengan topping cokelat atau gula."),
    Makanan("Ayam Bakar", "Malam", "Senang", "Kering", "Gurih", "food pict/ayam bakar.jpg", "Ayam yang dibakar dengan bumbu manis gurih."),
    Makanan("Nasi Bakar", "Malam", "Sedih", "Kering", "Gurih", "food pict/nasi bakar.jpeg", "Nasi dengan lauk dibungkus daun pisang lalu dibakar, aromanya khas."),
    Makanan("Nasi Pecel", "Pagi", "Senang", "Kering", "Pedas", "food pict/nasi pecel.jpg", "Nasi dengan sayuran rebus dan sambal kacang pedas."),
    Makanan("Telur Balado", "Pagi", "Sedih", "Kering", "Pedas", "food pict/telur balado.jpg", "Telur rebus dengan bumbu cabai merah pedas khas Minang."),
    Makanan("Lontong Sayur", "Pagi", "Senang", "Kuah", "Pedas", "food pict/lontong sayur.jpg", "Lontong dengan kuah santan sayur labu atau pepaya muda."),
    Makanan("Ayam Gongso", "Pagi", "Sedih", "Kuah", "Pedas", "food pict/ayam gongso.jpg", "Ayam tumis bumbu manis pedas khas Semarang."),
    Makanan("Ayam Geprek", "Siang", "Senang", "Kering", "Pedas", "food pict/ayam geprek.jpg", "Ayam goreng tepung yang digeprek dengan sambal pedas."),
    Makanan("Tempe Orek", "Siang", "Sedih", "Kering", "Pedas", "food pict/tempe orek.jpg", "Tempe yang dimasak manis pedas bertekstur kering atau basah."),
    Makanan("Pukis", "Siang", "Senang", "Kering", "Manis", "food pict/pukis.jpg", "Kue setengah lingkaran dari adonan telur, santan, dan tepung terigu, dengan rasa manis."),
    Makanan("Bika Ambon", "Siang", "Sedih", "Kering", "Manis", "food pict/bika ambon.jpg", "Kue khas Medan dengan tekstur berserat dan rasa manis legit dari santan dan kuning telur."),
    Makanan("Pisang Cokelat", "Malam, Siang", "Senang", "Kering", "Manis", "food pict/pisang cokelat.jpg", "Irisan pisang dan cokelat yang dibungkus kulit lumpia lalu digoreng hingga renyah."),
    Makanan("Cookies", "Siang, Malam", "Senang, Sedih", "Kering", "Manis", "food pict/cookies.jpg", "Kue kering renyah dengan rasa manis, sering disajikan dengan butiran cokelat (choco chips) atau kacang."),
    Makanan("Pancake", "Pagi, Siang", "Senang", "Kering", "Manis", "food pict/pancake.jpg", "Kue dadar tebal khas Western, disajikan dengan sirup mapel atau madu dan buah-buahan."),
    Makanan("Martabak Manis", "Malam", "Senang", "Kering", "Manis", "food pict/martabak manis.jpg", "Kue tebal berbentuk bundar, dimasak di wajan, dengan aneka topping seperti cokelat, keju, atau kacang."),
    Makanan("Roti Bakar", "Malam", "Senang, Sedih", "Kering", "Manis", "food pict/roti bakar.jpg", "Roti tawar yang dipanggang dengan mentega, disajikan dengan topping manis seperti cokelat atau keju."),
    Makanan("Salad Buah", "Pagi, Siang", "Senang", "Kering", "Manis", "food pict/salad buah.jpg", "Campuran aneka buah segar dengan saus mayonnaise manis dan keju parut, sangat menyegarkan."),
    Makanan("Pempek", "Siang", "Senang", "Kering", "Asam", "food pict/pempek.jpg", "Adonan ikan dan sagu yang digoreng, disajikan dengan kuah cuka (asam, manis, pedas) khas Palembang."),
    Makanan("Sate Taichan", "Malam", "Senang", "Kering", "Pedas", "food pict/sate taichan.jpg", "Sate ayam tanpa bumbu kacang, disajikan dengan sambal pedas, jeruk nipis, dan garam."),
    Makanan("Ayam Sambal Matah", "Siang, Malam", "Senang", "Kering", "Pedas", "food pict/ayam sambal matah.jpg", "Ayam goreng disajikan dengan sambal matah mentah khas Bali, segar dan pedas."),
    Makanan("Gado-Gado", "Siang", "Senang", "Kering", "Gurih", "food pict/gado gado.jpg", "Salad Indonesia berisi sayuran rebus, lontong, dan siraman bumbu kacang gurih."),
    Makanan("Ayam Goreng", "Siang, Malam", "Senang, Sedih", "Kering", "Gurih", "food pict/ayam goreng.jpg", "Ayam yang digoreng hingga renyah dengan bumbu kuning, disajikan dengan sambal dan lalapan."),
    Makanan("Rawon", "Siang, Malam", "Sedih", "Kuah", "Gurih", "food pict/rawon.jpg", "Sup daging sapi berkuah hitam khas Jawa Timur dengan bumbu kluwek yang gurih dan kaya rempah."),
    Makanan("Mie Goreng", "Siang, Malam", "Senang, Sedih", "Kering", "Gurih", "food pict/mie goreng.jpg", "Mie kuning yang digoreng dengan bumbu kecap manis, sayuran, dan protein."),
    Makanan("Roti Goreng", "Pagi, Siang", "Senang, Sedih", "Kering", "Gurih", "food pict/roti goreng.jpg", "Roti dengan isian manis atau gurih, dilumuri tepung panir lalu digoreng hingga renyah."),
]

# =========================================================================
# FUNGSI BACKEND: LOGIKA FILTERING OBJEK
# =========================================================================

def get_recommendations(waktu, mood, tekstur, rasa):
    waktu = waktu.lower()
    mood = mood.lower()
    tekstur = tekstur.lower()
    rasa = rasa.lower()
    
    filtered_list = []
    
    for item in DATA_MAKANAN:
        is_waktu_match = waktu in [w.lower() for w in item.Waktu]
        is_mood_match = mood in [m.lower() for m in item.Mood]
        is_tekstur_match = tekstur in [t.lower() for t in item.Tekstur]
        is_rasa_match = rasa in [r.lower() for r in item.Rasa]
        
        # HANYA jika 100% cocok, masukkan ke list
        if is_waktu_match and is_mood_match and is_tekstur_match and is_rasa_match:
            filtered_list.append(item)
    
    # Mengambil Output Final (Maksimal 3)
    if filtered_list:
        random.shuffle(filtered_list)
        recommendation_list = []
        
        # Ambil maksimal 3 item
        for item in filtered_list[:3]:
            recommendation_list.append({
                'Nama': item.Nama,
                'Gambar': item.Gambar,
                'Deskripsi': item.Deskripsi
            })
        
        return recommendation_list
    else:
        return []

# =========================================================================
# KELAS TKINTER (FRONTEND)
# =========================================================================

class App:
    def __init__(self, root):
        self.root = root
        root.title("Foody Moody") 
        self.root.attributes("-fullscreen", True)
        
        self.user_choices = {'waktu': '', 'mood': '', 'tekstur': '', 'rasa': ''}
        
        self.recommendation_images = []
        self.page_1()
        self.FM_bgm()
       
    def FM_bgm(self):
        try:
            pygame.mixer.music.load("sound/backsound.mp3")
            pygame.mixer.music.set_volume(0.2)
            pygame.mixer.music.play(-1)
        except Exception as e:
            print("Musik gagal diputar:", e)
    
    def klik_sd(self, event=None):
        try:
            self.click_sound = pygame.mixer.Sound("sound/klik.wav")
            self.click_sound.play()
        except Exception as e:
            print("Gagal memuat sound klik:", e)
            self.click_sound = None


    def load_font(self, font_name="More Sugar", size=20, weight="normal"):
        import tkinter.font as tkFont
        return tkFont.Font(
            family=font_name,
            size=size,
            weight=weight)
 
    def create_outlined_text(self, canvas, x, y, text, font, fill, outline, outline_width=2):
        offsets = [
            (-outline_width, 0),
            (outline_width, 0),
            (0, -outline_width),
            (0, outline_width),
            (-outline_width, -outline_width),
            (outline_width, -outline_width),
            (-outline_width, outline_width),
            (outline_width, outline_width),]

        for ox, oy in offsets:
            canvas.create_text(x + ox, y + oy, text=text, font=font, fill=outline, anchor="center")

        return canvas.create_text(x, y, text=text, font=font, fill=fill, anchor="center")
    
    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def make_canvas(self):
        self.clear_screen()
        self.canvas = tk.Canvas(root, highlightthickness=0, bd=0)
        self.canvas.pack(fill="both", expand=True)

        self.w = self.root.winfo_screenwidth()
        self.h = self.root.winfo_screenheight()

    def exit_button(self):
        try:
            btn_exit = Image.open("bt/bt_exit.png").resize((120, 120))
            self.btn_exit_img = ImageTk.PhotoImage(btn_exit)

            exit_btn = self.canvas.create_image(
                self.w * 0.95,
                self.h * 0.08,
                image=self.btn_exit_img,
                anchor="center")

            self.canvas.tag_bind(exit_btn, "<Button-1>", lambda e: (self.klik_sd(),self.exit_confirm()))
        except FileNotFoundError:
            messagebox.showerror("Error File", "File'bt/bt_exit.png' tidak ditemukan. Pastikan semua file gambar UI ada di folder proyek.")
    
    def close_sound_bt(self):
        pygame.mixer.music.stop()
        self.root.after(200, self.root.destroy)

    def exit_confirm(self, event=None):
        box = tk.Toplevel(root)
        box.title("")
        box.configure(bg="#faedbe")
        box.geometry("500x400")
        box.resizable(False, False)
        box.grab_set()

        label_font = self.load_font("More Sugar", 30, weight="bold")
        bt_font = self.load_font("More Sugar", 20, weight="normal")
        label = tk.Label(box, text="Apakah Moody`s\nyakin ingin keluar?", font=label_font, bg="#faedbe", fg="#be4e1b")
        label.pack(pady=30)
        ya_btn = tk.Button(box, text="Ya", font=bt_font, bg="#be4e1b", fg="#faedbe", width=10, command= lambda:(self.klik_sd(), self.close_sound_bt()))
        ya_btn.pack(side="left", padx=40, pady=0)
        tdk_btn= tk.Button(box, text="Tidak", font=bt_font, bg="#be4e1b", fg="#faedbe", width=10, command= lambda:(self.klik_sd(),box.destroy()))
        tdk_btn.pack(side="right", padx=40, pady=0)

    def page_1(self, event=None):
        self.make_canvas()
                
        try:
            bg1 = Image.open("bg/bg hal 1.png").resize((self.w, self.h))
            self.bg_img1 = ImageTk.PhotoImage(bg1)
            self.canvas.create_image(0, 0, image=self.bg_img1, anchor="nw")
        except FileNotFoundError:
            self.canvas.create_text(self.w*0.5, self.h*0.5, text="Background 1 Gagal Dimuat", fill="red")

        self.exit_button()

        try:
            btn_img = Image.open("bt/button play.png").resize((500, 500))
            self.btn_img = ImageTk.PhotoImage(btn_img)
            self.btn = self.canvas.create_image(self.w * 0.75, self.h * 0.50, image=self.btn_img, anchor="center")
            self.canvas.tag_bind(self.btn, "<Button-1>", lambda e: (self.klik_sd(),self.go_page2()))
        except FileNotFoundError:
            self.canvas.create_text(self.w*0.75, self.h*0.50, text="[PLAY BUTTON HILANG]", fill="red")

        
    def go_page2(self, event=None):
        self.make_canvas()
        
        try:
            bg_2 = Image.open("bg/bg_2.png").resize((self.w, self.h))
            self.bg_img2 = ImageTk.PhotoImage(bg_2)
            self.canvas.bg_2 = self.bg_img2
            self.canvas.create_image(0, 0, image=self.bg_img2, anchor="nw")
        except FileNotFoundError:
            self.canvas.create_text(self.w*0.5, self.h*0.5, text="Background 2 Gagal Dimuat", fill="red")
        
        title_font = self.load_font("More Sugar", 70, "normal")
        subtitle_font = self.load_font("More Sugar", 30, "normal")

        self.create_outlined_text(
            self.canvas,
            self.w * 0.50,      
            self.h * 0.15,      
            text="MOODY'S",
            font=title_font,
            fill="#B4602F",
            outline="white",
            outline_width=4)

        self.create_outlined_text(
            self.canvas,
            self.w * 0.50,
            self.h * 0.30,
            text="LAGI MAU MAKAN...",
            font=subtitle_font,
            fill="#B4602F",
            outline="white",
            outline_width=3)
        
        self.exit_button()
        
        def save_and_go_page3(choice):
            self.user_choices['waktu'] = choice
            self.go_page3()
        
        # --- BUTTON PAGI ---
        try:
            btn_pagi = Image.open("bt/bt_pagi.png").resize((500,500))
            self.btn_pagi = ImageTk.PhotoImage(btn_pagi)
            self.btn_pg = self.canvas.create_image(self.w * 0.22, self.h * 0.60, image=self.btn_pagi, anchor="center")
            self.canvas.tag_bind(self.btn_pg, "<Button-1>", lambda e: (self.klik_sd(),save_and_go_page3("Pagi")))
        except FileNotFoundError:
            pass 
        
        # --- BUTTON SIANG ---
        try:
            btn_siang = Image.open("bt/bt_siang.png").resize((500, 500))
            self.btn_siang = ImageTk.PhotoImage(btn_siang)
            self.btn_sg = self.canvas.create_image(self.w * 0.50, self.h * 0.60, image=self.btn_siang, anchor="center")
            self.canvas.tag_bind(self.btn_sg, "<Button-1>", lambda e: (self.klik_sd(),save_and_go_page3("Siang")))
        except FileNotFoundError:
            pass 

        # --- BUTTON MALAM ---
        try:
            btn_malam = Image.open("bt/bt_malam.png").resize((500, 500))
            self.btn_malam = ImageTk.PhotoImage(btn_malam)
            self.btn_mlm = self.canvas.create_image(self.w * 0.78, self.h * 0.60, image=self.btn_malam, anchor="center")
            self.canvas.tag_bind(self.btn_mlm,"<Button-1>", lambda e: (self.klik_sd(),save_and_go_page3("Malam")))
        except FileNotFoundError:
            pass

        # --- BUTTON BACK ---
        try:
            btn_back = Image.open("bt/bt_back.png").resize((270, 270))
            self.btn_back = ImageTk.PhotoImage(btn_back)
            self.btn_bc = self.canvas.create_image(self.w * 0.10, self.h * 0.90, image=self.btn_back, anchor="center")
            self.canvas.tag_bind(self.btn_bc, "<Button-1>", lambda e: (self.klik_sd(),self.page_1()))
        except FileNotFoundError:
            pass

    def go_page3(self, event=None):
        self.make_canvas()
        
        try:
            bg_3 = Image.open("bg/bg_3.png").resize((self.w, self.h))
            self.bg_img3 = ImageTk.PhotoImage(bg_3)
            self.canvas.bg_3 = self.bg_img3
            self.canvas.create_image(0, 0, image=self.bg_img3, anchor="nw")
        except FileNotFoundError:
            self.canvas.create_text(self.w*0.5, self.h*0.5, text="Background 3 Gagal Dimuat", fill="red")

        title_font = self.load_font("More Sugar", 54, "normal")
        subtitle_font = self.load_font("More Sugar", 50, "normal")
        subtitle_font = self.load_font("More Sugar", 36, "normal")
        
        self.create_outlined_text(
            self.canvas,
            self.w * 0.50,      
            self.h * 0.20,      
            text="MOODY'S",
            font=title_font,
            fill="#B4602F",
            outline="white",
            outline_width=4)
        
        self.create_outlined_text(
            self.canvas,
            self.w * 0.46,
            self.h * 0.11,
            text="KIRA KIRA MOOD",
            font=subtitle_font,
            fill="#B4602F",
            outline="white",
            outline_width=3)
        
        self.create_outlined_text(
            self.canvas,
            self.w * 0.50,
            self.h * 0.30,
            text="SEKARANG LAGI GIMANA?",
            font=subtitle_font,
            fill="#B4602F",
            outline="white",
            outline_width=3)
        
        self.exit_button()
        
        def save_and_go_page4(choice):
            self.user_choices['mood'] = choice
            self.go_page4()
        
        # --- BUTTON SENANG ---
        try:    
            btn_senang = Image.open("bt/bt_senang.png").resize((500, 500))
            self.btn_senang = ImageTk.PhotoImage(btn_senang)
            self.btn_sng = self.canvas.create_image(self.w * 0.30, self.h * 0.60, image=self.btn_senang, anchor="center")
            self.canvas.tag_bind(self.btn_sng, "<Button-1>", lambda e: (self.klik_sd(),save_and_go_page4("Senang")))
        except FileNotFoundError:
            pass
        
        # --- BUTTON SEDIH ---
        try:
            btn_sedih = Image.open("bt/bt_sedih.png").resize((500, 500))
            self.btn_sedih = ImageTk.PhotoImage(btn_sedih)
            self.btn_sdh = self.canvas.create_image(self.w * 0.66, self.h * 0.60, image=self.btn_sedih, anchor="center")
            self.canvas.tag_bind(self.btn_sdh, "<Button-1>", lambda e: (self.klik_sd(),save_and_go_page4("Sedih")))
        except FileNotFoundError:
            pass

        # --- BUTTON BACK ---
        try:
            btn_back = Image.open("bt/bt_back.png").resize((270, 270))
            self.btn_back = ImageTk.PhotoImage(btn_back)
            self.btn_bc = self.canvas.create_image(self.w * 0.10, self.h * 0.90, image=self.btn_back, anchor="center")
            self.canvas.tag_bind(self.btn_bc, "<Button-1>", lambda e: (self.klik_sd(),self.go_page2()))
        except FileNotFoundError:
            pass
  
    def go_page4(self, event=None):
        self.make_canvas()

        try:
            bg_4 = Image.open("bg/bg_4.png").resize((self.w, self.h))
            self.bg_img4 = ImageTk.PhotoImage(bg_4)
            self.canvas.bg_4 = self.bg_img4
            self.canvas.create_image(0, 0, image=self.bg_img4, anchor="nw")
        except FileNotFoundError:
            self.canvas.create_text(self.w*0.5, self.h*0.5, text="Background 4 Gagal Dimuat", fill="red")
        title_font = self.load_font("More Sugar", 65, "normal")
        subtitle_font = self.load_font("More Sugar", 30, "normal")

        self.create_outlined_text(
            self.canvas,
            self.w * 0.50,      
            self.h * 0.16,      
            text="PILIH YUK!",
            font=title_font,
            fill="#B4602F",
            outline="white",
            outline_width=4)
        
        self.create_outlined_text(
            self.canvas,
            self.w * 0.50,
            self.h * 0.27,
            text="INGIN MAKANAN...",
            font=subtitle_font,
            fill="#B4602F",
            outline="white",
            outline_width=3)
        
        self.exit_button()
        
        def save_and_go_page5(choice):
            self.user_choices['tekstur'] = choice
            self.go_page5()

        # --- BUTTON KERING ---
        try:
            btn_kering = Image.open("bt/bt_kering.png").resize((500, 500))
            self.btn_kering = ImageTk.PhotoImage(btn_kering)
            self.btn_krg = self.canvas.create_image(self.w * 0.30, self.h * 0.60, image=self.btn_kering, anchor="center")
            self.canvas.tag_bind(self.btn_krg, "<Button-1>", lambda e: (self.klik_sd(),save_and_go_page5("Kering")))
        except FileNotFoundError:
            pass

        # --- BUTTON KUAH ---
        try:
            btn_kuah = Image.open("bt/bt_kuah.png").resize((500,500))
            self.btn_kuah= ImageTk.PhotoImage(btn_kuah)
            self.btn_kh = self.canvas.create_image(self.w * 0.66, self.h * 0.60, image=self.btn_kuah, anchor="center")
            self.canvas.tag_bind(self.btn_kh, "<Button-1>", lambda e: (self.klik_sd(),save_and_go_page5("Kuah")))
        except FileNotFoundError:
            pass

        # --- BUTTON BACK ---
        try:
            btn_back = Image.open("bt/bt_back.png").resize((270, 270))
            self.btn_back = ImageTk.PhotoImage(btn_back)
            self.btn_bc = self.canvas.create_image(self.w * 0.10, self.h * 0.90, image=self.btn_back, anchor="center")
            self.canvas.tag_bind(self.btn_bc, "<Button-1>", lambda e: (self.klik_sd(),self.go_page3()))
        except FileNotFoundError:
            pass

    def go_page5(self, event=None):
        self.make_canvas()

        try:
            bg_5 = Image.open("bg/bg_5.png").resize((self.w, self.h))
            self.bg_img5 = ImageTk.PhotoImage(bg_5)
            self.canvas.bg_5 = self.bg_img5
            self.canvas.create_image(0, 0, image=self.bg_img5, anchor="nw")
        except FileNotFoundError:
            self.canvas.create_text(self.w*0.5, self.h*0.5, text="Background 5 Gagal Dimuat", fill="red")

        title_font = self.load_font("More Sugar", 60, "normal")
        subtitle_font = self.load_font("More Sugar", 30, "normal")

        self.create_outlined_text(
            self.canvas,
            self.w * 0.50,      
            self.h * 0.16,      
            text="MOODY'S",
            font=title_font,
            fill="#B4602F",
            outline="white",
            outline_width=4)
        
        self.create_outlined_text(
            self.canvas,
            self.w * 0.50,
            self.h * 0.27,
            text="LEBIH INGIN MAKANAN...",
            font=subtitle_font,
            fill="#B4602F",
            outline="white",
            outline_width=3)
        
        
        self.exit_button()
        
        def save_and_go_page6_result(choice):
            self.user_choices['rasa'] = choice
            self.go_page6_result() 
        
        # --- BUTTON PEDAS ---
        try:
            btn_pedas = Image.open("bt/bt_pedas.png")
            self.btn_pedas = ImageTk.PhotoImage(btn_pedas)
            self.btn_pds = self.canvas.create_image(self.w * 0.34, self.h * 0.65, image=self.btn_pedas, anchor="center")
            self.canvas.tag_bind(self.btn_pds, "<Button-1>", lambda e: (self.klik_sd(),save_and_go_page6_result("Pedas")))
        except FileNotFoundError:
            pass

        # --- BUTTON GURIH ---
        try:
            btn_gurih = Image.open("bt/bt_gurih.png")
            self.btn_gurih = ImageTk.PhotoImage(btn_gurih)
            self.btn_grh = self.canvas.create_image(self.w * 0.66, self.h * 0.65, image=self.btn_gurih, anchor="center")
            self.canvas.tag_bind(self.btn_grh, "<Button-1>", lambda e: (self.klik_sd(),save_and_go_page6_result("Gurih")))
        except FileNotFoundError:
            pass

        # --- BUTTON MANIS ---
        try:
            btn_manis = Image.open("bt/bt_manis.png")
            self.btn_manis = ImageTk.PhotoImage(btn_manis)
            self.btn_mns = self.canvas.create_image(self.w * 0.66, self.h * 0.45, image=self.btn_manis, anchor="center")
            self.canvas.tag_bind(self.btn_mns, "<Button-1>", lambda e: (self.klik_sd(),save_and_go_page6_result("Manis")))
        except FileNotFoundError:
            pass

        # --- BUTTON ASAM ---
        try:
            btn_asam = Image.open("bt/bt_asam.png")
            self.btn_asam = ImageTk.PhotoImage(btn_asam)
            self.btn_asm = self.canvas.create_image(self.w * 0.34, self.h * 0.45, image=self.btn_asam, anchor="center")
            self.canvas.tag_bind(self.btn_asm, "<Button-1>", lambda e: (self.klik_sd(),save_and_go_page6_result("Asam")))
        except FileNotFoundError:
            pass

        # --- BUTTON BACK ---
        try:
            btn_back = Image.open("bt/bt_back.png").resize((270, 270))
            self.btn_back = ImageTk.PhotoImage(btn_back)
            self.btn_bc = self.canvas.create_image(self.w * 0.10, self.h * 0.90, image=self.btn_back, anchor="center")
            self.canvas.tag_bind(self.btn_bc, "<Button-1>", lambda e: (self.klik_sd(),self.go_page4()))
        except FileNotFoundError:
            pass


    def go_page6_result(self):
        self.make_canvas()
        self.recommendation_images = []
        
        waktu = self.user_choices['waktu']
        mood = self.user_choices['mood']
        tekstur = self.user_choices['tekstur']
        rasa = self.user_choices['rasa']
        
        recommendations = get_recommendations(waktu, mood, tekstur, rasa)
        count = len(recommendations) # Hitung jumlah rekomendasi

        # Set Background
        try:
            bg_6 = Image.open("bg/bg_6.png").resize((self.w, self.h))
            self.bg_img6 = ImageTk.PhotoImage(bg_6)
            self.canvas.bg_6 = self.bg_img6
            self.canvas.create_image(0, 0, image=self.bg_img6, anchor="nw")
        except FileNotFoundError:
            self.canvas.create_text(self.w*0.5, self.h*0.5, text="Background 6 Gagal Dimuat", fill="red")

        title_font = self.load_font("More Sugar", 70, "normal")
        subtitle_font = self.load_font("More Sugar", 35, "normal")
        
        self.create_outlined_text(
            self.canvas,
            self.w * 0.50,      
            self.h * 0.16,      
            text="REKOMENDASI",
            font=title_font,
            fill="#B4602F",
            outline="white",
            outline_width=4)

        self.create_outlined_text(
            self.canvas,
            self.w * 0.50,
            self.h * 0.26,
            text="MAKANAN UNTUK KAMU",
            font=subtitle_font,
            fill="#B4602F",
            outline="white",
            outline_width=3)
        
        title_font_footer = self.load_font("More Sugar", 20, "normal")

        text_id = self.create_outlined_text(
        self.canvas,
        self.w * 0.50,
        self.h * 0.96,
        text="KEMBALI KE HALAMAN AWAL",
        font=title_font_footer,
        fill="#B4602F",
        outline="white",
        outline_width=2)

        self.canvas.tag_bind(text_id, "<Button-1>", lambda e: (self.klik_sd(),self.page_1()))

        self.exit_button()
        
        # TAMPILKAN HASIL 
        if recommendations:
            image_size = 200
            TEXT_WRAP_WIDTH = 240 
            RECT_HEIGHT = 200
            y_pos_gambar = self.h * 0.45       
            Y_POS_NAMA = y_pos_gambar + 140    
            Y_POS_DESKRIPSI = Y_POS_NAMA + 130
            
            x_positions = []
            if count == 1:
                x_positions.append(self.w * 0.50)
            elif count == 2:
                spacing = 300 
                center_offset = spacing / 2
                x_positions.append(self.w * 0.50 - center_offset)
                x_positions.append(self.w * 0.50 + center_offset)
            elif count >= 3:
                x_positions.append(self.w * 0.25)
                x_positions.append(self.w * 0.50)
                x_positions.append(self.w * 0.75)

            # Iterasi dan Gambar Hasil
            for i, item in enumerate(recommendations[:3]): # Batasi maksimal 3 item
                x_pos = x_positions[i]
                
                # --- TAMPILKAN GAMBAR ---
                image_path = item['Gambar'] 
                
                try:
                    img = Image.open(image_path)
                    img = img.resize((image_size, image_size))
                    tk_img = ImageTk.PhotoImage(img)
                    self.recommendation_images.append(tk_img) 
                    
                    self.canvas.create_image(x_pos, y_pos_gambar, image=tk_img, anchor="center")

                except FileNotFoundError:
                    self.canvas.create_rectangle(
                        x_pos - 125, y_pos_gambar - 125, x_pos + 125, y_pos_gambar + 125, fill="#cc3333", outline="white"
                    )
                    self.canvas.create_text(
                        x_pos, y_pos_gambar, text=f"Gambar {os.path.basename(image_path)}\nGAGAL DITEMUKAN!", 
                        font=("Arial", 14, "bold"), fill="white", justify=tk.CENTER
                    )

                # --- TAMPILKAN NAMA MAKANAN ---
                self.canvas.create_text(
                    x_pos, Y_POS_NAMA, 
                    text=item['Nama'],
                    font=("More Sugar", 24, "bold"), fill="#0F0F0F" 
                )
                
                # --- LOGIKA BACKGROUND DESKRIPSI ---
                y_center_text = Y_POS_DESKRIPSI

                self.canvas.create_rectangle(
                    x_pos - (TEXT_WRAP_WIDTH / 2) - 7,     
                    y_center_text - (RECT_HEIGHT / 2), 
                    x_pos + (TEXT_WRAP_WIDTH / 2) + 7,     
                    y_center_text + (RECT_HEIGHT / 2), 
                    fill="#B4602F",
                    outline='white',                   
                    width=2                            
                )

                # TAMPILKAN DESKRIPSI 
                self.canvas.create_text(
                    x_pos, y_center_text,
                    text=item['Deskripsi'],
                    font=("More Sugar", 16, "bold"), fill="white", width=TEXT_WRAP_WIDTH, justify=tk.CENTER
                )
                
        else:
            try:
                btn_maaf=Image.open("bt/bt_maaf.png").resize((700, 350))
                self.btn_maaf = ImageTk.PhotoImage(btn_maaf)
                self.btn_mf = self.canvas.create_image(self.w * 0.50, self.h * 0.60, image=self.btn_maaf, anchor="center")
            except FileNotFoundError:
                pass
        
root = tk.Tk()
app = App(root)
root.mainloop()