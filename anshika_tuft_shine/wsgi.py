"""
WSGI config for anshika_tuft_shine project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'anshika_tuft_shine.settings')

application = get_wsgi_application()
