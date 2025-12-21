from rest_framework.throttling import SimpleRateThrottle


class LoginRateThrottle(SimpleRateThrottle):
    scope = 'login'

    def get_cache_key(self, request, view):
        return self.get_ident(request)


class RegisterRateThrottle(SimpleRateThrottle):
    scope = 'register'

    def get_cache_key(self, request, view):
        return self.get_ident(request)


class SwipeRateThrottle(SimpleRateThrottle):
    scope = 'swipe'

    def get_cache_key(self, request, view):
        if request.user and request.user.is_authenticated:
            return str(request.user.id)
        return self.get_ident(request)


class ProfilesRateThrottle(SimpleRateThrottle):
    scope = 'profiles'

    def get_cache_key(self, request, view):
        if request.user and request.user.is_authenticated:
            return str(request.user.id)
        return self.get_ident(request)


class MessageRateThrottle(SimpleRateThrottle):
    scope = 'message'

    def get_cache_key(self, request, view):
        if request.user and request.user.is_authenticated:
            return str(request.user.id)
        return self.get_ident(request)
