from models.mahasiswa_model import MahasiswaModel

class MahasiswaController:

    def get_all(self):
        return MahasiswaModel.get_all()

    def tambah(self, nim, nama, kelas_id):
        if not nim or not nama or not kelas_id:
            return False, "Data tidak valid, mohon isi dengan benar"

        MahasiswaModel.insert(nim, nama, kelas_id)
        return True, "Data berhasil ditambahkan"

    def ubah(self, id, nim, nama, kelas_id):
        if not nim or not nama or not kelas_id:
            return False, "Data tidak valid, mohon isi dengan benar"

        MahasiswaModel.update(id, nim, nama, kelas_id)
        return True, "Data berhasil diubah"

    def hapus(self, id):
        MahasiswaModel.delete(id)
        return True, "Data berhasil dihapus"
