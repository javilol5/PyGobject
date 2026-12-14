import sys
from encodings import normalize_encoding

import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Gio, GObject

class Proucto ( GObject.GObject ):
    nome = GObject.Property(type=str)
    categoria = GObject.property(type=str)
    precio = GObject,property(type=float)
    cantidade = GObject.property(type=int)

    def __init__(self, nome, categoria, precio, cantidade):
        super().__init__()
        self.nome = nome
        self.categoria = categoria
        self.precio = precio
        self.cantidade = cantidade




class FiestraPrincipal(Gtk.ApplicationWindow):
    def __init__ (self, *args, **kargs):
        super().__init__(*args, **kargs)

        self.set_title("Exemplo Gtk.ColumnView con modelo")
        self.set_default_size(400, 100)

        caixa = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)

        self.search_entry = Gtk.SearchEntry(placeholder="Filtrar por nombre o categoria")
        caixa.append(self.search_entry)

        #Creacion de modelo

        self.modelo = Gio.ListStore (item_type=Proucto)

        datos = [Proucto("Portatil ThinkPad","Informatica",1537.23,2),
                 Proucto("Raton","Informatica",6.36,23),
                 Proucto("Monitor 32","Informatica",198.12,7),
                 Proucto("Teclado mecanico","Periferico",65.67,3),
                 Proucto("Cadeira ergonomica","Mobiliario",247.99,4),
                 Proucto("Disco ssd 1TB","Almacenamiento",63.15,9),
                 Proucto("Mesa elevable","Mobiliario",320.23,1)]

        for elemento in datos:
            self.modelo.append(elemento)

        self.vista_columna = Gtk.ColumnView()
        self.vista_columna.set_show_column_separators(True)
        self.vista_columna.set_show_row_separators(True)
        self.vista_columna.set_model(self.modelo)

        self._engadir_columna_texto("Produto","nome",expandir =True)
        self._engadir_columna_texto("Categoria","categoria",expandir=True)
        self._engadir_columna_texto("Precio (€)","precio", format("{:.2f} €"),expandir=True)
        self._engadir_columna_texto("Cantidade","cantidade",format("{:d} uds."),expandir=True)

        scroll = Gtk.ScrolledWindow()
        scroll.set_vexpand(True)
        scroll.set_child(self.vista_columna)

        self.set_child(caixa)


    def _engadir_columna_texto(self, titulo, propiedade, expandir=False):
        fabrica = Gtk.SignalListItemFactory()
        fabrica.connect("setup", lambda f, item: item.set_child(Gtk.Label(xalign=0,margin_start=6,margin_end=6)))
        fabrica.connect("bind", lambda f, item: item.get_child().set_text(str(getattr(item.get_item(), propiedade))))

        columna = Gtk.ColumnViewColumn(title=titulo, factory=fabrica)
        columna.set_expand(expandir)
        self.vista_columna.append_column(columna)

    def _engadir_columna_numerica(self, titulo, propiedade, formato="{:.2f}"):
        fabrica = Gtk.SignalListItemFactory()
        fabrica.connect("setup", lambda f, item: item.set_child(Gtk.Label(xalign=0,margin_start=6,margin_end=6)))
        fabrica.connect("bind", lambda f, item: item.get_child().set_text(formato.format(getattr(item.get_item(), propiedade))))

        columna = Gtk.ColumnViewColumn(title=titulo, factory=fabrica)
        columna.set_expand(expandir)
        self.vista_columna.append_column(columna)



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