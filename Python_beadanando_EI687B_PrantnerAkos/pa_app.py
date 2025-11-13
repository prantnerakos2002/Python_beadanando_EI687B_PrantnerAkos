import tkinter as tk
from tkinter import ttk, messagebox
from pa_models import PASeries
from pa_storage import (
    pa_load_series, pa_save_series,
    pa_load_ratings, pa_save_ratings,
    pa_top10_load, pa_top10_save,
    pa_top10c_load, pa_top10c_save
)

class PAApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sorozat Katalógus")
        self.series = [PASeries(**x) for x in pa_load_series()]
        self.ratings = pa_load_ratings()
        self.top10 = pa_top10_load()
        self.top10c = pa_top10c_load()


        self.sort_field = "title"
        self.sort_reverse = False

        self.build_ui()
        self.refresh_list()

    def build_ui(self):
        self.nb = ttk.Notebook(self.root)
        self.nb.pack(fill=tk.BOTH, expand=True)

        self.tab_main = ttk.Frame(self.nb, padding=10)
        self.nb.add(self.tab_main, text="Katalógus")

        top = ttk.Frame(self.tab_main); top.pack(fill=tk.X)
        self.query_var = tk.StringVar()
        ttk.Entry(top, textvariable=self.query_var).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(top, text="Keresés", command=self.on_search).pack(side=tk.LEFT, padx=5)

        self.build_sort_controls()

        mid = ttk.Frame(self.tab_main); mid.pack(fill=tk.BOTH, expand=True, pady=10)

        self.listbox = tk.Listbox(mid, height=20)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.listbox.bind("<<ListboxSelect>>", self.on_select)
        sb = ttk.Scrollbar(mid, orient=tk.VERTICAL, command=self.listbox.yview)
        sb.pack(side=tk.LEFT, fill=tk.Y); self.listbox.configure(yscrollcommand=sb.set)

        right = ttk.Frame(mid, width=320); right.pack(side=tk.LEFT, fill=tk.Y, padx=10)
        self.title_var = tk.StringVar(); self.year_var = tk.StringVar()
        self.genre_var = tk.StringVar(); self.rating_var = tk.StringVar(); self.seasons_var = tk.StringVar()
        ttk.Label(right, text="Sorozat címe: ").pack(anchor="w"); ttk.Entry(right, textvariable=self.title_var).pack(fill=tk.X)
        ttk.Label(right, text="Megejenés éve: ").pack(anchor="w", pady=(6,0)); ttk.Entry(right, textvariable=self.year_var).pack(fill=tk.X)
        ttk.Label(right, text="Jellemző műfaj(ok): ").pack(anchor="w", pady=(6,0)); ttk.Entry(right, textvariable=self.genre_var).pack(fill=tk.X)
        ttk.Label(right, text="IMDb értékelése: ").pack(anchor="w", pady=(6,0)); ttk.Entry(right, textvariable=self.rating_var).pack(fill=tk.X)
        ttk.Label(right, text="Évadainak száma: ").pack(anchor="w", pady=(6,0)); ttk.Entry(right, textvariable=self.seasons_var).pack(fill=tk.X)

        btns = ttk.Frame(right); btns.pack(fill=tk.X, pady=10)
        ttk.Button(btns, text="Új", command=self.on_new).pack(side=tk.LEFT, expand=True, fill=tk.X)
        ttk.Button(btns, text="Mentés", command=self.on_save).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)
        ttk.Button(btns, text="Törlés", command=self.on_delete).pack(side=tk.LEFT, expand=True, fill=tk.X)

        bottom = ttk.Frame(self.tab_main); bottom.pack(fill=tk.X, pady=(6,0))
        ttk.Button(bottom, text="Kilépés", command=self.root.destroy).pack(side=tk.RIGHT)
        self.root.bind("<Return>", lambda e: self.on_save())


        self.tab_rate = ttk.Frame(self.nb, padding=10)
        self.nb.add(self.tab_rate, text="Egyéni értékelés")
        rate_top = ttk.Frame(self.tab_rate); rate_top.pack(fill=tk.X)
        ttk.Label(rate_top, text="Sorozat").pack(anchor="w")
        self.rate_title = tk.StringVar()
        self.cb_titles = ttk.Combobox(rate_top, textvariable=self.rate_title, state="readonly")
        self.cb_titles.pack(fill=tk.X); self.cb_titles.bind("<<ComboboxSelected>>", self.on_rate_select)
        stars = ttk.Frame(self.tab_rate); stars.pack(fill=tk.X, pady=8)
        ttk.Label(stars, text="Pontszám (1-10)").pack(anchor="w")
        self.rate_score = tk.IntVar(value=0)
        self.scale = ttk.Scale(stars, from_=1, to=10, orient="horizontal",
                               command=lambda v: self.on_score_change(int(float(v))))
        self.scale.pack(fill=tk.X)
        self.lbl_score = ttk.Label(stars, text="0"); self.lbl_score.pack(anchor="e")
        ttk.Label(self.tab_rate, text="Megjegyzés").pack(anchor="w")
        self.rate_notes = tk.Text(self.tab_rate, height=8); self.rate_notes.pack(fill=tk.BOTH, expand=True)
        rate_btns = ttk.Frame(self.tab_rate); rate_btns.pack(fill=tk.X, pady=8)
        ttk.Button(rate_btns, text="Értékelés mentése", command=self.on_rate_save).pack(side=tk.LEFT)


        self.tab_top = ttk.Frame(self.nb, padding=10)
        self.nb.add(self.tab_top, text="Kedvenc sorozataim")
        ttk.Label(self.tab_top, text="Kedvenc sorozataim sorrendben (1 → 10):").pack(anchor="w")
        self.top_frame = ttk.Frame(self.tab_top); self.top_frame.pack(fill=tk.X, pady=8)
        self.top_vars, self.top_combos = [], []
        for i in range(10):
            row = ttk.Frame(self.top_frame); row.pack(fill=tk.X, pady=2)
            ttk.Label(row, text=f"{i+1}.").pack(side=tk.LEFT, padx=(0,6))
            var = tk.StringVar(); cb = ttk.Combobox(row, textvariable=var, state="readonly")
            cb.pack(side=tk.LEFT, fill=tk.X, expand=True)
            self.top_vars.append(var); self.top_combos.append(cb)
        tbtns = ttk.Frame(self.tab_top); tbtns.pack(fill=tk.X, pady=8)
        ttk.Button(tbtns, text="Mentés", command=self.on_top10_save).pack(side=tk.LEFT)
        self.lbl_top_status = ttk.Label(self.tab_top, text=""); self.lbl_top_status.pack(anchor="w", pady=(2,0))

        self.tab_topc = ttk.Frame(self.nb, padding=10)
        self.nb.add(self.tab_topc, text="Kedvenc karaktereim")
        ttk.Label(self.tab_topc, text="Kedvenc karaktereim sorrendben (Név + Sorozat + szerep/megj.).").pack(anchor="w")

        self.topc_frame = ttk.Frame(self.tab_topc); self.topc_frame.pack(fill=tk.X, pady=8)
        self.topc_name_vars, self.topc_title_vars, self.topc_role_vars = [], [], []
        self.topc_title_combos = []
        for i in range(10):
            row = ttk.Frame(self.topc_frame); row.pack(fill=tk.X, pady=2)
            ttk.Label(row, text=f"{i+1}.").pack(side=tk.LEFT, padx=(0,6))
            name_var = tk.StringVar()
            ttk.Entry(row, textvariable=name_var, width=28).pack(side=tk.LEFT, padx=(0,6))

            title_var = tk.StringVar()
            cb = ttk.Combobox(row, textvariable=title_var, state="readonly", width=32)
            cb.pack(side=tk.LEFT, padx=(0,6))

            role_var = tk.StringVar()
            ttk.Entry(row, textvariable=role_var, width=24).pack(side=tk.LEFT)
            self.topc_name_vars.append(name_var)
            self.topc_title_vars.append(title_var)
            self.topc_role_vars.append(role_var)
            self.topc_title_combos.append(cb)

        cbtns = ttk.Frame(self.tab_topc); cbtns.pack(fill=tk.X, pady=8)
        ttk.Button(cbtns, text="Mentés", command=self.on_top10c_save).pack(side=tk.LEFT)
        self.lbl_topc_status = ttk.Label(self.tab_topc, text=""); self.lbl_topc_status.pack(anchor="w", pady=(2,0))


        self.refresh_titles_combobox()
        self.on_top10_load_into_ui()
        self.on_top10c_load_into_ui()


    def build_sort_controls(self):
        bar = ttk.Frame(self.tab_main)
        bar.pack(fill=tk.X, pady=(6, 2))
        ttk.Label(bar, text="Rendezés: ").pack(side=tk.LEFT)
        ttk.Button(bar, text="Cím", command=lambda: self.sort_by("title")).pack(side=tk.LEFT, padx=2)
        ttk.Button(bar, text="Év", command=lambda: self.sort_by("year")).pack(side=tk.LEFT, padx=2)
        ttk.Button(bar, text="IMDb értékelés", command=lambda: self.sort_by("imdb_rating")).pack(side=tk.LEFT, padx=2)
        ttk.Button(bar, text="Évadok", command=lambda: self.sort_by("seasons")).pack(side=tk.LEFT, padx=2)

    def _sort_key(self, s, field):
        val = getattr(s, field)
        if val is None:
            return (1, "")
        if isinstance(val, str):
            return (0, val.lower())
        return (0, val)

    def sort_by(self, field):
        if self.sort_field == field:
            self.sort_reverse = not self.sort_reverse
        else:
            self.sort_field = field
            self.sort_reverse = False
        self.series.sort(key=lambda x: self._sort_key(x, field), reverse=self.sort_reverse)
        self.refresh_list()


    def refresh_titles_combobox(self):
        titles = [s.title for s in self.series]

        self.cb_titles["values"] = titles
        if titles and not self.rate_title.get():
            self.cb_titles.current(0); self.on_rate_select()

        for cb in self.top_combos:
            cb["values"] = [""] + titles

        for cb in self.topc_title_combos:
            cb["values"] = [""] + titles

    def refresh_list(self, items=None):
        self.listbox.delete(0, tk.END)
        self.view_items = items if items is not None else self.series
        for s in self.view_items:
            self.listbox.insert(tk.END, s.pa_key())
        self.refresh_titles_combobox()


    def on_select(self, e=None):
        sel = self.listbox.curselection()
        if not sel: return
        s = self.view_items[sel[0]]
        self.title_var.set(s.title)
        self.year_var.set("" if s.year is None else str(s.year))
        self.genre_var.set("" if s.genre is None else s.genre)
        self.rating_var.set("" if s.imdb_rating is None else str(s.imdb_rating))
        self.seasons_var.set("" if s.seasons is None else str(s.seasons))

    def on_new(self):
        for v in (self.title_var, self.year_var, self.genre_var, self.rating_var, self.seasons_var):
            v.set("")
        self.listbox.selection_clear(0, tk.END)

    def on_save(self):
        title = self.title_var.get().strip()
        year = self.year_var.get().strip()
        genre = self.genre_var.get().strip()
        rating = self.rating_var.get().strip()
        seasons = self.seasons_var.get().strip()
        try:
            year = int(year) if year else None
            rating = float(rating) if rating else None
            seasons = int(seasons) if seasons else None
        except Exception:
            messagebox.showerror("Hiba", "Érvénytelen számmező"); return
        sel = self.listbox.curselection()
        if sel:
            idx = self.series.index(self.view_items[sel[0]])
            self.series[idx] = PASeries(title, year, genre, rating, self.series[idx].imdb_id, seasons)
        else:
            self.series.append(PASeries(title, year, genre, rating, None, seasons))
        pa_save_series([s.__dict__ for s in self.series])

        self.series.sort(key=lambda x: self._sort_key(x, self.sort_field), reverse=self.sort_reverse)
        self.refresh_list()

    def on_delete(self):
        sel = self.listbox.curselection()
        if not sel: return
        if not messagebox.askyesno("Megerősítés", "Biztosan törlöd?"): return
        item = self.view_items[sel[0]]
        idx = self.series.index(item)
        del self.series[idx]
        pa_save_series([s.__dict__ for s in self.series])
        self.on_new(); self.refresh_list()

    def on_search(self):
        q = self.query_var.get().lower().strip()
        if not q:

            self.series.sort(key=lambda x: self._sort_key(x, self.sort_field), reverse=self.sort_reverse)
            self.refresh_list();
            return
        res = [s for s in self.series if q in s.title.lower() or (s.genre and q in s.genre.lower())]

        res = sorted(res, key=lambda x: self._sort_key(x, self.sort_field), reverse=self.sort_reverse)
        self.refresh_list(res)


    def on_rate_select(self, e=None):
        title = self.rate_title.get() or (self.cb_titles["values"][0] if self.cb_titles["values"] else "")
        r = self.ratings.get(title, {"score": 0, "notes": ""})
        self.rate_score.set(r.get("score", 0)); self.scale.set(r.get("score", 0))
        self.lbl_score.config(text=str(r.get("score", 0)))
        self.rate_notes.delete("1.0", tk.END); self.rate_notes.insert("1.0", r.get("notes", ""))

    def on_score_change(self, v):
        self.rate_score.set(v); self.lbl_score.config(text=str(v))

    def on_rate_save(self):
        title = self.rate_title.get() or (self.cb_titles["values"][0] if self.cb_titles["values"] else "")
        if not title: messagebox.showinfo("Info", "Nincs kiválasztott sorozat"); return
        self.ratings[title] = {"score": int(self.rate_score.get()), "notes": self.rate_notes.get("1.0", tk.END).strip()}
        pa_save_ratings(self.ratings); messagebox.showinfo("OK", "Értékelés elmentve")


    def on_top10_load_into_ui(self):
        titles = [s.title for s in self.series]
        items = list(self.top10.get("series", [None]*10))[:10]; items += [None]*(10-len(items))
        for cb, var, val in zip(self.top_combos, self.top_vars, items):
            var.set(val if val in titles else "")

    def on_top10_save(self):
        values = [v.get().strip() or None for v in self.top_vars]
        clean = [x for x in values if x]
        if len(clean) != len(set(clean)):
            if not messagebox.askyesno("Figyelem", "Vannak duplikált címek. Így is mented?"): return
        self.top10 = {"series": values}
        pa_top10_save(self.top10)
        self.lbl_top_status.config(text="Elmentve.")


    def on_top10c_load_into_ui(self):
        titles = [s.title for s in self.series]
        items = list(self.top10c.get("characters", []))[:10]
        while len(items) < 10:
            items.append({"name": "", "title": "", "role": ""})
        for i in range(10):
            item = items[i]
            self.topc_name_vars[i].set(item.get("name",""))
            self.topc_title_vars[i].set(item.get("title") if item.get("title") in titles else "")
            self.topc_role_vars[i].set(item.get("role",""))

    def on_top10c_save(self):
        rows = []
        for i in range(10):
            name = self.topc_name_vars[i].get().strip()
            title = self.topc_title_vars[i].get().strip()
            role = self.topc_role_vars[i].get().strip()
            rows.append({"name": name, "title": title, "role": role})
        self.top10c = {"characters": rows}
        pa_top10c_save(self.top10c)
        self.lbl_topc_status.config(text="Elmentve.")

def main():
    root = tk.Tk()
    app = PAApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
