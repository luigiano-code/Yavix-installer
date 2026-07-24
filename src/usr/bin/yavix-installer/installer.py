#!/usr/bin/env python3

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Gtk, Adw, GLib
import sys
import threading

from welcome_page import WelcomePage
from language_page import LanguagePage
from disks_page import DisksPage
from simple_disks_page import SimpleDisksPage
from partitions_page import PartitionsPage
from setting_page import SettingPage
from installation_page import InstallationPage
from optional_page import OptionalPage
from desktop_page import DesktopPage
from internet_page import InternetPage

selected_disk = None

language = None
timezone = None

easymode = True
rootpart = None
bootpart = None

optional_apps = None
desktop = None

partitions_flags = {}
partitions_mount_points = {}
partitions_format = {}

settings_username = None
settings_password = None
settings_pcname = None

import urllib.request

def test_internet():
	try:
		urllib.request.urlopen("https://www.google.com", timeout=3)
		return True
	except:
		return False


class MainWindow(Gtk.ApplicationWindow):
	def __init__(self, app):
		super().__init__(application=app)
		self.set_title("Yavix Installer")
		self.set_default_size(800, 600)
		self.set_resizable(False)

		self.stack = Gtk.Stack()
		self.set_child(self.stack)

		self.welcome_page = WelcomePage()
		self.language_page = LanguagePage()
		self.disks_page = DisksPage()
		self.simple_disks_page = SimpleDisksPage()
		self.partitions_page = PartitionsPage()
		self.setting_page = SettingPage(self)
		self.optional_page = OptionalPage()
		self.desktop_page = DesktopPage()
		self.internet_page = InternetPage()
		self.installation_page = InstallationPage()

		self.stack.add_named(self.welcome_page, "welcome")
		self.stack.add_named(self.language_page, "language")
		self.stack.add_named(self.partitions_page, "partitions")
		self.stack.add_named(self.disks_page, "disks")
		self.stack.add_named(self.simple_disks_page, "simple_disks")
		self.stack.add_named(self.setting_page, "setting")
		self.stack.add_named(self.optional_page, "optional")
		self.stack.add_named(self.desktop_page, "desktop")
		self.stack.add_named(self.internet_page, "internet")
		self.stack.add_named(self.installation_page, "installation")
		

		self.welcome_page.start_button.connect("clicked", self.show_language_page)
		self.language_page.next_button.connect("clicked", self.show_partitions_page)
		self.partitions_page.next_button.connect("clicked", self.show_simple_disks_page)
		self.partitions_page.back_button.connect("clicked", self.show_language_page)
		self.disks_page.next_button.connect("clicked", self.show_setting_page)
		self.disks_page.back_button.connect("clicked", self.show_partitions_page)
		self.simple_disks_page.advanced_button.connect("clicked", self.show_disks_page)
		self.simple_disks_page.next_button.connect("clicked", self.show_setting_page)
		self.setting_page.back_button.connect("clicked", self.show_simple_disks_page)
		self.optional_page.next_button.connect("clicked", self.show_desktop_page)
		self.desktop_page.next_button.connect("clicked", self.show_installation_page)

		if test_internet():
			self.stack.set_visible_child_name("welcome")
		else:
			self.stack.set_visible_child_name("internet")

	def show_partitions_page(self, button):
		self.stack.set_visible_child_name("partitions")

	def show_language_page(self, button):
		self.stack.set_visible_child_name("language")
	
	def show_optional_page(self):
		self.stack.set_visible_child_name("optional")

	def show_simple_disks_page(self, button):
		self.stack.set_visible_child_name("simple_disks")

	def show_disks_page(self, button):
		self.stack.set_visible_child_name("disks")

	def show_desktop_page(self, button):
		self.stack.set_visible_child_name("desktop")

	def show_setting_page(self, button):
		self.stack.set_visible_child_name("setting")

	def install_done(self):
		self.installation_page.next_button.set_visible(True)

	def install_thread(self):
		self.installation_page.install_system()
		GLib.idle_add(self.install_done)

	def show_installation_page(self, button):
		self.stack.set_visible_child_name("installation")
		t = threading.Thread(target=self.install_thread)
		t.daemon = True
		t.start()


class InstallerApp(Adw.Application):
	def __init__(self):
		super().__init__(application_id="com.luigiano-code.Yavix-installer")

	def do_activate(self):
		win = MainWindow(self)
		win.present()

if __name__ == "__main__":
	app = InstallerApp()
	app.run(sys.argv)
