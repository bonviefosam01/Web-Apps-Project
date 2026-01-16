def profile_completion_middleware(get_response):
    def middleware(request):
        response = get_response(request)

        # If user is logged in and has an incomplete profile
        if (request.user.is_authenticated and
            'profile_incomplete' in request.session and
                request.path != '/complete-profile/'):

            from django.shortcuts import redirect
            return redirect('complete_profile')

        return response
    return middleware
