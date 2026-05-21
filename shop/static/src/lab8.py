# import tkinter as tk
# from tkinter import ttk, messagebox
# from datetime import datetime

# class FlowerBouquetApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Флористический помощник - Подбор букета")
        
#         # Цветовая схема
#         self.bg_color = "#FFF4CB"
#         self.accent_color = "#AC638A"
#         self.button_color = "#AC638A"
#         self.button_hover = "#8B4E6E"
#         self.text_color = "#4A3728"
        
#         self.root.configure(bg=self.bg_color)
        
#         # Настройка шрифта
#         from tkinter import font
#         system_fonts = [f.lower() for f in font.families()]
        
#         self.font_name = 'Akony'
#         self.font_name2 = 'Montserrat'
        
#         self.font_title = (self.font_name, 16, 'bold')
#         self.font_heading = (self.font_name2, 11, 'bold')
#         self.font_text = (self.font_name2, 10)
#         self.font_result = (self.font_name2, 10)
        
#         # Данные о цветах
#         self.flowers_data = {
#             "Роза красная": {"сезон": ["весна", "лето", "осень"], "значение": "Любовь, страсть, уважение", "цвет": "Красный"},
#             "Роза белая": {"сезон": ["весна", "лето", "осень"], "значение": "Чистота, невинность, новый старт", "цвет": "Белый"},
#             "Роза розовая": {"сезон": ["весна", "лето", "осень"], "значение": "Нежность, благодарность, симпатия", "цвет": "Розовый"},
#             "Тюльпан": {"сезон": ["весна"], "значение": "Идеальная любовь, весна", "цвет": "Розовый"},
#             "Лилия": {"сезон": ["лето"], "значение": "Величие, чистота, изысканность", "цвет": "Белый"},
#             "Пион": {"сезон": ["весна", "начало лета"], "значение": "Счастье, богатство, удача", "цвет": "Розовый"},
#             "Подсолнух": {"сезон": ["лето", "осень"], "значение": "Счастье, позитив, восхищение", "цвет": "Желтый"},
#             "Хризантема": {"сезон": ["осень"], "значение": "Дружба, долголетие", "цвет": "Белый"},
#             "Орхидея": {"сезон": ["весна", "лето", "осень", "зима"], "значение": "Роскошь, красота, сила", "цвет": "Фиолетовый"},
#             "Гортензия": {"сезон": ["лето", "осень"], "значение": "Искренность, благодарность", "цвет": "Голубой"},
#             "Калла": {"сезон": ["весна", "лето"], "значение": "Восхищение, элегантность", "цвет": "Белый"},
#             "Гвоздика": {"сезон": ["весна", "лето", "осень"], "значение": "Очарование, отличие", "цвет": "Красный"}
#         }
        
#         self.setup_ui()
        
#     def setup_ui(self):
#         # Заголовок
#         title_frame = tk.Frame(self.root, bg=self.bg_color)
#         title_frame.pack(pady=(15, 5))
        
#         title_label = tk.Label(title_frame, text="Флористический помощник", 
#                                font=self.font_title, bg=self.bg_color, fg=self.accent_color)
#         title_label.pack()
        
#         subtitle = tk.Label(title_frame, text="Подбор букета по сезону, цвету и значению", 
#                            font=self.font_text, bg=self.bg_color, fg=self.text_color)
#         subtitle.pack()
        
#         # Основной контейнер
#         main_frame = tk.Frame(self.root, bg=self.bg_color)
#         main_frame.pack(pady=5, padx=15, fill='both', expand=True)
        
#         # Левая панель
#         left_panel = tk.Frame(main_frame, bg=self.bg_color, width=300)
#         left_panel.pack(side='left', padx=(0, 10), fill='both', expand=True)
        
#         # 1. Сезон (радиокнопки) - уменьшил отступы
#         season_frame = tk.LabelFrame(left_panel, text="Сезон", font=self.font_heading, 
#                                      bg=self.bg_color, fg=self.accent_color, padx=10, pady=5)
#         season_frame.pack(fill='x', pady=(0, 8))
        
#         self.season_var = tk.StringVar(value="любой")
#         seasons = ["весна", "лето", "осень", "зима", "любой"]
#         for i, season in enumerate(seasons):
#             rb = tk.Radiobutton(season_frame, text=season.capitalize(), variable=self.season_var, 
#                                value=season, bg=self.bg_color, fg=self.text_color,
#                                selectcolor=self.bg_color, font=self.font_text,
#                                activebackground=self.bg_color)
#             rb.grid(row=i//3, column=i%3, padx=8, pady=2, sticky='w')
        
#         # 2. Цвет (комбобокс) - уменьшил отступы
#         color_frame = tk.LabelFrame(left_panel, text="Предпочтения по цвету", 
#                                    font=self.font_heading, bg=self.bg_color, fg=self.accent_color, padx=10, pady=5)
#         color_frame.pack(fill='x', pady=(0, 8))
        
