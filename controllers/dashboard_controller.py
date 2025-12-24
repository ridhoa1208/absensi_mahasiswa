from views.admin_dashboard_view import AdminDashboardView
from views.dosen_dashboard_view import DosenDashboardView

class DashboardController:
    @staticmethod
    def open_dashboard(user):
        if user['role'] == 'admin':
            dashboard = AdminDashboardView(user)
        else:
            dashboard = DosenDashboardView(user)

        dashboard.show()
        return dashboard
