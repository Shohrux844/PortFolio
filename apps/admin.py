from django.contrib import admin

from apps.models import UserProfile, Skill, Resume, Portfolio


@admin.register(UserProfile)
class UserProfile(admin.ModelAdmin):
    pass


@admin.register(Skill)
class Skill(admin.ModelAdmin):
    pass


@admin.register(Resume)
class Resume(admin.ModelAdmin):
    pass


@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    pass