#         color_label = tk.Label(color_frame, text="Выберите цвет цветов:", 
#                               bg=self.bg_color, fg=self.text_color, font=self.font_text)
#         color_label.pack(anchor='w', pady=2)
        
#         self.color_var = tk.StringVar(value="Любой")
#         colors = ["Любой", "Красный", "Розовый", "Белый", "Желтый", "Фиолетовый", "Голубой"]
#         self.color_combo = ttk.Combobox(color_frame, textvariable=self.color_var, 
#                                        values=colors, state="readonly", width=25,
#                                        font=self.font_text)
#         self.color_combo.pack(pady=2, fill='x')
        
#         # 3. Повод - уменьшил отступы
#         occasion_frame = tk.LabelFrame(left_panel, text="Повод", 
#                                       font=self.font_heading, bg=self.bg_color, fg=self.accent_color, padx=10, pady=5)
#         occasion_frame.pack(fill='x', pady=(0, 8))
        
#         occasion_label = tk.Label(occasion_frame, text="Выберите событие:", 
#                                  bg=self.bg_color, fg=self.text_color, font=self.font_text)
#         occasion_label.pack(anchor='w', pady=2)
        
#         self.occasion_var = tk.StringVar()
#         occasions = ["Романтическое свидание", "День рождения", "Юбилей", 
#                     "Извинение", "Благодарность", "Просто так", "Свадьба"]
#         self.occasion_combo = ttk.Combobox(occasion_frame, textvariable=self.occasion_var, 
#                                           values=occasions, state="readonly", width=25,
#                                           font=self.font_text)
#         self.occasion_combo.pack(pady=2, fill='x')
        
#         # 4. Количество цветов (ползунок) - уменьшил отступы
#         quantity_frame = tk.LabelFrame(left_panel, text="Количество цветов", 
#                                       font=self.font_heading, bg=self.bg_color, fg=self.accent_color, padx=10, pady=5)
#         quantity_frame.pack(fill='x', pady=(0, 8))
        
#         self.quantity_var = tk.IntVar(value=7)
#         self.quantity_scale = tk.Scale(quantity_frame, from_=1, to=21, orient='horizontal', 
#                                       variable=self.quantity_var, bg=self.bg_color, 
#                                       fg=self.text_color, font=self.font_text,
#                                       highlightbackground=self.accent_color,
#                                       troughcolor="#E8D5B7", length=250)
#         self.quantity_scale.pack(pady=2)
        
#         quantity_value_label = tk.Label(quantity_frame, text="От 1 до 21 цветка (только нечетное)", 
#                                        bg=self.bg_color, fg="#8B7355", font=self.font_text)
#         quantity_value_label.pack()
        
#         # Правая панель - результат
#         right_panel = tk.Frame(main_frame, bg="#FFFFFF", relief='solid', bd=1)
#         right_panel.pack(side='right', padx=(10, 0), fill='both', expand=True)
        
#         result_title = tk.Label(right_panel, text="Ваш идеальный букет", 
#                                font=self.font_heading, bg="#FFFFFF", fg=self.accent_color)
#         result_title.pack(pady=8)
        
#         # Текстовое поле с прокруткой
#         text_frame = tk.Frame(right_panel, bg="#FFFFFF")
#         text_frame.pack(pady=5, padx=8, fill='both', expand=True)
        
#         scrollbar = tk.Scrollbar(text_frame)
#         scrollbar.pack(side='right', fill='y')
        
#         self.result_text = tk.Text(text_frame, height=18, width=45, font=self.font_result,
#                                   wrap='word', bg="#FDF5E6", fg=self.text_color,
#                                   yscrollcommand=scrollbar.set, padx=8, pady=8)
#         self.result_text.pack(side='left', fill='both', expand=True)
#         scrollbar.config(command=self.result_text.yview)
        
#         # Кнопки
#         button_frame = tk.Frame(right_panel, bg="#FFFFFF")
#         button_frame.pack(pady=10)
        
#         button_style = {
#             'bg': self.button_color,
#             'fg': 'white',
#             'font': self.font_heading,
#             'padx': 15,
#             'pady': 5,
#             'cursor': 'hand2',
#             'relief': 'flat',
#             'bd': 0
#         }
        
#         self.select_button = tk.Button(button_frame, text="Подобрать букет", 
#                                       command=self.select_bouquet, **button_style)
#         self.select_button.pack(side='left', padx=4)
#         self.select_button.bind("<Enter>", lambda e: self.select_button.config(bg=self.button_hover))
#         self.select_button.bind("<Leave>", lambda e: self.select_button.config(bg=self.button_color))
        
