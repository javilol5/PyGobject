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

        caixaV = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)

        pila = Gtk.Stack()
        pila.set_transition_type(Gtk.StackTransitionType.CROSSFADE)
        pila.set_transition_duration(2000)

        paxina1 = Gtk.Box()
        paxina1.append(Gtk.Label(label="Paxina por defecto"))
        pila.add_titled(paxina1, "caixa1", "Caixa con etiqueta")

        paxina2 = Gtk.Box()
        paxina2.append(Gtk.Label(label="Paxina con imaxe como titulo"))
        pila.add_titled(paxina2, "caixa2", "caixa2, case iguao que a anterior")

        selector_pila = Gtk.StackSwitcher()
        selector_pila.set_stack(pila)

        caixaV.append(selector_pila)
        caixaV.append(pila)

        self.set_child(caixaV)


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