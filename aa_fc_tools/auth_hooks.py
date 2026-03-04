"""Hook into Alliance Auth"""

# Django
from django.utils.translation import gettext_lazy as _

# Alliance Auth
from allianceauth import hooks
from allianceauth.services.hooks import MenuItemHook, UrlHook

from . import urls


class FcToolsMenuItem(MenuItemHook):
    """Menu item for FC Tools"""

    def __init__(self):
        MenuItemHook.__init__(
            self,
            _("FC Tools"),
            "fas fa-chart-line fa-fw",
            "aa_fc_tools:dashboard",
            navactive=["aa_fc_tools:"],
        )

    def render(self, request):
        if request.user.has_perm("aa_fc_tools.basic_access"):
            return MenuItemHook.render(self, request)
        return ""


@hooks.register("menu_item_hook")
def register_menu():
    return FcToolsMenuItem()


@hooks.register("url_hook")
def register_urls():
    return UrlHook(urls, "aa_fc_tools", r"^fc-tools/")