#         self.meaning_button = tk.Button(button_frame, text="Значение цветка", 
#                                        command=self.show_flower_meaning, **button_style)
#         self.meaning_button.pack(side='left', padx=4)
#         self.meaning_button.bind("<Enter>", lambda e: self.meaning_button.config(bg=self.button_hover))
#         self.meaning_button.bind("<Leave>", lambda e: self.meaning_button.config(bg=self.button_color))
        
#         self.season_button = tk.Button(button_frame, text="Сезонные рекомендации", 
#                                       command=self.show_seasonal_recommendations, **button_style)
#         self.season_button.pack(side='left', padx=4)
#         self.season_button.bind("<Enter>", lambda e: self.season_button.config(bg=self.button_hover))
#         self.season_button.bind("<Leave>", lambda e: self.season_button.config(bg=self.button_color))
        
#         # Авто-подстройка размера окна под контент
#         self.root.update()
#         self.root.minsize(self.root.winfo_width(), self.root.winfo_height())
        
#         # Приветствие
#         self.show_welcome_message()
    
#     def get_current_season(self):
#         month = datetime.now().month
#         if month in [3, 4, 5]:
#             return "весна"
#         elif month in [6, 7, 8]:
#             return "лето"
#         elif month in [9, 10, 11]:
#             return "осень"
#         else:
#             return "зима"
    
#     def show_welcome_message(self):
#         current_season = self.get_current_season()
#         self.result_text.delete(1.0, tk.END)
#         self.result_text.insert(tk.END, "Добро пожаловать во Флористический помощник!\n\n")
#         self.result_text.insert(tk.END, f"Сейчас сезон: {current_season.capitalize()}\n")
#         self.result_text.insert(tk.END, "-" * 40 + "\n\n")
#         self.result_text.insert(tk.END, "Что я могу сделать:\n")
#         self.result_text.insert(tk.END, "• Подобрать идеальный букет под ваш запрос\n")
#         self.result_text.insert(tk.END, "• Рассказать значение любого цветка\n")
#         self.result_text.insert(tk.END, "• Порекомендовать сезонные цветы\n\n")
#         self.result_text.insert(tk.END, "Выберите параметры слева и нажмите 'Подобрать букет'!")
    
#         selected_season = self.season_var.get()
#         preferred_color = self.color_var.get()
#         occasion = self.occasion_var.get()
#         quantity = self.quantity_var.get()
        
#         # Делаем количество нечетным
#         if quantity % 2 == 0:
#             quantity = quantity + 1 if quantity < 21 else quantity - 1
#             messagebox.showwarning("Корректировка количества", 
#                                  f"Четное количество цветов не используется в букетах.\n"
#                                  f"Количество изменено на нечетное: {quantity}")
        
#         # Фильтрация цветов
#         suitable_flowers = []
#         for flower, data in self.flowers_data.items():
#             if selected_season != "любой" and selected_season not in data["сезон"]:
#                 continue
#             if preferred_color != "Любой" and preferred_color != data["цвет"]:
#                 continue
#             suitable_flowers.append(flower)
        
#         # Формируем букет
#         bouquet_flowers = suitable_flowers[:min(quantity, len(suitable_flowers))]
        
#         self.result_text.delete(1.0, tk.END)
        
#         if not bouquet_flowers:
#             self.result_text.insert(tk.END, "К сожалению, цветов не найдено по вашим критериям.\n\n")
#             self.result_text.insert(tk.END, "Попробуйте изменить параметры поиска.")
#             return
        
#         self.result_text.insert(tk.END, "ВАШ ИДЕАЛЬНЫЙ БУКЕТ\n")
#         self.result_text.insert(tk.END, "=" * 40 + "\n\n")
#         self.result_text.insert(tk.END, f"Сезон: {selected_season.capitalize()}\n")
#         self.result_text.insert(tk.END, f"Цвет: {preferred_color}\n")
#         if occasion:
#             self.result_text.insert(tk.END, f"Повод: {occasion}\n")
#         self.result_text.insert(tk.END, f"Количество: {len(bouquet_flowers)} цветков\n\n")
        
#         self.result_text.insert(tk.END, "Состав букета:\n")
#         flower_count = {}
#         for flower in bouquet_flowers:
#             flower_count[flower] = flower_count.get(flower, 0) + 1
        
#         for flower, count in flower_count.items():
#             meaning_short = self.flowers_data[flower]["значение"].split(",")[0]
#             self.result_text.insert(tk.END, f"  • {flower} x{count} - {meaning_short}\n")
        
#         self.result_text.insert(tk.END, "\nРекомендации:\n")
#         self.result_text.insert(tk.END, "  • Меняйте воду каждый день\n")
#         self.result_text.insert(tk.END, "  • Держите в прохладном месте\n")
#         self.result_text.insert(tk.END, "  • Избегайте сквозняков\n")
#     def select_bouquet(self):
#         selected_season = self.season_var.get()
#         preferred_color = self.color_var.get()
#         occasion = self.occasion_var.get()
#         quantity = self.quantity_var.get()
        
