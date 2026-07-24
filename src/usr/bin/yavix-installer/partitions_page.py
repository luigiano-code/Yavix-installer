import gi
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Gtk, Adw, GLib
import subprocess

class PartitionsPage(Gtk.Box):
	def __init__(self):
		super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=20)
		self.set_margin_top(50)
		self.set_margin_bottom(50)
		self.set_margin_start(50)
		self.set_margin_end(50)
		self.set_halign(Gtk.Align.CENTER)
		self.set_valign(Gtk.Align.CENTER)

		self.title = Gtk.Label(label="Creating partitions")
		self.title.add_css_class("title-1")
		self.title.set_halign(Gtk.Align.CENTER)
		self.append(self.title)

		self.subtitle = Gtk.Label(label="Create a 2GB partition and a system partition of any size.")
		self.subtitle.set_halign(Gtk.Align.CENTER)
		self.subtitle.set_margin_bottom(40)
		self.append(self.subtitle)

		self.buttonbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
		self.buttonbox.set_hexpand(True)
		self.buttonbox.set_halign(Gtk.Align.CENTER)

		self.open_gparted = Gtk.Button(label = "Open partition manager")
		self.open_gparted.connect("clicked", self.on_gparted_clicked)
		self.open_gparted.set_size_request(200, 60)
		self.open_gparted.add_css_class("suggested-action")
		self.append(self.open_gparted)
		self.back_button = Gtk.Button(label="Back")
		self.back_button.set_size_request(200, 60)
		self.buttonbox.append(self.back_button)

		self.next_button = Gtk.Button(label="Next")
		self.next_button.add_css_class("suggested-action")
		self.next_button.set_size_request(200, 60)
		self.buttonbox.append(self.next_button)

		self.append(self.buttonbox)

	def on_gparted_clicked(self, button):
		subprocess.Popen(["gparted"])
