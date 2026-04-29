import tkinter as tk
from tkinter import ttk, messagebox
import json

class MovieLibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Movie Library")
        self.movies = []
        self.load_from_json()

        # Поля ввода
        tk.Label(root, text="Название:").grid(row=0, column=0)
        self.title_entry = tk.Entry(root)
        self.title_entry.grid(row=0, column=1)

        tk.Label(root, text="Жанр:").grid(row=1, column=0)
        self.genre_entry = tk.Entry(root)
        self.genre_entry.grid(row=1, column=1)

        tk.Label(root, text="Год:").grid(row=2, column=0)
        self.year_entry = tk.Entry(root)
        self.year_entry.grid(row=2, column=1)

        tk.Label(root, text="Рейтинг:").grid(row=3, column=0)
        self.rating_entry = tk.Entry(root)
        self.rating_entry.grid(row=3, column=1)

        # Кнопки
        tk.Button(root, text="Добавить фильм", command=self.add_movie).grid(row=4, column=0, columnspan=2)

        # Таблица
        self.tree = ttk.Treeview(root, columns=("title", "genre", "year", "rating"), show='headings')
        self.tree.heading("title", text="Название")
        self.tree.heading("genre", text="Жанр")
        self.tree.heading("year", text="Год")
        self.tree.heading("rating", text="Рейтинг")
        self.tree.grid(row=5, column=0, columnspan=2)

        # Фильтрация
        self.filter_genre = tk.StringVar()
        ttk.Combobox(root, textvariable=self.filter_genre, values=self.get_unique_genres()).grid(row=6, column=0)

        self.filter_year = tk.Entry(root)
        self.filter_year.grid(row=6, column=1)

        tk.Button(root, text="Фильтровать", command=self.apply_filter).grid(row=7, column=0, columnspan=2)

    def add_movie(self):
        title = self.title_entry.get()
        genre = self.genre_entry.get()
        year = self.year_entry.get()
        rating = self.rating_entry.get()

        if not title or not genre or not year or not rating:
            messagebox.showerror("Ошибка", "Все поля обязательны!")
            return

        try:
            year = int(year)
            rating = float(rating)
            if not (0 <= rating <= 10):
                raise ValueError
        except ValueError:
            messagebox.showerror("Ошибка", "Год — целое число, рейтинг — от 0 до 10.")
            return

        movie = {"title": title, "genre": genre, "year": year, "rating": rating}
        self.movies.append(movie)
        self.update_table()
        self.save_to_json()

    def update_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for movie in self.movies:
            self.tree.insert("", "end", values=(movie["title"], movie["genre"], movie["year"], movie["rating"]))

    def get_unique_genres(self):
        return sorted(set(movie["genre"] for movie in self.movies))

    def apply_filter(self):
        genre = self.filter_genre.get()
        year_text = self.filter_year.get()

        filtered = self.movies

        if genre:
            filtered = [m for m in filtered if m["genre"] == genre]

        if year_text:
            try:
                year = int(year_text)
                filtered = [m for m in filtered if m["year"] == year]
            except ValueError:
                messagebox.showerror("Ошибка", "Год должен быть числом.")
                return

        for i in self.tree.get_children():
            self.tree.delete(i)
        for movie in filtered:
            self.tree.insert("", "end", values=(movie["title"], movie["genre"], movie["year"], movie["rating"]))

    def save_to_json(self):
        with open("movies.json", "w", encoding="utf-8") as f:
            json.dump(self.movies, f, ensure_ascii=False, indent=4)

    def load_from_json(self):
        try:
            with open("movies.json", "r", encoding="utf-8") as f:
                self.movies = json.load(f)
                self.update_table()
                return True
        except FileNotFoundError:
            return False

if __name__ == "__main__":
    root = tk.Tk()
    app = MovieLibraryApp(root)
    root.mainloop()