import threading
from pathlib import Path

from kivy.app import App
from kivy.clock import Clock
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.label import Label


class CrystalRoseApp(App):
    title = "Crystal Rose"

    def build(self):
        self.root_box = FloatLayout()
        self.status = Label(text="Sedang menggambar mawar...\nMohon tunggu", halign="center", font_size="18sp")
        self.root_box.add_widget(self.status)
        return self.root_box

    def on_start(self):
        path = Path(self.user_data_dir) / "crystal_rose_v1.png"
        if path.exists():
            self.show(path)
        else:
            threading.Thread(target=self.render, args=(path,), daemon=True).start()

    def on_pause(self):
        return True

    def render(self, path):
        try:
            from crystal_rose import HEIGHT, WIDTH, Painter
            temp = path.with_name("tmp_" + path.name)
            Painter(WIDTH, HEIGHT).draw().save(temp)
            temp.replace(path)
            Clock.schedule_once(lambda dt: self.show(path))
        except Exception as error:
            message = f"Gagal menggambar:\n{error!r}"
            Clock.schedule_once(lambda dt: self.fail(message))

    def fail(self, message):
        self.status.text = message
        self.status.text_size = self.root_box.size
        self.status.valign = "middle"

    def show(self, path):
        self.root_box.clear_widgets()
        self.root_box.add_widget(Image(source=str(path), fit_mode="contain"))


if __name__ == "__main__":
    CrystalRoseApp().run()
