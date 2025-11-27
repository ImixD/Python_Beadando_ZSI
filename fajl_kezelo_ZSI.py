class FajlKezelo_ZSI:
    def mentes_ZSI(self, image_obj, filename):
        try:
            if not filename.endswith(".png"):
                filename += ".png"
            image_obj.save(filename)
            return True
        except:
            return False

    def uj_vaszon_ZSI(self, width, height, bg_color="white"):
        from PIL import Image
        return Image.new("RGB", (width, height), bg_color)