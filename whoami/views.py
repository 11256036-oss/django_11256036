from django.shortcuts import render

def whoami_view(request):
    
    context = {
        'school': '台北商業大學',
        'department': '五專資管科',
        'student_id': '11256036',
        'name': '李致杰',
    }
    
    return render(request, 'whoami/whoami.html', context)
