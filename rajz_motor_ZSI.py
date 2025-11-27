class RajzMotor_ZSI:
    def __init__(self, canvas_widget, image_obj):
        self.canvas = canvas_widget
        self.image = image_obj
        self.draw = None
        self.color = "black"
        self.size = 5
        self.mode = "pen"
        self.start_x = 0
        self.start_y = 0
        self.setup_brush()

    def setup_brush(self):
        from PIL import ImageDraw
        self.draw = ImageDraw.Draw(self.image)

    def mod_valtas_ZSI(self, new_mode):
        self.mode = new_mode

    def start_pos_ZSI(self, event):
        self.start_x = event.x
        self.start_y = event.y

    def mozgatas_ZSI(self, event, bg_color):
        if self.mode == "pen":
            self._szabad_kez_ZSI(event, self.color)
        elif self.mode == "eraser":
            self._szabad_kez_ZSI(event, bg_color)

    def befejezes_ZSI(self, event, bg_color):
        x1, y1 = self.start_x, self.start_y
        x2, y2 = event.x, event.y

        if self.mode == "line":
            self.canvas.create_line(x1, y1, x2, y2, fill=self.color, width=self.size)
            self.draw.line([x1, y1, x2, y2], fill=self.color, width=self.size)

        elif self.mode == "rect":
            self.canvas.create_rectangle(x1, y1, x2, y2, outline=self.color, width=self.size)
            self.draw.rectangle([x1, y1, x2, y2], outline=self.color, width=self.size)

        elif self.mode == "oval":
            self.canvas.create_oval(x1, y1, x2, y2, outline=self.color, width=self.size)
            self.draw.ellipse([x1, y1, x2, y2], outline=self.color, width=self.size)

    def _szabad_kez_ZSI(self, event, draw_color):
        x1, y1 = (event.x - self.size), (event.y - self.size)
        x2, y2 = (event.x + self.size), (event.y + self.size)
        self.canvas.create_oval(x1, y1, x2, y2, fill=draw_color, outline=draw_color)
        self.draw.ellipse([x1, y1, x2, y2], fill=draw_color, outline=draw_color)

    def szin_valtas_ZSI(self, new_color):
        self.color = new_color

    def meret_valtas_ZSI(self, new_size):
        self.size = new_size