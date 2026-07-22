import gi
import sys
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Gtk, Adw, GLib
import os

class DesktopPage(Gtk.Box):
    def __init__(self):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=20)
        self.set_margin_top(50)
        self.set_margin_bottom(50)
        self.set_margin_start(50)
        self.set_margin_end(50)

        self.welcome_label = Gtk.Label(label="Choose your desktop")
        self.welcome_label.set_wrap(True)
        self.welcome_label.set_wrap_mode(Gtk.WrapMode.WORD)
        self.welcome_label.set_halign(Gtk.Align.CENTER)
        self.welcome_label.add_css_class("title-1")
        self.append(self.welcome_label)

        BASE_DIR = os.path.dirname(os.path.abspath(__file__))

        self.hbox1 = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=20)
        self.vbox1 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)
        self.vbox2 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)
        
        icon_size = 128

        self.xfce_button = Gtk.Button(label="xfce")
        self.xfce_button.option = "xfce"
        self.xfce_button.connect("clicked", self.on_button_clicked)

        self.plasma_button = Gtk.Button(label="plasma")
        self.plasma_button.option = "plasma"
        self.plasma_button.connect("clicked", self.on_button_clicked)

        self.plasma_image = Gtk.Button()
        self.picture_plasma = Gtk.Picture.new_for_filename("/usr/share/yavix-installer/images/yavix_plasma.png")
        self.picture_plasma.set_size_request(64, 64) 
        self.plasma_image.set_child(self.picture_plasma)

        self.xfce_image = Gtk.Button()
        self.picture_xfce = Gtk.Picture.new_for_filename("/usr/share/yavix-installer/images/yavix_xfce.png")
        self.picture_xfce.set_size_request(64, 64) 
        self.xfce_image.set_child(self.picture_xfce)

        self.vbox1.append(self.plasma_image)
        self.vbox2.append(self.xfce_image)

        self.xfce_button.set_hexpand(True)
        self.plasma_button.set_hexpand(True)

        self.vbox2.append(self.xfce_button)
        self.vbox1.append(self.plasma_button)

        self.hbox1.append(self.vbox1)
        self.hbox1.append(self.vbox2)
        self.append(self.hbox1)

        self.next_button = Gtk.Button(label="Next")
        self.next_button.set_halign(Gtk.Align.CENTER)
        self.next_button.add_css_class("suggested-action")
        self.next_button.set_size_request(200, 50)
        self.next_button.set_visible(False)
        self.append(self.next_button)

    def on_button_clicked(self, button):
        import installer

        installer.desktop = button.option
        self.next_button.set_visible(True)  
        print(installer.desktop)
            

