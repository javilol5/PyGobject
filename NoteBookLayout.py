import sys
import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Adw

class FiestraPrincipal(Gtk.ApplicationWindow):
    def __init__ (self, *args, **kargs):
        super().__init__(*args, **kargs)

        self.set_title("NoteBook Layout")
        self.set_default_size(400, 100)

        notebook = Gtk.Notebook()

        paxina1 = Gtk.Box()
        paxina1.append(Gtk.Label(label="Paxina por defecto"))
        notebook.append_page(paxina1, Gtk.Label(label="Titulo solapa"))

        paxina2 = Gtk.Box()
        paxina2.append(Gtk.Label(label="Paxina con imaxe como titulo"))
        notebook.append_page(paxina2, Gtk.Image.new_from_icon_name("help-about"))

        self.set_child(notebook)


class MinhaAplicacion(Gtk.Application):
    def __init__(self, *args, **kargs):
        super().__init__(*args, **kargs)
        self.connect ('activate', self.on_activate)

    def on_activate(self, app):
        self.fiestra = FiestraPrincipal(application=app)
        self.fiestra.present()

if __name__ == "__main__":
    app = MinhaAplicacion()
    app.run(sys.argv)