from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import re
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


NON_VEG_KEYWORDS = [
    "chicken", "egg", "fish", "mutton", "prawn", "biryani",
    "kabab", "kebab", "non-veg", "non veg"
]
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday",
            "Friday", "Saturday", "Sunday"]


class SwiggySalesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ZaBir | Swiggy Sales Analysis")
        self.root.geometry("1250x820")
        self.root.minsize(900, 600)
        self.df = None
        self.file_path = None

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("Header.TLabel", font=("Segoe UI", 19, "bold"))
        style.configure("KPIValue.TLabel", font=("Segoe UI", 16, "bold"))
        style.configure("KPITitle.TLabel", font=("Segoe UI", 10))
        style.configure("Treeview", rowheight=25)

        header = ttk.Frame(root, padding=(18, 14))
        header.pack(fill="x")
        ttk.Label(header, text="ZaBir | Swiggy Sales Analysis",
                  style="Header.TLabel").pack(side="left")
        ttk.Button(header, text="Load File", command=self.load_file).pack(side="right")
        ttk.Button(header, text="Refresh Analysis", command=self.refresh).pack(
            side="right", padx=8)

        self.status = ttk.Label(root, text="Load your Swiggy Excel or CSV dataset to begin.",
                                padding=(18, 0))
        self.status.pack(fill="x")

        self.kpi_frame = ttk.Frame(root, padding=(14, 12))
        self.kpi_frame.pack(fill="x")

        self.tabs = ttk.Notebook(root)
        self.tabs.pack(fill="both", expand=True, padx=14, pady=(0, 14))

        self.dashboard_tab = ttk.Frame(self.tabs, padding=8)
        self.month_tab = ttk.Frame(self.tabs, padding=8)
        self.day_tab = ttk.Frame(self.tabs, padding=8)
        self.food_tab = ttk.Frame(self.tabs, padding=8)
        self.state_tab = ttk.Frame(self.tabs, padding=8)
        self.city_tab = ttk.Frame(self.tabs, padding=8)
        self.quarter_tab = ttk.Frame(self.tabs, padding=8)
        self.data_tab = ttk.Frame(self.tabs, padding=8)

        for frame, name in [
            (self.dashboard_tab, "Overview"), (self.month_tab, "Monthly Sales"),
            (self.day_tab, "Daily Sales"), (self.food_tab, "Veg vs Non-Veg"),
            (self.state_tab, "Sales by State"), (self.city_tab, "Top Cities"),
            (self.quarter_tab, "Quarterly Summary"), (self.data_tab, "Data Preview")
        ]:
            self.tabs.add(frame, text=name)

        self.canvases = {}
        self.make_chart_area("overview", self.dashboard_tab)
        self.make_chart_area("monthly", self.month_tab)
        self.make_chart_area("daily", self.day_tab)
        self.make_chart_area("food", self.food_tab)
        self.make_chart_area("state", self.state_tab)
        self.make_chart_area("city", self.city_tab)

        self.quarter_tree = self.make_tree(self.quarter_tab)
        self.data_tree = self.make_tree(self.data_tab)

        if len(__import__("sys").argv) > 1:
            candidate = Path(__import__("sys").argv[1])
            if candidate.exists():
                self.load_path(str(candidate))

    def make_chart_area(self, key, parent):
        fig = Figure(figsize=(9, 5.2), dpi=100, constrained_layout=True)
        ax = fig.add_subplot(111)
        canvas = FigureCanvasTkAgg(fig, master=parent)
        canvas.get_tk_widget().pack(fill="both", expand=True)
        self.canvases[key] = (fig, ax, canvas)

    def make_tree(self, parent):
        wrapper = ttk.Frame(parent)
        wrapper.pack(fill="both", expand=True)
        tree = ttk.Treeview(wrapper, show="headings")
        yscroll = ttk.Scrollbar(wrapper, orient="vertical", command=tree.yview)
        xscroll = ttk.Scrollbar(wrapper, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=yscroll.set, xscrollcommand=xscroll.set)
        wrapper.rowconfigure(0, weight=1)
        wrapper.columnconfigure(0, weight=1)
        tree.grid(row=0, column=0, sticky="nsew")
        yscroll.grid(row=0, column=1, sticky="ns")
        xscroll.grid(row=1, column=0, sticky="ew")
        return tree

    def load_file(self):
        filename = filedialog.askopenfilename(
            title="Select Swiggy dataset",
            filetypes=[("Excel and CSV files", "*.xlsx *.xls *.csv"),
                       ("All files", "*.*")]
        )
        if filename:
            self.load_path(filename)

    def load_path(self, filename):
        try:
            suffix = Path(filename).suffix.lower()
            if suffix == ".csv":
                data = pd.read_csv(filename)
            elif suffix in (".xlsx", ".xls"):
                data = pd.read_excel(filename)
            else:
                raise ValueError("Please select an .xlsx, .xls, or .csv file.")

            data.columns = [str(c).strip() for c in data.columns]
            required = ["Price (INR)", "Rating", "Rating Count",
                        "Order Date", "Dish Name", "State", "City"]
            missing = [c for c in required if c not in data.columns]
            if missing:
                raise ValueError("Missing required column(s): " + ", ".join(missing))

            data["Price (INR)"] = pd.to_numeric(data["Price (INR)"], errors="coerce")
            data["Rating"] = pd.to_numeric(data["Rating"], errors="coerce")
            data["Rating Count"] = pd.to_numeric(data["Rating Count"], errors="coerce")
            data["Order Date"] = pd.to_datetime(data["Order Date"], errors="coerce")
            data = data.dropna(subset=["Price (INR)"])
            if data.empty:
                raise ValueError("No usable rows found. Check the Price (INR) column.")

            data["YearMonth"] = data["Order Date"].dt.to_period("M").astype(str)
            data["DayName"] = data["Order Date"].dt.day_name()
            pattern = "|".join(re.escape(word) for word in NON_VEG_KEYWORDS)
            data["Food Category"] = np.where(
                data["Dish Name"].fillna("").astype(str).str.lower().str.contains(pattern),
                "Non-Veg", "Veg"
            )
            data["Quarter"] = data["Order Date"].dt.to_period("Q").astype(str)
            self.df = data
            self.file_path = filename
            self.refresh()
            self.status.config(text=f"Loaded: {filename}  |  {len(data):,} rows")
        except Exception as exc:
            messagebox.showerror("Could not load dataset", str(exc))

    def refresh(self):
        if self.df is None:
            messagebox.showinfo("No dataset", "Click Load File and choose your Swiggy dataset first.")
            return
        df = self.df
        total_sales = df["Price (INR)"].sum()
        avg_rating = df["Rating"].mean()
        avg_order = df["Price (INR)"].mean()
        rating_count = df["Rating Count"].sum()
        total_orders = df["Order Date"].count()

        for child in self.kpi_frame.winfo_children():
            child.destroy()
        kpis = [
            ("TOTAL SALES", f"₹{total_sales:,.2f}"),
            ("AVERAGE RATING", f"{avg_rating:.2f}" if pd.notna(avg_rating) else "N/A"),
            ("AVERAGE ORDER VALUE", f"₹{avg_order:,.2f}"),
            ("RATING COUNT", f"{rating_count:,.0f}" if pd.notna(rating_count) else "0"),
            ("TOTAL ORDERS", f"{total_orders:,}"),
        ]
        for i, (label, value) in enumerate(kpis):
            card = ttk.LabelFrame(self.kpi_frame, text=label, padding=(12, 9))
            card.grid(row=0, column=i, sticky="nsew", padx=4)
            ttk.Label(card, text=value, style="KPIValue.TLabel").pack()
            self.kpi_frame.columnconfigure(i, weight=1)

        self.draw_overview()
        self.draw_monthly()
        self.draw_daily()
        self.draw_food()
        self.draw_state()
        self.draw_city()
        self.fill_quarter_table()
        self.fill_data_table()

    def reset_ax(self, key, title, xlabel=None, ylabel=None):
        fig, ax, canvas = self.canvases[key]
        ax.clear()
        ax.set_title(title, fontsize=13, fontweight="bold")
        if xlabel:
            ax.set_xlabel(xlabel)
        if ylabel:
            ax.set_ylabel(ylabel)
        return ax, canvas

    def draw_overview(self):
        ax, canvas = self.reset_ax("overview", "Swiggy Sales Analysis Overview")
        df = self.df
        monthly = df.groupby("YearMonth")["Price (INR)"].sum().sort_index()
        if not monthly.empty:
            ax.plot(monthly.index, monthly.values, marker="o")
            ax.set_xlabel("Month")
            ax.set_ylabel("Revenue (INR)")
            ax.tick_params(axis="x", rotation=40)
            ax.grid(True, alpha=0.25)
        canvas.draw_idle()

    def draw_monthly(self):
        ax, canvas = self.reset_ax("monthly", "Monthly Revenue Trend",
                                   "Month", "Revenue (INR)")
        monthly = self.df.groupby("YearMonth")["Price (INR)"].sum().sort_index()
        ax.plot(monthly.index, monthly.values, marker="o")
        ax.tick_params(axis="x", rotation=45)
        ax.grid(True, alpha=0.25)
        canvas.draw_idle()

    def draw_daily(self):
        ax, canvas = self.reset_ax("daily", "Daily Revenue Trend (Monday–Sunday)",
                                   "Day", "Revenue (INR)")
        daily = self.df.groupby("DayName")["Price (INR)"].sum().reindex(WEEKDAYS)
        ax.bar(daily.index, daily.fillna(0).values)
        ax.tick_params(axis="x", rotation=30)
        canvas.draw_idle()

    def draw_food(self):
        ax, canvas = self.reset_ax("food", "Revenue Contribution: Veg vs Non-Veg")
        food = self.df.groupby("Food Category")["Price (INR)"].sum()
        if food.sum() > 0:
            ax.pie(food.values, labels=food.index, autopct="%1.1f%%",
                   startangle=90, wedgeprops={"width": 0.48})
            ax.axis("equal")
        else:
            ax.text(0.5, 0.5, "No sales data to display", ha="center", va="center")
        canvas.draw_idle()

    def draw_state(self):
        ax, canvas = self.reset_ax("state", "Revenue by State (INR)",
                                   "Revenue (INR)", "State")
        state = self.df.groupby("State")["Price (INR)"].sum().sort_values()
        if len(state) > 30:
            state = state.tail(30)
        ax.barh(state.index.astype(str), state.values)
        canvas.draw_idle()

    def draw_city(self):
        ax, canvas = self.reset_ax("city", "Top 5 Cities by Sales (INR)",
                                   "Revenue (INR)", "City")
        cities = self.df.groupby("City")["Price (INR)"].sum().nlargest(5).sort_values()
        ax.barh(cities.index.astype(str), cities.values)
        canvas.draw_idle()

    def fill_tree(self, tree, frame, limit=None):
        tree.delete(*tree.get_children())
        columns = [str(c) for c in frame.columns]
        tree["columns"] = columns
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=max(100, min(220, len(col) * 10)), anchor="w")
        shown = frame.head(limit) if limit else frame
        for row in shown.itertuples(index=False, name=None):
            values = ["" if pd.isna(v) else str(v) for v in row]
            tree.insert("", "end", values=values)

    def fill_quarter_table(self):
        summary = (
            self.df.groupby("Quarter", as_index=False)
            .agg(Total_Sales=("Price (INR)", "sum"),
                 Avg_Rating=("Rating", "mean"),
                 Total_Orders=("Order Date", "count"))
            .sort_values("Quarter")
        )
        summary["Total_Sales"] = summary["Total_Sales"].round(0)
        summary["Avg_Rating"] = summary["Avg_Rating"].round(2)
        self.fill_tree(self.quarter_tree, summary)

    def fill_data_table(self):
        self.fill_tree(self.data_tree, self.df, limit=500)


if __name__ == "__main__":
    root = tk.Tk()
    app = SwiggySalesApp(root)
    root.mainloop()

path = Path("/mnt/data/swiggy_sales_gui.py")
path.write_text(code, encoding="utf-8")
print(f"Created {path} ({len(code.splitlines())} lines)")
