"""Hook into Alliance Auth"""

# Third Party
# AA Example App
from example import urls

# Django
from django.utils.translation import gettext_lazy as _

# Alliance Auth
from allianceauth import hooks
from allianceauth.services.hooks import MenuItemHook, UrlHook


class ExampleMenuItem(MenuItemHook):
    """This class ensures only authorized users will see the menu entry"""

    def __init__(self):
        # setup menu entry for sidebar
        MenuItemHook.__init__(
            self,
            _("aa-fc-tools App"),
            "fas fa-cube fa-fw",
            "aa-fc-tools:index",
            navactive=["aa-fc-tools:"],
        )

    def render(self, request):
        """Render the menu item"""

        if request.user.has_perm("aa-fc-tools.basic_access"):
            return MenuItemHook.render(self, request)

        return ""


@hooks.register("menu_item_hook")
def register_menu():
    """Register the menu item"""

    return ExampleMenuItem()


@hooks.register("url_hook")
def register_urls():
    """Register app urls"""

    return UrlHook(urls, "aa-fc-tools", r"^aa-fc-tools/")
