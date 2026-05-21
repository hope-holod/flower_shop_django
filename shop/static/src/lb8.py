import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from PIL import Image, ImageTk
import os

class FlowerBouquetApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Флористический помощник - Подбор букета")
        
        self.bg_color = "#FFF4CB"
        self.accent_color = "#AC638A"
        self.button_color = "#AC638A"
        self.button_hover = "#8B4E6E"
        self.text_color = "#4A3728"

        self.font_title_name = 'AKONY Bold'
        self.font_text_name = 'Montserrat'
        self.font_title = (self.font_title_name, 16, 'bold')
        self.font_heading = (self.font_title_name, 12, 'bold')
        self.font_label = (self.font_text_name, 10)
        self.font_text = (self.font_text_name, 10)
        self.font_result = (self.font_text_name, 10)
        self.font_button = (self.font_text_name, 11, 'bold')
        
        self.flowers_data = {
            "Роза красная": {"сезон": ["весна", "лето", "осень"], "значение": "Любовь, страсть, уважение", "цвет": "Красный"},
            "Роза белая": {"сезон": ["весна", "лето", "осень"], "значение": "Чистота, невинность, новый старт", "цвет": "Белый"},
            "Роза розовая": {"сезон": ["весна", "лето", "осень"], "значение": "Нежность, благодарность, симпатия", "цвет": "Розовый"},
            "Тюльпан": {"сезон": ["весна"], "значение": "Идеальная любовь, весна", "цвет": "Розовый"},
            "Лилия": {"сезон": ["лето"], "значение": "Величие, чистота, изысканность", "цвет": "Белый"},
            "Пион": {"сезон": ["весна", "начало лета"], "значение": "Счастье, богатство, удача", "цвет": "Розовый"},
            "Подсолнух": {"сезон": ["лето", "осень"], "значение": "Счастье, позитив, восхищение", "цвет": "Желтый"},
            "Хризантема": {"сезон": ["осень"], "значение": "Дружба, долголетие", "цвет": "Белый"},
            "Орхидея": {"сезон": ["весна", "лето", "осень", "зима"], "значение": "Роскошь, красота, сила", "цвет": "Фиолетовый"},
            "Гортензия": {"сезон": ["лето", "осень"], "значение": "Искренность, благодарность", "цвет": "Голубой"},
            "Калла": {"сезон": ["весна", "лето"], "значение": "Восхищение, элегантность", "цвет": "Белый"},
            "Гвоздика": {"сезон": ["весна", "лето", "осень"], "значение": "Очарование, отличие", "цвет": "Красный"}
        }
        
        self.setup_ui()
    
    def setup_ui(self):
        self.root.configure(bg=self.bg_color)
        

        title_frame = tk.Frame(self.root, bg=self.bg_color)
        title_frame.pack(pady=(15, 5))
        
        title_label = tk.Label(title_frame, text="Флористический помощник", 
                               font=self.font_title, bg=self.bg_color, fg=self.accent_color)
        title_label.pack()
        
        subtitle = tk.Label(title_frame, text="Подбор букета по сезону, цвету и значению", 
                           font=self.font_label, bg=self.bg_color, fg=self.text_color)
        subtitle.pack()
        
        separator = tk.Frame(self.root, height=2, bg=self.accent_color)
        separator.pack(fill='x', padx=50, pady=5)
        
        # Основной контейнер
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(pady=5, padx=15, fill='both', expand=True)
        
        # Левая панель
        left_panel = tk.Frame(main_frame, bg=self.bg_color)
        left_panel.pack(side='left', padx=(0, 15), fill='both')
        
        # 1. Сезон
        season_frame = tk.LabelFrame(left_panel, text="Сезон", font=self.font_heading, 
                                     bg=self.bg_color, fg=self.accent_color, padx=10, pady=8)
        season_frame.pack(fill='x', pady=(0, 10))
        
        self.season_var = tk.StringVar(value="любой")
        seasons = ["весна", "лето", "осень", "зима", "любой"]
        for i, season in enumerate(seasons):
            rb = tk.Radiobutton(season_frame, text=season.capitalize(), variable=self.season_var, 
                               value=season, bg=self.bg_color, fg=self.text_color,
                               selectcolor=self.bg_color, font=self.font_text,
                               activebackground=self.bg_color)
            rb.grid(row=i//3, column=i%3, padx=8, pady=3, sticky='w')
        
        # 2. Цвет
        color_frame = tk.LabelFrame(left_panel, text="Предпочтения по цвету", 
                                   font=self.font_heading, bg=self.bg_color, fg=self.accent_color, padx=10, pady=8)
        color_frame.pack(fill='x', pady=(0, 10))
        
        color_label = tk.Label(color_frame, text="Выберите цвет цветов:", 
                              bg=self.bg_color, fg=self.text_color, font=self.font_label)
        color_label.pack(anchor='w', pady=2)
        
        self.color_var = tk.StringVar(value="Любой")
        colors = ["Любой", "Красный", "Розовый", "Белый", "Желтый", "Фиолетовый", "Голубой"]
        self.color_combo = ttk.Combobox(color_frame, textvariable=self.color_var, 
                                       values=colors, state="readonly", width=25,
                                       font=self.font_text)
        self.color_combo.pack(pady=3, fill='x')
        
        # 3. Повод
        occasion_frame = tk.LabelFrame(left_panel, text="Повод", 
                                      font=self.font_heading, bg=self.bg_color, fg=self.accent_color, padx=10, pady=8)
        occasion_frame.pack(fill='x', pady=(0, 10))
        
        occasion_label = tk.Label(occasion_frame, text="Выберите событие:", 
                                 bg=self.bg_color, fg=self.text_color, font=self.font_label)
        occasion_label.pack(anchor='w', pady=2)
        
        self.occasion_var = tk.StringVar()
        occasions = ["Романтическое свидание", "День рождения", "Юбилей", 
                    "Извинение", "Благодарность", "Просто так", "Свадьба"]
        self.occasion_combo = ttk.Combobox(occasion_frame, textvariable=self.occasion_var, 
                                          values=occasions, state="readonly", width=25,
                                          font=self.font_text)
        self.occasion_combo.pack(pady=3, fill='x')
        
        # 4. Количество цветов
        quantity_frame = tk.LabelFrame(left_panel, text="Количество цветов", 
                                      font=self.font_heading, bg=self.bg_color, fg=self.accent_color, padx=10, pady=8)
        quantity_frame.pack(fill='x', pady=(0, 10))
        
        self.quantity_var = tk.IntVar(value=5)
        self.quantity_scale = tk.Scale(quantity_frame, from_=1, to=21, orient='horizontal', 
                                      variable=self.quantity_var, bg=self.bg_color, 
                                      fg=self.text_color, font=self.font_text,
                                      highlightbackground=self.accent_color,
                                      troughcolor="#E8D5B7", length=250)
        self.quantity_scale.pack(pady=5)
        
        quantity_value_label = tk.Label(quantity_frame, text="От 1 до 21 цветка (только нечетное)", 
                                       bg=self.bg_color, fg="#8B7355", font=self.font_label)
        quantity_value_label.pack()
        
        right_panel = tk.Frame(main_frame, bg="#FFF4CB", relief='solid', bd=1)
        right_panel.pack(side='right', fill='both', expand=True)
        
        result_title = tk.Label(right_panel, text="Ваш идеальный букет", 
                               font=self.font_heading, bg="#FFF4CB", fg=self.accent_color)
        result_title.pack(pady=10)
        
        text_frame = tk.Frame(right_panel, bg="#FFF4CB")
        text_frame.pack(pady=8, padx=10, fill='both', expand=True)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.result_text = tk.Text(text_frame, font=self.font_result,
                                  wrap='word', bg="#FFF4CB", fg=self.text_color,
                                  yscrollcommand=scrollbar.set, padx=10, pady=10)
        self.result_text.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=self.result_text.yview)

        button_frame = tk.Frame(right_panel, bg="#FFF4CB")
        button_frame.pack(pady=12)
        
        button_style = {
            'bg': self.button_color,
            'fg': 'white',
            'font': self.font_button,
            'padx': 15,
            'pady': 6,
            'cursor': 'hand2',
            'relief': 'flat',
            'bd': 0
        }
        
        self.select_button = tk.Button(button_frame, text="Подобрать букет", 
                                      command=self.select_bouquet, **button_style)
        self.select_button.pack(side='left', padx=5)
        self.select_button.bind("<Enter>", lambda e: self.select_button.config(bg=self.button_hover))
        self.select_button.bind("<Leave>", lambda e: self.select_button.config(bg=self.button_color))
        
        self.meaning_button = tk.Button(button_frame, text="Значение цветка", 
                                       command=self.show_flower_meaning, **button_style)
        self.meaning_button.pack(side='left', padx=5)
        self.meaning_button.bind("<Enter>", lambda e: self.meaning_button.config(bg=self.button_hover))
        self.meaning_button.bind("<Leave>", lambda e: self.meaning_button.config(bg=self.button_color))
        
        self.season_button = tk.Button(button_frame, text="Сезонные рекомендации", 
                                      command=self.show_seasonal_recommendations, **button_style)
        self.season_button.pack(side='left', padx=5)
        self.season_button.bind("<Enter>", lambda e: self.season_button.config(bg=self.button_hover))
        self.season_button.bind("<Leave>", lambda e: self.season_button.config(bg=self.button_color))
        
        self.root.update()

        screen_height = self.root.winfo_screenheight()
        max_allowed_height = min(980, screen_height - 150)

        req_width = min(self.root.winfo_reqwidth(), 1440)
        req_height = min(self.root.winfo_reqheight(), max_allowed_height)

        self.root.geometry(f"{req_width}x{req_height}")
        self.root.maxsize(1440, max_allowed_height)
        
        self.show_welcome_message()
    
    def get_current_season(self):
        month = datetime.now().month
        if month in [3, 4, 5]:
            return "весна"
        elif month in [6, 7, 8]:
            return "лето"
        elif month in [9, 10, 11]:
            return "осень"
        else:
            return "зима"
    
    def show_welcome_message(self):
        current_season = self.get_current_season()
        self.result_text.delete(1.0, tk.END)
        
        try:
            if os.path.exists("img.jpg"):
                img = Image.open("img.jpg")
                img = img.resize((160, 160), Image.LANCZOS)
                self.welcome_img = ImageTk.PhotoImage(img)
                
                self.result_text.image_create(tk.END, image=self.welcome_img)
                self.result_text.insert(tk.END, "\n\n")
        except:
            pass 
        
        self.result_text.insert(tk.END, "Добро пожаловать во Флористический помощник!\n\n")
        self.result_text.insert(tk.END, f"Сейчас сезон: {current_season.capitalize()}\n")
        self.result_text.insert(tk.END, "\n\n")
        self.result_text.insert(tk.END, "Что я могу сделать:\n")
        self.result_text.insert(tk.END, "• Подобрать идеальный букет под ваш запрос\n")
        self.result_text.insert(tk.END, "• Рассказать значение любого цветка\n")
        self.result_text.insert(tk.END, "• Порекомендовать сезонные цветы\n\n")
        self.result_text.insert(tk.END, "Выберите параметры слева и нажмите 'Подобрать букет'!")
    
    def select_bouquet(self):
        selected_season = self.season_var.get()
        preferred_color = self.color_var.get()
        occasion = self.occasion_var.get()
        quantity = self.quantity_var.get()
        
        if quantity % 2 == 0:
            quantity = quantity + 1 if quantity < 21 else quantity - 1
            messagebox.showwarning("Корректировка количества", 
                                 f"Четное количество цветов не используется в букетах.\n"
                                 f"Количество изменено на нечетное: {quantity}")
        
        suitable_flowers = []
        for flower, data in self.flowers_data.items():
            if selected_season != "любой" and selected_season not in data["сезон"]:
                continue
            if preferred_color != "Любой" and preferred_color != data["цвет"]:
                continue
            suitable_flowers.append(flower)
        
        self.result_text.delete(1.0, tk.END)
        
        if not suitable_flowers:
            self.result_text.insert(tk.END, "К сожалению, цветов не найдено по вашим критериям.\n\n")
            self.result_text.insert(tk.END, "Попробуйте изменить параметры поиска.")
            return
        
        bouquet_flowers = suitable_flowers[:min(quantity, len(suitable_flowers))]
        
        if quantity > len(suitable_flowers):
            extra_needed = quantity - len(bouquet_flowers)
            for i in range(extra_needed):
                bouquet_flowers.append(suitable_flowers[i % len(suitable_flowers)])
        
        self.result_text.insert(tk.END, "ВАШ ИДЕАЛЬНЫЙ БУКЕТ\n")
        self.result_text.insert(tk.END, "\n\n")
        self.result_text.insert(tk.END, f"Сезон: {selected_season.capitalize()}\n")
        self.result_text.insert(tk.END, f"Цвет: {preferred_color}\n")
        if occasion:
            self.result_text.insert(tk.END, f"Повод: {occasion}\n")
        self.result_text.insert(tk.END, f"Запрошено цветов: {quantity}\n")
        self.result_text.insert(tk.END, f"В букете: {len(bouquet_flowers)} цветков (нечетное)\n\n")
        
        self.result_text.insert(tk.END, "Состав букета:\n")
        
        flower_count = {}
        for flower in bouquet_flowers:
            flower_count[flower] = flower_count.get(flower, 0) + 1
        
        for flower, count in flower_count.items():
            meaning_short = self.flowers_data[flower]["значение"].split(",")[0]
            if count == 1:
                self.result_text.insert(tk.END, f"  - {flower} - {meaning_short}\n")
            else:
                self.result_text.insert(tk.END, f"  - {flower} ({count} шт.) - {meaning_short}\n")
        
        self.result_text.insert(tk.END, "\nРекомендации:\n")
        self.result_text.insert(tk.END, "  • Меняйте воду каждый день\n")
        self.result_text.insert(tk.END, "  • Держите в прохладном месте\n")
        self.result_text.insert(tk.END, "  • Избегайте сквозняков\n")
        
        self.root.update()
        current_height = self.root.winfo_height()
        needed_height = self.result_text.winfo_reqheight() + 400
        if needed_height > current_height:
            self.root.geometry(f"{self.root.winfo_width()}x{needed_height}")
    
    def show_flower_meaning(self):
        # Добавьте в начало метода show_flower_meaning:
        print("Текущая рабочая директория:", os.getcwd())
        print("Существует ли папка images:", os.path.exists("images"))
        if os.path.exists("images"):
            print("Файлы в папке images:", os.listdir("images"))

        """Окно со значением цветов с картинками"""
        meaning_window = tk.Toplevel(self.root)
        meaning_window.title("Значение цветов")
        meaning_window.configure(bg=self.bg_color)
        
        title = tk.Label(meaning_window, text="Значение цветов", 
                        font=self.font_title, bg=self.bg_color, fg=self.accent_color)
        title.pack(pady=15)
        
        frame = tk.Frame(meaning_window, bg=self.bg_color)
        frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        canvas = tk.Canvas(frame, bg=self.bg_color, highlightthickness=0)
        scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.bg_color)
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        flower_files = {
            "Роза красная": "roza_krasnaya.jpg",
            "Роза белая": "roza_belaya.jpg",
            "Роза розовая": "roza_rozovaya.jpg",
            "Тюльпан": "tyulpan.jpg",
            "Лилия": "liliya.jpg",
            "Пион": "pion.jpg",
            "Подсолнух": "podsolnuh.jpg",
            "Хризантема": "hrizantema.jpg",
            "Орхидея": "orhideya.jpg",
            "Гортензия": "gortenziya.jpg",
            "Калла": "kalla.jpg",
            "Гвоздика": "gvozdika.jpg"
        }
        
        for flower, data in self.flowers_data.items():
            flower_frame = tk.Frame(scrollable_frame, bg="#FFF4CB", relief='solid', bd=1)
            flower_frame.pack(fill='x', pady=5, padx=5)
            
            image_frame = tk.Frame(flower_frame, bg="#FFF4CB", width=80, height=80)
            image_frame.pack(side='left', padx=10, pady=5)
            image_frame.pack_propagate(False)
            
            try:
                file_name = flower_files.get(flower, "")
                img_path = os.path.join("images", file_name)
                
                if os.path.exists(img_path):
                    img = Image.open(img_path)
                    img.thumbnail((80, 80), Image.LANCZOS)
                    flower_img = ImageTk.PhotoImage(img)
                    
                    img_label = tk.Label(image_frame, image=flower_img, bg="#FFF4CB")
                    img_label.image = flower_img
                    img_label.pack(expand=True)
                else:
                    color_canvas = tk.Canvas(image_frame, width=70, height=70, bg="#FFF4CB", highlightthickness=0)
                    color_canvas.pack()
                    color_canvas.create_rectangle(5, 5, 65, 65, fill="#FFF4CB", outline=self.accent_color, width=2)
                    color_canvas.create_text(35, 35, text="🌼", font=("Arial", 30))
            except Exception as e:
                    color_canvas = tk.Canvas(image_frame, width=70, height=70, bg="#FFF4CB", highlightthickness=0)
                    color_canvas.pack()
                    color_canvas.create_rectangle(5, 5, 65, 65, fill="#FFF4CB", outline=self.accent_color, width=2)
                    color_canvas.create_text(35, 35, text="🌼", font=("Arial", 30))
            
            text_frame = tk.Frame(flower_frame, bg="#FFF4CB")
            text_frame.pack(side='left', fill='both', expand=True, padx=10, pady=5)
    
            tk.Label(text_frame, text=flower, font=self.font_heading, 
                    bg="#FFF4CB", fg=self.accent_color).pack(anchor='w', pady=(0, 5))
            
            tk.Label(text_frame, text=f"Значение: {data['значение']}", 
                    font=self.font_text, bg="#FFF4CB", fg=self.text_color).pack(anchor='w', pady=2)
            
            tk.Label(text_frame, text=f"Цвет: {data['цвет']} | Сезон: {', '.join(data['сезон'])}", 
                    font=self.font_label, bg="#FFF4CB", fg="#8B7355").pack(anchor='w', pady=2)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        close_btn = tk.Button(meaning_window, text="Закрыть", command=meaning_window.destroy,
                            bg=self.button_color, fg="white", font=self.font_text,
                            padx=20, pady=5, cursor="hand2")
        close_btn.pack(pady=10)
        
        meaning_window.update()
        meaning_window.geometry(f"{max(scrollable_frame.winfo_reqwidth() + 100, 500)}x{min(scrollable_frame.winfo_reqheight() + 150, 650)}")
        meaning_window.minsize(450, 400)



    def show_seasonal_recommendations(self):
        selected_season = self.season_var.get()
        
        if selected_season == "любой":
            current_season = self.get_current_season()
            season_to_show = current_season
            season_source = f"текущий сезон ({current_season})"
        else:
            season_to_show = selected_season
            season_source = f"выбранный сезон ({selected_season})"
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, f"СЕЗОННЫЕ РЕКОМЕНДАЦИИ - {season_to_show.upper()}\n")
        self.result_text.insert(tk.END, f"(по {season_source})\n")
        self.result_text.insert(tk.END, "\n\n")
        
        seasonal_flowers = []
        for flower, data in self.flowers_data.items():
            if season_to_show in data["сезон"]:
                seasonal_flowers.append((flower, data))
        
        if seasonal_flowers:
            self.result_text.insert(tk.END, f"Цветы, которые цветут в {season_to_show}:\n\n")
            
            for flower, data in seasonal_flowers:
                self.result_text.insert(tk.END, f"  - {flower}\n")
                self.result_text.insert(tk.END, f"    Значение: {data['значение']}\n")
                self.result_text.insert(tk.END, f"    Цвет: {data['цвет']}\n")
                self.result_text.insert(tk.END, f"    Сезоны: {', '.join(data['сезон'])}\n\n")
            
            self.result_text.insert(tk.END, "Советы:\n")
            self.result_text.insert(tk.END, "  • Сезонные цветы дольше сохраняют свежесть\n")
            self.result_text.insert(tk.END, "  • Они более доступны по цене\n")
        else:
            self.result_text.insert(tk.END, f"К сожалению, нет данных о цветах, цветущих в {season_to_show}.\n")
        
        self.root.update()
        current_height = self.root.winfo_height()
        needed_height = self.result_text.winfo_reqheight() + 400
        if needed_height > current_height:
            self.root.geometry(f"{self.root.winfo_width()}x{needed_height}")

if __name__ == "__main__":
    root = tk.Tk()
    app = FlowerBouquetApp(root)
    root.mainloop()