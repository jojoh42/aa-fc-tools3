"""App Configuration"""

# Third Party
# AA Example App
from example import __version__

# Django
from django.apps import AppConfig


class ExampleConfig(AppConfig):
    """App Config"""

    name = "aa-fc-tools"
    label = "aa-fc-tools"
    verbose_name = f"aa-fc-tools App v{__version__}"
