from django.utils.translation import gettext_lazy as _
from django.urls import re_path, include, reverse

from wagtail import hooks
from wagtail.admin.menu import MenuItem

from . import urls
from . import views


@hooks.register('register_admin_urls')
def register_admin_urls():
    return [
        re_path(r'^analytics/', include(urls)),
    ]

@hooks.register('register_admin_menu_item')
def register_styleguide_menu_item():
    return MenuItem(
        _('Analytics'),
        reverse('wagalytics_dashboard'),
        classnames='icon icon-chart-bar',
        order=1000
    )
