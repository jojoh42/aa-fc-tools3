"""App Configuration"""

# Django
from django.apps import AppConfig

from . import __version__


class AaFcToolsConfig(AppConfig):
    """App Config"""

    name = "aa_fc_tools"
    label = "aa_fc_tools"
    verbose_name = f"FC Tools v{__version__}"
