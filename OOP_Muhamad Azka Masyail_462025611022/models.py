from abc import ABC, abstractmethod

# ABSTRACT CLASS USER

class User(ABC):
    #Class abstrak untuk semua jenis pengguna GMAS.

    def __init__(self, nama, username, password, divisi="Semua"):
        self.__nama = nama
        self.__username = username
        self.__password = password
        self.__divisi = divisi

    def get_nama(self):
        return self.__nama

    def get_username(self):
        return self.__username

    def get_password(self):
        return self.__password

    def get_divisi(self):
        return self.__divisi

    def set_nama(self, nama):
        self.__nama = nama

    def set_password(self, password):
        self.__password = password

    def set_divisi(self, divisi):
        self.__divisi = divisi

    @abstractmethod
    def dashboard(self):
        """Dashboard setiap role berbeda."""
        pass


# INHERITANCE

class Admin(User):
    """Class Admin."""

    def dashboard(self):
        return "Dashboard Administrator"


class Coordinator(User):
    """Class Koordinator."""

    def dashboard(self):
        return "Dashboard Koordinator"


class Member(User):
    """Class Anggota."""

    def dashboard(self):
        return "Dashboard Anggota"


# ABSTRACT CLASS TASK

class Task(ABC):
    """Class abstrak untuk semua kegiatan multimedia."""

    def __init__(self, nama, divisi, anggota, deadline):
        self.__nama = nama
        self.__divisi = divisi
        self.__anggota = anggota
        self.__deadline = deadline
        self.__status = "Menunggu"
        self.__progres = 0

    def get_nama(self):
        return self.__nama

    def get_divisi(self):
        return self.__divisi

    def get_anggota(self):
        return self.__anggota

    def get_deadline(self):
        return self.__deadline

    def get_status(self):
        return self.__status

    def get_progres(self):
        return self.__progres

    def set_status(self, status):
        self.__status = status

    def set_progres(self, progres):
        if 0 <= progres <= 100:
            self.__progres = progres

            if progres == 100:
                self.__status = "Selesai"

            elif progres > 0:
                self.__status = "Dikerjakan"

            else:
                self.__status = "Menunggu"

    @abstractmethod
    def process_task(self):
        """Setiap jenis kegiatan memiliki proses berbeda."""
        pass


# INHERITANCE + POLYMORPHISM

class DesignTask(Task):
    """Kegiatan Desain Grafis."""

    def process_task(self):
        return "Membuat desain grafis"


class WebsiteTask(Task):
    """Kegiatan Website."""

    def process_task(self):
        return "Mengembangkan website"


class PhotographyTask(Task):
    """Kegiatan Fotografi."""

    def process_task(self):
        return "Mengambil dokumentasi foto"


class VideographyTask(Task):
    """Kegiatan Videografi."""

    def process_task(self):
        return "Membuat video dokumentasi"


class StreamingTask(Task):
    """Kegiatan Streaming."""

    def process_task(self):
        return "Melakukan live streaming"


class LedTask(Task):
    """Kegiatan LED Videotron."""

    def process_task(self):
        return "Mengelola LED Videotron"


class DroneTask(Task):
    """Kegiatan Drone."""

    def process_task(self):
        return "Mengambil dokumentasi udara"