"""
Permission checks for the plugin's own (non-generic) views.

NetBox's generic views check object permissions themselves; these plain Django
views use RunnerPermissionMixin to get the same behaviour: 403 without the
permission, 404 when permission constraints exclude the object.
"""

from django.conf import settings
from django.contrib.auth.mixins import AccessMixin
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.generic import View

from ..models import SynchronizationRunner


def restrict_object(model, user, pk, action="view"):
    """Return the object if the user may perform ``action`` on it, else raise Http404."""
    return get_object_or_404(model.objects.restrict(user, action), pk=pk)


class RunnerPermissionMixin(AccessMixin, View):
    """Require a SynchronizationRunner permission for the request method.

    ``runner_actions`` maps GET and POST to the required action (HEAD uses GET's).
    After the check, ``self.runners`` holds the runners the user may act on.
    """

    runner_actions = {"GET": "view", "POST": "change"}
    # Return JSON instead of an HTML error page (endpoints called from JavaScript)
    json_errors = False

    def dispatch(self, request, *args, **kwargs):
        if settings.LOGIN_REQUIRED and not request.user.is_authenticated:
            return self.handle_no_permission()

        action = self.runner_actions.get("GET" if request.method == "HEAD" else request.method)
        if action is None:
            return self.http_method_not_allowed(request, *args, **kwargs)
        if not request.user.has_perm(f"netbox_zabbix_sync_plugin.{action}_synchronizationrunner"):
            return self.handle_no_permission()

        self.runners = SynchronizationRunner.objects.restrict(request.user, action)
        return super().dispatch(request, *args, **kwargs)

    def handle_no_permission(self):
        if self.json_errors:
            return JsonResponse({"error": "Permission denied"}, status=403)
        return super().handle_no_permission()

    def get_runner(self, pk):
        """Return a runner the user may act on, or raise Http404."""
        return get_object_or_404(self.runners, pk=pk)