#         # Делаем количество нечетным
#         original_quantity = quantity
#         if quantity % 2 == 0:
#             quantity = quantity + 1 if quantity < 21 else quantity - 1
#             if original_quantity != quantity:
#                 messagebox.showwarning("Корректировка количества", 
#                                     f"Четное количество цветов не используется в букетах.\n"
#                                     f"Количество изменено на нечетное: {quantity}")
        
#         # Фильтрация цветов
#         suitable_flowers = []
#         for flower, data in self.flowers_data.items():
#             if selected_season != "любой" and selected_season not in data["сезон"]:
#                 continue
#             if preferred_color != "Любой" and preferred_color != data["цвет"]:
#                 continue
#             suitable_flowers.append(flower)
        
#         self.result_text.delete(1.0, tk.END)
        
#         if not suitable_flowers:
#             self.result_text.insert(tk.END, "К сожалению, цветов не найдено по вашим критериям.\n\n")
#             self.result_text.insert(tk.END, "Попробуйте изменить параметры поиска.")
#             return
        
#         # ФОРМИРУЕМ БУКЕТ С ПОВТОРЕНИЯМИ, ЧТОБЫ ДОСТИЧЬ НУЖНОГО КОЛИЧЕСТВА
#         bouquet_flowers = []
#         flower_index = 0
#         available_count = len(suitable_flowers)
        
#         # Повторяем цветы по кругу, пока не наберем нужное количество
#         for i in range(quantity):
#             bouquet_flowers.append(suitable_flowers[flower_index % available_count])
#             flower_index += 1
        
#         # Проверяем, что итоговое количество нечетное (дополнительная страховка)
#         if len(bouquet_flowers) % 2 == 0 and len(bouquet_flowers) > 1:
#             bouquet_flowers.pop()  # убираем один цветок, если вдруг четное
#             if bouquet_flowers:
#                 messagebox.showwarning("Корректировка", 
#                                     f"Количество скорректировано до нечетного: {len(bouquet_flowers)}")
        
#         self.result_text.insert(tk.END, "ВАШ ИДЕАЛЬНЫЙ БУКЕТ\n")
#         self.result_text.insert(tk.END, "=" * 40 + "\n\n")
#         self.result_text.insert(tk.END, f"Сезон: {selected_season.capitalize()}\n")
#         self.result_text.insert(tk.END, f"Цвет: {preferred_color}\n")
#         if occasion:
#             self.result_text.insert(tk.END, f"Повод: {occasion}\n")
#         self.result_text.insert(tk.END, f"Запрошено цветов: {quantity}\n")
#         self.result_text.insert(tk.END, f"В букете: {len(bouquet_flowers)} цветков\n\n")
        
#         # Показываем состав
#         self.result_text.insert(tk.END, "Состав букета:\n")
#         flower_count = {}
#         for flower in bouquet_flowers:
#             flower_count[flower] = flower_count.get(flower, 0) + 1
        
#         for flower, count in flower_count.items():
#             meaning_short = self.flowers_data[flower]["значение"].split(",")[0]
#             self.result_text.insert(tk.END, f"  • {flower} x{count} - {meaning_short}\n")
        
#         # Если использованы повторы, добавляем пояснение
#         if len(flower_count) < len(bouquet_flowers):
#             self.result_text.insert(tk.END, f"\n(Для достижения нужного количества использованы повторы цветов)\n")
        
#         self.result_text.insert(tk.END, "\nРекомендации:\n")
#         self.result_text.insert(tk.END, "  • Меняйте воду каждый день\n")
#         self.result_text.insert(tk.END, "  • Держите в прохладном месте\n")
#         self.result_text.insert(tk.END, "  • Избегайте сквозняков\n")
    
#     def show_flower_meaning(self):
#         meaning_window = tk.Toplevel(self.root)
#         meaning_window.title("Значение цветов")
#         meaning_window.geometry("450x550")
#         meaning_window.configure(bg=self.bg_color)
        
#         title = tk.Label(meaning_window, text="Значение цветов", 
#                         font=self.font_title, bg=self.bg_color, fg=self.accent_color)
#         title.pack(pady=15)
        
#         frame = tk.Frame(meaning_window, bg=self.bg_color)
#         frame.pack(fill='both', expand=True, padx=20, pady=10)
        
#         canvas = tk.Canvas(frame, bg=self.bg_color, highlightthickness=0)
#         scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
#         scrollable_frame = tk.Frame(canvas, bg=self.bg_color)
        
#         scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
#         canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
#         canvas.configure(yscrollcommand=scrollbar.set)
        
#         for flower, data in self.flowers_data.items():
#             flower_frame = tk.Frame(scrollable_frame, bg="#FFFFFF", relief='solid', bd=1)
#             flower_frame.pack(fill='x', pady=5, padx=5)
            
