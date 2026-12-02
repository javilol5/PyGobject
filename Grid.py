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
        self.sclEscala.set_sensitive(False)
        self.sclEscala.set_range(1,4)
        self.sclEscala.add_mark(1,Gtk.PositionType.TOP)
        self.sclEscala.add_mark(2,Gtk.PositionType.TOP)
        self.sclEscala.add_mark(3,Gtk.PositionType.TOP)
        self.sclEscala.add_mark(4,Gtk.PositionType.TOP)
        self.sclEscala.set_size_request(100,10)
        self.sclEscala.set_increments(1,4)
        self.sclEscala.connect("change-value", self.on_sclEscala_change_value)

        self.cmbValores = Gtk.ComboBoxText()
        self.cmbValores.set_sensitive(False)
        self.cmbValores.append_text("1")
        self.cmbValores.append_text("2")
        self.cmbValores.append_text("3")
        self.cmbValores.append_text("4")
        self.cmbValores.connect("changed", self.on_cmbValores_change)
        self.lbrBarra = Gtk.LevelBar()

        self.chkEscala = Gtk.CheckButton(label="Activado")
        self.chkEscala.connect("toggled", self.on_chkEscala)

        self.chkCombo = Gtk.CheckButton(label="Activado")
        self.chkCombo.connect("toggled", self.on_chkCombo)

        self.caixaBox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)

        self.rbtUn = Gtk.CheckButton(label = "Un")
        self.rbtDous = Gtk.CheckButton(label = "Dous")
        self.rbtDous.set_group(self.rbtUn)
        self.rbtTres = Gtk.CheckButton(label = "Tres")
        self.rbtTres.set_group(self.rbtUn)
        self.rbtCatro = Gtk.CheckButton(label = "Catre")
        self.rbtCatro.set_group(self.rbtUn)
        self.rbtUn.connect("toggled", self.on_radioButton, 1)
        self.rbtDous.connect("toggled", self.on_radioButton, 2)
        self.rbtTres.connect("toggled", self.on_radioButton, 3)
        self.rbtCatro.connect("toggled", self.on_radioButton, 4)

        self.caixaBox.append(self.rbtUn)
        self.caixaBox.append(self.rbtDous)
        self.caixaBox.append(self.rbtTres)
        self.caixaBox.append(self.rbtCatro)


        maia = Gtk.Grid()

        maia.attach(self.sclEscala,1,1,1,1)
        maia.attach_next_to(self.chkEscala,self.sclEscala, Gtk.PositionType.RIGHT, 1, 1)
        maia.attach_next_to(self.caixaBox, self.chkEscala, Gtk.PositionType.RIGHT, 1, 3)
        maia.attach_next_to(self.cmbValores,self.sclEscala, Gtk.PositionType.BOTTOM, 1, 1)
        maia.attach_next_to(self.chkCombo,self.cmbValores, Gtk.PositionType.RIGHT, 1, 1)
        maia.attach_next_to(self.lbrBarra,self.cmbValores, Gtk.PositionType.BOTTOM, 1, 1)


        self.set_child(maia)

    def on_chkEscala(self, app):
        self.sclEscala.set_sensitive(self.chkEscala.get_active())

    def on_chkCombo(self, app):
        self.cmbValores.set_sensitive(self.chkCombo.get_active())

    def on_cmbValores_change(self, app):
        match self.cmbValores.get_active_text():
            case "1":
                self.rbtUn.set_active(True)
            case "2":
                self.rbtDous.set_active(True)
            case "3":
                self.rbtTres.set_active(True)
            case "4":
                self.rbtCatro.set_active(True)

    def on_radioButton(self, app, numero):
        self.cmbValores.set_active(numero - 1)

    def on_sclEscala_change_value(self, app ):
        print(self.sclEscala.get_value)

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