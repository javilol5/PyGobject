import sys
import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Adw

class FiestraPrincipal(Gtk.ApplicationWindow):
    def __init__ (self, *args, **kargs):
        super().__init__(*args, **kargs)

        self.set_title("Fiesta Principal")
        self.set_default_size(400, 100)

        caixaV = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)

        self.lblEtiqueta = Gtk.Label(label = "Escribe tu nombre")
        self.txtSaludo = Gtk.Entry()
        self.txtSaludo.connect("activate", self.on_txtSaudo_clicked)


        self.btnSaludo = Gtk.Button(label="Saludos")
        self.btnSaludo.connect("clicked", self.on_btnSaludo_clicked)
        caixaV.append(self.lblEtiqueta)
        caixaV.append(self.txtSaludo)
        caixaV.append(self.btnSaludo)

        self.set_child(caixaV)

    def on_btnSaludo_clicked(self, widget):
        nome = self.txtSaludo.get_text()
        self.lblEtiqueta.set_text("Ola " + nome + "; encantado de conocerte")


    def on_txtSaudo_clicked(self, control, texto):
        self.lblEtiqueta.set_text("Ola " + texto + "; encantado de conocerte")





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