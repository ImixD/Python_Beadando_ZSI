import tkinter as tk
from tkinter import messagebox, filedialog, colorchooser
import fajl_kezelo_ZSI
import rajz_motor_ZSI


class RajzApp:
    def __init__(self, root_window):
        self.root = root_window
        self.root.title("Paint Program - ZSI")
        self.root.geometry("1000x700")

        self.bg_color = "white"
        self.fajl_kezelo = fajl_kezelo_ZSI.FajlKezelo_ZSI()
        self.image = self.fajl_kezelo.uj_vaszon_ZSI(1000, 600, self.bg_color)

        self.setup_ui()

        self.motor = rajz_motor_ZSI.RajzMotor_ZSI(self.canvas, self.image)

    def setup_ui(self):
        top_frame = tk.Frame(self.root, bg="gray")
        top_frame.pack(side=tk.TOP, fill=tk.X)

        colors = ["black", "white", "red", "blue", "green", "yellow", "orange", "purple"]
        for c in colors:
            btn = tk.Button(top_frame, bg=c, width=2, command=lambda col=c: self.change_pen_color(col))
            btn.pack(side=tk.LEFT, padx=2, pady=5)

        tk.Label(top_frame, text="Méret:", bg="gray", fg="white").pack(side=tk.LEFT, padx=5)
        self.scale_size = tk.Scale(top_frame, from_=1, to=30, orient=tk.HORIZONTAL, bg="gray", fg="white")
        self.scale_size.set(5)
        self.scale_size.pack(side=tk.LEFT, padx=5)
        self.scale_size.bind("<ButtonRelease-1>", self.change_size)

        tools_frame = tk.Frame(self.root, bg="lightgray")
        tools_frame.pack(side=tk.TOP, fill=tk.X)

        btn_pen = tk.Button(tools_frame, text="Ceruza", command=lambda: self.set_tool("pen"))
        btn_pen.pack(side=tk.LEFT, padx=5, pady=5)

        btn_eraser = tk.Button(tools_frame, text="Radír", command=lambda: self.set_tool("eraser"))
        btn_eraser.pack(side=tk.LEFT, padx=5, pady=5)

        btn_line = tk.Button(tools_frame, text="Vonal", command=lambda: self.set_tool("line"))
        btn_line.pack(side=tk.LEFT, padx=5, pady=5)

        btn_rect = tk.Button(tools_frame, text="Téglalap", command=lambda: self.set_tool("rect"))
        btn_rect.pack(side=tk.LEFT, padx=5, pady=5)

        btn_oval = tk.Button(tools_frame, text="Kör", command=lambda: self.set_tool("oval"))
        btn_oval.pack(side=tk.LEFT, padx=5, pady=5)

        btn_bg = tk.Button(tools_frame, text="Új Háttér", command=self.change_bg_color, bg="lightblue")
        btn_bg.pack(side=tk.RIGHT, padx=10)

        btn_save = tk.Button(tools_frame, text="Mentés", command=self.save_image, bg="lightgreen")
        btn_save.pack(side=tk.RIGHT, padx=5)

        self.canvas = tk.Canvas(self.root, bg="white", width=1000, height=600)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

    def on_click(self, event):
        self.motor.start_pos_ZSI(event)
        if self.motor.mode in ["pen", "eraser"]:
            self.motor.mozgatas_ZSI(event, self.bg_color)

    def on_drag(self, event):
        self.motor.mozgatas_ZSI(event, self.bg_color)

    def on_release(self, event):
        self.motor.befejezes_ZSI(event, self.bg_color)

    def set_tool(self, mode):
        self.motor.mod_valtas_ZSI(mode)

    def change_pen_color(self, new_color):
        self.motor.szin_valtas_ZSI(new_color)

    def change_size(self, event):
        self.motor.meret_valtas_ZSI(self.scale_size.get())

    def change_bg_color(self):
        color = colorchooser.askcolor(title="Válassz hátteret")[1]
        if color:
            self.bg_color = color
            self.canvas.config(bg=color)
            self.canvas.delete("all")
            self.image = self.fajl_kezelo.uj_vaszon_ZSI(1000, 700, color)
            self.motor = rajz_motor_ZSI.RajzMotor_ZSI(self.canvas, self.image)
            self.motor.szin_valtas_ZSI("black")
            self.motor.mod_valtas_ZSI("pen")

    def save_image(self):
        filename = filedialog.asksaveasfilename(defaultextension=".png")
        if filename:
            success = self.fajl_kezelo.mentes_ZSI(self.image, filename)
            if success:
                messagebox.showinfo("Siker", "Kép elmentve!")
            else:
                messagebox.showerror("Hiba", "Mentés sikertelen!")


if __name__ == '__main__':
    root = tk.Tk()
    app = RajzApp(root)
    root.mainloop()