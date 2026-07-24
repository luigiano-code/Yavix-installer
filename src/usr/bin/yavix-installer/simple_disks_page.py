import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk
import subprocess


class SimpleDisksPage(Gtk.Box):
	def __init__(self):
		super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=10)
		self.set_margin_top(20)
		self.set_margin_bottom(20)
		self.set_margin_start(20)
		self.set_margin_end(20)
		self.set_hexpand(True)
		self.set_halign(Gtk.Align.CENTER)

		self.vbox1 = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
		self.buttonbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
		self.buttonbox.set_hexpand(True)
		self.buttonbox.set_halign(Gtk.Align.CENTER)

		self.partition_widgets = {}

		self.scrolled = Gtk.ScrolledWindow()
		self.scrolled.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
		self.scrolled.set_min_content_height(200)

		self.partitions_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
		self.scrolled.set_child(self.partitions_box)

		self.label = Gtk.Label(label="Setting partitions")
		self.label.set_halign(Gtk.Align.CENTER)
		self.label.add_css_class("title-1")
		self.label.set_margin_bottom(150)
		self.append(self.label)

		self.disk_combo = Gtk.ComboBoxText()
		for d in self.list_disks():
			self.disk_combo.append_text(d)
		self.disk_combo.set_active(0)
		self.vbox1.append(self.disk_combo)

		self.refresh_button = Gtk.Button(label="Refresh")
		self.refresh_button.connect("clicked", self.on_refresh_clicked)
		self.vbox1.append(self.refresh_button)

		self.append(self.vbox1)
		self.append(self.scrolled)

		self.space = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
		self.space.set_vexpand(True)
		self.append(self.space)

		self.disk_combo.connect("changed", self.on_disk_changed)
		self.on_disk_changed(self.disk_combo)

		self.advanced_button = Gtk.Button(label="Advanced")
		self.advanced_button.set_size_request(200, 60)
		self.buttonbox.append(self.advanced_button)

		self.next_button = Gtk.Button(label="Next")
		self.next_button.connect("clicked", self.on_next_clicked)
		self.next_button.add_css_class("suggested-action")
		self.next_button.set_size_request(200, 60)
		self.buttonbox.append(self.next_button)
		
		self.append(self.buttonbox)

	def on_refresh_clicked(self, button):
		disk = self.disk_combo.get_active_text()
		if disk:
			self.show_partitions(disk)


	def show_partitions(self, disk):
		child = self.partitions_box.get_first_child()
		while child:
			next_child = child.get_next_sibling()
			self.partitions_box.remove(child)
			child = next_child

		self.partition_widgets.clear()

		if not disk:
			return

		partitions = self.list_partitions(disk)

		if not partitions:
			self.partitions_box.append(Gtk.Label(label="No partitions found"))
			return

		self.yavix_parition_combo = Gtk.ComboBoxText()

		for p in partitions:
			self.yavix_parition_combo.append_text(p)

		self.bootloader_parition_combo = Gtk.ComboBoxText()

		for p in partitions:
			self.bootloader_parition_combo.append_text(p)

		self.yavix_label = Gtk.Label(label="Select partition to install yavix")
		self.yavix_label.add_css_class("monospace")
		self.yavix_label.set_halign(Gtk.Align.START)

		self.boot_label = Gtk.Label(label="Select partition for bootloader ( ~ 2 GB )")
		self.boot_label.add_css_class("monospace")
		self.boot_label.set_halign(Gtk.Align.START)

		self.yavix_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
		self.yavix_row.set_margin_bottom(10)
		self.boot_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
		self.boot_row.set_margin_bottom(10)

		self.yavix_row.append(self.yavix_parition_combo)
		self.boot_row.append(self.bootloader_parition_combo)

		self.yavix_row.append(self.yavix_label)
		self.boot_row.append(self.boot_label)

		self.partitions_box.append(self.yavix_row)
		self.partitions_box.append(self.boot_row)

	def list_disks(self):
		disks = []
		output = subprocess.check_output(["lsblk", "-dn", "-o", "NAME,TYPE"]).decode()
		for line in output.splitlines():
			name, typ = line.split()
			if typ == "disk":
				disks.append(f"/dev/{name}")
		return disks

	def list_partitions(self, disk, button=None):
		partitions = []
		output = subprocess.check_output(["lsblk", "-ln", "-o", "NAME,TYPE", disk]).decode()
		for line in output.splitlines():
			name, typ = line.split()
			if typ == "part":
				partitions.append(f"/dev/{name}")
		return partitions

	def on_disk_changed(self, combo):
		disk = combo.get_active_text()
		if disk:
			self.show_partitions(disk)


	def on_next_clicked(self, button):
		import installer
		
		installer.easymode = True
		installer.rootpart = self.yavix_parition_combo.get_active_text()
		installer.bootpart = self.bootloader_parition_combo.get_active_text()

		print(installer.easymode)
		print(installer.rootpart)	
		print(installer.bootpart)
	

