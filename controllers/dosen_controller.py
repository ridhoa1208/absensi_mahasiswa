from models.dosen_model import DosenModel

class DosenController:
    def get_all(self):
        return DosenModel.get_all()

    def tambah(self, nidn, nama, username, password):
        return DosenModel.create(nidn, nama, username, password)

    def ubah(self, id, nidn, nama, username, password):
        return DosenModel.update(id, nidn, nama, username, password)

    def hapus(self, id):
        return DosenModel.delete(id)
