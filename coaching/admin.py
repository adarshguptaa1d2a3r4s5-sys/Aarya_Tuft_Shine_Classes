from django.contrib import admin
from django.http import HttpResponse
import openpyxl
from .models import Student, StudyMaterial

@admin.action(description="Export selected students to Microsoft Excel")
def export_to_excel(modeladmin, request, queryset):
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=students_export.xlsx'
    
    workbook = openpyxl.Workbook()
    worksheet = workbook.active
    worksheet.title = 'Students'
    
    columns = [
        'Student Name', 'Parent Name', 'Roll Number', 'Mobile Number', 
        'Email', 'Class', 'Mode', 'Address', 'DOB', 'Gender', 'Created At'
    ]
    row_num = 1
    
    for col_num, column_title in enumerate(columns, 1):
        cell = worksheet.cell(row=row_num, column=col_num)
        cell.value = column_title
        
    for student in queryset:
        row_num += 1
        row = [
            student.student_name,
            student.parent_name,
            student.roll_number,
            student.mobile_number,
            student.email,
            student.student_class,
            student.mode,
            student.address,
            str(student.date_of_birth),
            student.gender,
            student.created_at.replace(tzinfo=None) if student.created_at else ''
        ]
        for col_num, cell_value in enumerate(row, 1):
            cell = worksheet.cell(row=row_num, column=col_num)
            cell.value = cell_value
            
    workbook.save(response)
    return response


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    actions = [export_to_excel]
    list_display = (
        'student_name', 'roll_number', 'parent_name', 'student_class',
        'mode', 'mobile_number', 'email', 'gender', 'created_at',
    )
    list_filter = ('student_class', 'mode', 'gender')
    search_fields = ('student_name', 'parent_name', 'roll_number', 'mobile_number', 'email')
    ordering = ('-created_at',)
    date_hierarchy = 'created_at'

    fieldsets = (
        ('Student Information', {
            'fields': ('student_name', 'parent_name', 'roll_number', 'gender', 'date_of_birth')
        }),
        ('Contact Details', {
            'fields': ('mobile_number', 'email', 'address')
        }),
        ('Admission Details', {
            'fields': ('student_class', 'mode')
        }),
    )


@admin.register(StudyMaterial)
class StudyMaterialAdmin(admin.ModelAdmin):
    list_display = ('student_class', 'chapter_number', 'chapter_title', 'pdf_file', 'video_url')
    list_filter = ('student_class',)
    search_fields = ('chapter_title', 'notes')
    ordering = ('student_class', 'chapter_number')


admin.site.site_header = "Aarya Tuft Shine Classes - Admin"
admin.site.site_title = "Aarya Tuft Shine Classes"
admin.site.index_title = "Coaching Centre Management"
