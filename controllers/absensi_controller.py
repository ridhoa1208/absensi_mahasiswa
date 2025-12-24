from models.absensi_model import AbsensiModel

class AbsensiController:

    def proses_absen(self, nim):
        if AbsensiModel.sudah_absen(nim):
            return False, "Mahasiswa sudah absen hari ini"

        AbsensiModel.simpan_absensi(nim)
        return True, "Absensi berhasil"
