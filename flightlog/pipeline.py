def create_user_profile(backend, user, response, *args, **kwargs):
    """
    Create a user profile after OAuth login if it doesn't exist
    """
    from .models import Profile
    import sys

    # Check if profile exists
    try:
        profile = Profile.objects.get(user=user)
        print(
            f"Pipeline: Found existing profile for user {user.username}", file=sys.stderr)
        print(
            f"Pipeline: Profile details - dodid: {profile.dodid}", file=sys.stderr)
    except Profile.DoesNotExist:
        # For new OAuth users, create a placeholder profile
        profile = Profile(
            user=user,
            dodid=f"oauth_{user.id}",  # Temporary DODID
        )
        profile.save()
        print(
            f"Pipeline: Created new profile for user {user.username}", file=sys.stderr)
        print(
            f"Pipeline: New profile details - dodid: {profile.dodid}", file=sys.stderr)

        # Set a session flag indicating profile needs completion
        if 'request' in kwargs:
            kwargs['request'].session['profile_incomplete'] = True