#             tk.Label(flower_frame, text=flower, font=self.font_heading, 
#                     bg="#FFFFFF", fg=self.accent_color).pack(anchor='w', padx=10, pady=5)
#             tk.Label(flower_frame, text=f"Значение: {data['значение']}", 
#                     font=self.font_text, bg="#FFFFFF", fg=self.text_color).pack(anchor='w', padx=10, pady=2)
#             tk.Label(flower_frame, text=f"Цвет: {data['цвет']} | Сезон: {', '.join(data['сезон'])}", 
#                     font=self.font_text, bg="#FFFFFF", fg="#8B7355").pack(anchor='w', padx=10, pady=2)
        
#         canvas.pack(side="left", fill="both", expand=True)
#         scrollbar.pack(side="right", fill="y")
        
#         close_btn = tk.Button(meaning_window, text="Закрыть", command=meaning_window.destroy,
#                              bg=self.button_color, fg="white", font=self.font_text,
#                              padx=20, pady=5, cursor="hand2")
#         close_btn.pack(pady=10)
    
#     def show_seasonal_recommendations(self):
#         current_season = self.get_current_season()
        
#         self.result_text.delete(1.0, tk.END)
#         self.result_text.insert(tk.END, f"СЕЗОННЫЕ РЕКОМЕНДАЦИИ - {current_season.upper()}\n")
#         self.result_text.insert(tk.END, "=" * 40 + "\n\n")
        
#         seasonal_flowers = []
#         for flower, data in self.flowers_data.items():
#             if current_season in data["сезон"]:
#                 seasonal_flowers.append((flower, data))
        
#         if seasonal_flowers:
#             self.result_text.insert(tk.END, f"Цветы, которые сейчас в сезоне ({current_season}):\n\n")
#             for flower, data in seasonal_flowers:
#                 self.result_text.insert(tk.END, f"• {flower}\n")
#                 self.result_text.insert(tk.END, f"  Значение: {data['значение']}\n")
#                 self.result_text.insert(tk.END, f"  Цвет: {data['цвет']}\n\n")
            
#             self.result_text.insert(tk.END, "Совет: Выбирайте сезонные цветы - они дольше стоят!")
#         else:
#             self.result_text.insert(tk.END, "Нет данных о сезонных цветах для этого времени года.")

