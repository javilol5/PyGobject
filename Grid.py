import sys
import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Adw

class FiestraPrincipal(Gtk.ApplicationWindow):
    def __init__ (self, *args, **kargs):
        super().__init__(*args, **kargs)

        self.set_title("Exemplo Gtk.Grid")
        self.set_default_size(400, 100)



        self.sclEscala = Gtk.Scale()
        self.sclEscala.set_range(1,4)
        self.sclEscala.set_size_request(100,10)

        self.cmbValores = Gtk.ComboBox()
        self.lbrBarra = Gtk.LevelBar()

        self.chkEscala = Gtk.CheckButton(label = "Activado")
        self.chkCombo = Gtk.CheckButton(label = "Activado")

        caixaBox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)

        self.rbtUn = Gtk.CheckButton(label = "Un")
        self.rbtDous = Gtk.CheckButton(label = "Dous")
        self.rbtDous.set_group(self.rbtUn)
        self.rbtTres = Gtk.CheckButton(label = "Tres")
        self.rbtTres.set_group(self.rbtUn)
        self.rbtCatro = Gtk.CheckButton(label = "Catre")
        self.rbtCatro.set_group(self.rbtUn)

        caixaBox.append(self.rbtUn)
        caixaBox.append(self.rbtDous)
        caixaBox.append(self.rbtTres)
        caixaBox.append(self.rbtCatro)


        maia = Gtk.Grid()

        maia.attach(self.sclEscala,1,1,1,1)
        maia.attach_next_to(self.chkEscala,self.sclEscala, Gtk.PositionType.RIGHT, 1, 1)
        maia.attach_next_to(caixaBox, self.chkEscala, Gtk.PositionType.RIGHT, 1, 3)
        maia.attach_next_to(self.cmbValores,self.sclEscala, Gtk.PositionType.BOTTOM, 1, 1)
        maia.attach_next_to(self.chkCombo,self.cmbValores, Gtk.PositionType.RIGHT, 1, 1)
        maia.attach_next_to(self.lbrBarra,self.cmbValores, Gtk.PositionType.BOTTOM, 1, 1)


        self.set_child(maia)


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