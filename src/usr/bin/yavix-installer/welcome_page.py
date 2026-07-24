import gi
import sys
gi.require_version("Gtk", "4.0")
gi.require_version("Gdk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Gtk, Gdk, Adw, GLib

class WelcomePage(Gtk.Box):
	def __init__(self):
		super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=20)
		self.set_margin_top(50)
		self.set_margin_bottom(50)
		self.set_margin_start(50)
		self.set_margin_end(50)

		self.welcome_label = Gtk.Label(label="Welcome to Yavix Installer!")
		self.welcome_label.set_wrap(True)
		self.welcome_label.set_wrap_mode(Gtk.WrapMode.WORD)
		self.welcome_label.set_halign(Gtk.Align.CENTER)
		self.welcome_label.add_css_class("title-1")
		self.append(self.welcome_label)

		self.texture = Gdk.Texture.new_from_filename("/usr/share/yavix-installer/images/logo_white.svg")
		self.picture = Gtk.Picture.new_for_paintable(self.texture)
		self.picture.set_keep_aspect_ratio(True)
		self.picture.set_can_shrink(True)
		self.picture.set_halign(Gtk.Align.CENTER)
		self.picture.set_valign(Gtk.Align.CENTER)
		self.append(self.picture)

		self.start_button = Gtk.Button(label="Start installation")
		self.start_button.set_halign(Gtk.Align.CENTER)
		self.start_button.add_css_class("suggested-action")
		self.start_button.set_size_request(200, 60)
		self.start_button.connect("clicked", self.on_start_clicked)
		self.append(self.start_button)

	def on_start_clicked(self, button):
		pass