# if __name__ == "__main__":
#     root = tk.Tk()
#     app = FlowerBouquetApp(root)
#     root.mainloop()
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class FlowerBouquetApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Флористический помощник - Подбор букета")
        
        # Цветовая схема
        self.bg_color = "#FFF4CB"
        self.accent_color = "#AC638A"
        self.button_color = "#AC638A"
        self.button_hover = "#8B4E6E"
        self.text_color = "#4A3728"
        
        self.root.configure(bg=self.bg_color)
        
        # НАСТРОЙКА ШРИФТОВ
        # Заголовки - Bastia (или Arial если нет)
        # Весь остальной текст - Montserrat (или Segoe UI если нет)
        from tkinter import font
        system_fonts = [f.lower() for f in font.families()]
        
        # Для заголовков
        if 'bastia' in str(system_fonts):
            self.font_title_name = 'Bastia'
        else:
            self.font_title_name = 'Arial'
        
        # Для основного текста - Montserrat
        if 'montserrat' in str(system_fonts):
            self.font_text_name = 'Montserrat'
        else:
            self.font_text_name = 'Segoe UI'
        
        self.font_title = (self.font_title_name, 16, 'bold')
        self.font_heading = (self.font_title_name, 12, 'bold')
        self.font_label = (self.font_text_name, 10)
        self.font_text = (self.font_text_name, 10)
        self.font_result = (self.font_text_name, 10)
        
        # Данные о цветах
        self.flowers_data = {
            "Роза красная": {"сезон": ["весна", "лето", "осень"], "значение": "Любовь, страсть, уважение", "цвет": "Красный", "color_code": "#FF0000"},
            "Роза белая": {"сезон": ["весна", "лето", "осень"], "значение": "Чистота, невинность, новый старт", "цвет": "Белый", "color_code": "#FFFFFF"},
            "Роза розовая": {"сезон": ["весна", "лето", "осень"], "значение": "Нежность, благодарность, симпатия", "цвет": "Розовый", "color_code": "#FF69B4"},
            "Тюльпан": {"сезон": ["весна"], "значение": "Идеальная любовь, весна", "цвет": "Розовый", "color_code": "#FF69B4"},
            "Лилия": {"сезон": ["лето"], "значение": "Величие, чистота, изысканность", "цвет": "Белый", "color_code": "#FFFFFF"},
            "Пион": {"сезон": ["весна", "начало лета"], "значение": "Счастье, богатство, удача", "цвет": "Розовый", "color_code": "#FFB6C1"},
            "Подсолнух": {"сезон": ["лето", "осень"], "значение": "Счастье, позитив, восхищение", "цвет": "Желтый", "color_code": "#FFD700"},
            "Хризантема": {"сезон": ["осень"], "значение": "Дружба, долголетие", "цвет": "Белый", "color_code": "#FFFFFF"},
            "Орхидея": {"сезон": ["весна", "лето", "осень", "зима"], "значение": "Роскошь, красота, сила", "цвет": "Фиолетовый", "color_code": "#9932CC"},
            "Гортензия": {"сезон": ["лето", "осень"], "значение": "Искренность, благодарность", "цвет": "Голубой", "color_code": "#87CEEB"},
            "Калла": {"сезон": ["весна", "лето"], "значение": "Восхищение, элегантность", "цвет": "Белый", "color_code": "#FFFFFF"},
            "Гвоздика": {"сезон": ["весна", "лето", "осень"], "значение": "Очарование, отличие", "цвет": "Красный", "color_code": "#FF0000"}
        }
        
        # Для цветных квадратов (замена изображений)
        self.color_boxes = {}
        self.setup_ui()
    
    def create_color_box(self, color_code, size=20):
        """Создает цветной квадрат для отображения цвета цветка"""
        canvas = tk.Canvas(width=size, height=size, bg=self.bg_color, highlightthickness=0)
        canvas.create_rectangle(2, 2, size-2, size-2, fill=color_code, outline=self.accent_color, width=1)
        return canvas
    
    def setup_ui(self):
        # Заголовок
        title_frame = tk.Frame(self.root, bg=self.bg_color)
        title_frame.pack(pady=(15, 5))
        
        title_label = tk.Label(title_frame, text="Флористический помощник", 
                               font=self.font_title, bg=self.bg_color, fg=self.accent_color)
        title_label.pack()
        
        subtitle = tk.Label(title_frame, text="Подбор букета по сезону, цвету и значению", 
                           font=self.font_label, bg=self.bg_color, fg=self.text_color)
        subtitle.pack()
        
        # Разделитель
        separator = tk.Frame(self.root, height=2, bg=self.accent_color)
        separator.pack(fill='x', padx=50, pady=5)
        
        # Основной контейнер
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(pady=5, padx=15, fill='both', expand=True)
        
        # Левая панель
        left_panel = tk.Frame(main_frame, bg=self.bg_color, width=300)
        left_panel.pack(side='left', padx=(0, 10), fill='both', expand=True)
        
        # 1. Сезон
        season_frame = tk.LabelFrame(left_panel, text="Сезон", font=self.font_heading, 
                                     bg=self.bg_color, fg=self.accent_color, padx=10, pady=5)
        season_frame.pack(fill='x', pady=(0, 8))
        
        self.season_var = tk.StringVar(value="любой")
        seasons = ["весна", "лето", "осень", "зима", "любой"]
        for i, season in enumerate(seasons):
            rb = tk.Radiobutton(season_frame, text=season.capitalize(), variable=self.season_var, 
                               value=season, bg=self.bg_color, fg=self.text_color,
                               selectcolor=self.bg_color, font=self.font_text,
                               activebackground=self.bg_color)
            rb.grid(row=i//3, column=i%3, padx=8, pady=2, sticky='w')
        
        # 2. Цвет
        color_frame = tk.LabelFrame(left_panel, text="Предпочтения по цвету", 
                                   font=self.font_heading, bg=self.bg_color, fg=self.accent_color, padx=10, pady=5)
        color_frame.pack(fill='x', pady=(0, 8))
        
        color_label = tk.Label(color_frame, text="Выберите цвет цветов:", 
                              bg=self.bg_color, fg=self.text_color, font=self.font_label)
        color_label.pack(anchor='w', pady=2)
        
        self.color_var = tk.StringVar(value="Любой")
        colors = ["Любой", "Красный", "Розовый", "Белый", "Желтый", "Фиолетовый", "Голубой"]
        self.color_combo = ttk.Combobox(color_frame, textvariable=self.color_var, 
                                       values=colors, state="readonly", width=25,
                                       font=self.font_text)
        self.color_combo.pack(pady=2, fill='x')
        
        # 3. Повод
        occasion_frame = tk.LabelFrame(left_panel, text="Повод", 
                                      font=self.font_heading, bg=self.bg_color, fg=self.accent_color, padx=10, pady=5)
        occasion_frame.pack(fill='x', pady=(0, 8))
        
        occasion_label = tk.Label(occasion_frame, text="Выберите событие:", 
                                 bg=self.bg_color, fg=self.text_color, font=self.font_label)
        occasion_label.pack(anchor='w', pady=2)
        
        self.occasion_var = tk.StringVar()
        occasions = ["Романтическое свидание", "День рождения", "Юбилей", 
                    "Извинение", "Благодарность", "Просто так", "Свадьба"]
        self.occasion_combo = ttk.Combobox(occasion_frame, textvariable=self.occasion_var, 
                                          values=occasions, state="readonly", width=25,
                                          font=self.font_text)
        self.occasion_combo.pack(pady=2, fill='x')
        
        # 4. Количество цветов
        quantity_frame = tk.LabelFrame(left_panel, text="Количество цветов", 
                                      font=self.font_heading, bg=self.bg_color, fg=self.accent_color, padx=10, pady=5)
        quantity_frame.pack(fill='x', pady=(0, 8))
        
        self.quantity_var = tk.IntVar(value=7)
        self.quantity_scale = tk.Scale(quantity_frame, from_=1, to=21, orient='horizontal', 
                                      variable=self.quantity_var, bg=self.bg_color, 
                                      fg=self.text_color, font=self.font_text,
                                      highlightbackground=self.accent_color,
                                      troughcolor="#E8D5B7", length=250)
        self.quantity_scale.pack(pady=2)
        
        quantity_value_label = tk.Label(quantity_frame, text="От 1 до 21 цветка (только нечетное)", 
                                       bg=self.bg_color, fg="#8B7355", font=self.font_label)
        quantity_value_label.pack()
        
        # Правая панель - результат
        right_panel = tk.Frame(main_frame, bg="#FFFFFF", relief='solid', bd=1)
        right_panel.pack(side='right', padx=(10, 0), fill='both', expand=True)
        
        result_title = tk.Label(right_panel, text="Ваш идеальный букет", 
                               font=self.font_heading, bg="#FFFFFF", fg=self.accent_color)
        result_title.pack(pady=8)
        
        # Текстовое поле
        text_frame = tk.Frame(right_panel, bg="#FFFFFF")
        text_frame.pack(pady=5, padx=8, fill='both', expand=True)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.result_text = tk.Text(text_frame, height=18, width=45, font=self.font_result,
                                  wrap='word', bg="#FDF5E6", fg=self.text_color,
                                  yscrollcommand=scrollbar.set, padx=8, pady=8)
        self.result_text.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=self.result_text.yview)
        
        # Кнопки
        button_frame = tk.Frame(right_panel, bg="#FFFFFF")
        button_frame.pack(pady=10)
        
        button_style = {
            'bg': self.button_color,
            'fg': 'white',
            'font': self.font_heading,
            'padx': 12,
            'pady': 5,
            'cursor': 'hand2',
            'relief': 'flat',
            'bd': 0
        }
        
        self.select_button = tk.Button(button_frame, text="Подобрать букет", 
                                      command=self.select_bouquet, **button_style)
        self.select_button.pack(side='left', padx=4)
        self.select_button.bind("<Enter>", lambda e: self.select_button.config(bg=self.button_hover))
        self.select_button.bind("<Leave>", lambda e: self.select_button.config(bg=self.button_color))
        
        self.meaning_button = tk.Button(button_frame, text="Значение цветка", 
                                       command=self.show_flower_meaning, **button_style)
        self.meaning_button.pack(side='left', padx=4)
        self.meaning_button.bind("<Enter>", lambda e: self.meaning_button.config(bg=self.button_hover))
        self.meaning_button.bind("<Leave>", lambda e: self.meaning_button.config(bg=self.button_color))
        
        self.season_button = tk.Button(button_frame, text="Сезонные рекомендации", 
                                      command=self.show_seasonal_recommendations, **button_style)
        self.season_button.pack(side='left', padx=4)
        self.season_button.bind("<Enter>", lambda e: self.season_button.config(bg=self.button_hover))
        self.season_button.bind("<Leave>", lambda e: self.season_button.config(bg=self.button_color))
        
        # Приветствие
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
        self.result_text.insert(tk.END, "Добро пожаловать во Флористический помощник!\n\n")
        self.result_text.insert(tk.END, f"Сейчас сезон: {current_season.capitalize()}\n")
        self.result_text.insert(tk.END, "-" * 40 + "\n\n")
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
        
        # Делаем количество нечетным
        if quantity % 2 == 0:
            quantity = quantity + 1 if quantity < 21 else quantity - 1
            messagebox.showwarning("Корректировка количества", 
                                 f"Четное количество цветов не используется в букетах.\n"
                                 f"Количество изменено на нечетное: {quantity}")
        
        # Фильтрация цветов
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
        
        # Формируем букет с повторами
        bouquet_flowers = []
        flower_index = 0
        available_count = len(suitable_flowers)
        
        for i in range(quantity):
            bouquet_flowers.append(suitable_flowers[flower_index % available_count])
            flower_index += 1
        
        self.result_text.insert(tk.END, "ВАШ ИДЕАЛЬНЫЙ БУКЕТ\n")
        self.result_text.insert(tk.END, "-" * 40 + "\n\n")
        self.result_text.insert(tk.END, f"Сезон: {selected_season.capitalize()}\n")
        self.result_text.insert(tk.END, f"Цвет: {preferred_color}\n")
        if occasion:
            self.result_text.insert(tk.END, f"Повод: {occasion}\n")
        self.result_text.insert(tk.END, f"Запрошено цветов: {quantity}\n")
        self.result_text.insert(tk.END, f"В букете: {len(bouquet_flowers)} цветков\n\n")
        
        self.result_text.insert(tk.END, "Состав букета:\n")
        flower_count = {}
        for flower in bouquet_flowers:
            flower_count[flower] = flower_count.get(flower, 0) + 1
        
        for flower, count in flower_count.items():
            meaning_short = self.flowers_data[flower]["значение"].split(",")[0]
            self.result_text.insert(tk.END, f"  • {flower} x{count} - {meaning_short}\n")
        
        if len(flower_count) < len(bouquet_flowers):
            self.result_text.insert(tk.END, f"\n(Для достижения нужного количества использованы повторы цветов)\n")
        
        self.result_text.insert(tk.END, "\nРекомендации:\n")
        self.result_text.insert(tk.END, "  • Меняйте воду каждый день\n")
        self.result_text.insert(tk.END, "  • Держите в прохладном месте\n")
        self.result_text.insert(tk.END, "  • Избегайте сквозняков\n")
    
    def show_flower_meaning(self):
        """Окно со значением цветов и цветными квадратами"""
        meaning_window = tk.Toplevel(self.root)
        meaning_window.title("Значение цветов")
        meaning_window.geometry("500x600")
        meaning_window.configure(bg=self.bg_color)
        
        # Заголовок
        title = tk.Label(meaning_window, text="Значение цветов", 
                        font=self.font_title, bg=self.bg_color, fg=self.accent_color)
        title.pack(pady=15)
        
        # Фрейм с прокруткой
        frame = tk.Frame(meaning_window, bg=self.bg_color)
        frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        canvas = tk.Canvas(frame, bg=self.bg_color, highlightthickness=0)
        scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.bg_color)
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Для каждого цветка создаем карточку с цветным квадратом
        for flower, data in self.flowers_data.items():
            flower_frame = tk.Frame(scrollable_frame, bg="#FFFFFF", relief='solid', bd=1)
            flower_frame.pack(fill='x', pady=6, padx=5)
            
            # Верхняя строка с названием и цветным квадратом
            top_frame = tk.Frame(flower_frame, bg="#FFFFFF")
            top_frame.pack(fill='x', padx=10, pady=5)
            
            # Цветной квадрат
            color_box = self.create_color_box(data["color_code"], size=24)
            color_box.pack(side='left', padx=(0, 10))
            
            # Название цветка
            name_label = tk.Label(top_frame, text=flower, font=self.font_heading, 
                                 bg="#FFFFFF", fg=self.accent_color)
            name_label.pack(side='left')
            
            # Информация о значении
            tk.Label(flower_frame, text=f"Значение: {data['значение']}", 
                    font=self.font_text, bg="#FFFFFF", fg=self.text_color).pack(anchor='w', padx=15, pady=2)
            
            # Информация о цвете и сезоне
            tk.Label(flower_frame, text=f"Цвет: {data['цвет']} | Сезон: {', '.join(data['сезон'])}", 
                    font=self.font_label, bg="#FFFFFF", fg="#8B7355").pack(anchor='w', padx=15, pady=2)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Кнопка закрытия
        close_btn = tk.Button(meaning_window, text="Закрыть", command=meaning_window.destroy,
                             bg=self.button_color, fg="white", font=self.font_text,
                             padx=20, pady=5, cursor="hand2")
        close_btn.pack(pady=10)
    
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
        self.result_text.insert(tk.END, "-" * 40 + "\n\n")
        
        seasonal_flowers = []
        for flower, data in self.flowers_data.items():
            if season_to_show in data["сезон"]:
                seasonal_flowers.append((flower, data))
        
        if seasonal_flowers:
            self.result_text.insert(tk.END, f"Цветы, которые цветут в {season_to_show}:\n\n")
            
            for flower, data in seasonal_flowers:
                self.result_text.insert(tk.END, f"• {flower}\n")
                self.result_text.insert(tk.END, f"  Значение: {data['значение']}\n")
                self.result_text.insert(tk.END, f"  Цвет: {data['цвет']}\n")
                self.result_text.insert(tk.END, f"  Сезоны: {', '.join(data['сезон'])}\n\n")
            
            self.result_text.insert(tk.END, "Советы:\n")
            self.result_text.insert(tk.END, "  • Сезонные цветы дольше сохраняют свежесть\n")
            self.result_text.insert(tk.END, "  • Они более доступны по цене\n")
        else:
            self.result_text.insert(tk.END, f"К сожалению, нет данных о цветах, цветущих в {season_to_show}.\n")

if __name__ == "__main__":
    root = tk.Tk()
    app = FlowerBouquetApp(root)
    root.mainloop()