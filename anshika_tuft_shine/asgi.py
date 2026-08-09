"""
ASGI config for anshika_tuft_shine project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'anshika_tuft_shine.settings')

application = get_asgi_application()
