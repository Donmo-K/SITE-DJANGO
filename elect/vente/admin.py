# from django.contrib import admin
# from django.contrib.auth.admin import UserAdmin
# from .models import User

# class CustomUserAdmin(UserAdmin):
#     model = User
#     list_display = ['email', 'name', 'surname', 'phone_number', 'is_active', 'is_staff', 'is_superuser']
#     list_filter = ['is_active', 'is_staff', 'is_superuser', 'groups']
#     fieldsets = (
#         (None, {'fields': ('email', 'password')}),
#         ('Informations personnelles', {'fields': ('name', 'surname', 'phone_number')}),
#         ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
#     )
#     add_fieldsets = (
#         (None, {
#             'classes': ('wide',),
#             'fields': ('email', 'password1', 'password2', 'name', 'surname', 'phone_number', 'is_active', 'is_staff', 'is_superuser'),
#         }),
#     )
#     search_fields = ('email', 'name', 'surname')
#     ordering = ('email',)
#     filter_horizontal = ('groups', 'user_permissions',)

# admin.site.register(User, CustomUserAdmin)