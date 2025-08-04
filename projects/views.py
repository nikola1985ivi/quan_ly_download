from django.shortcuts import render, redirect, get_object_or_404
from django.http import FileResponse, Http404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import SoftwareProject
from .forms import SoftwareForm

# ✅ Kiểm tra quyền admin
def only_admin(user):
    return user.is_superuser

# ✅ Giao diện đăng nhập
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        return render(request, 'projects/login.html', {'error': 'Sai tài khoản hoặc mật khẩu'})
    return render(request, 'projects/login.html')

# ✅ Logout bằng GET, tránh lỗi 405
def logout_view(request):
    logout(request)
    return redirect('login')

# ✅ Giao diện dashboard (phải đăng nhập và là admin)
@login_required(login_url='/login/')
@user_passes_test(only_admin)
def dashboard(request):
    projects = SoftwareProject.objects.all()
    return render(request, 'projects/dashboard.html', {'projects': projects})

# ✅ Tạo mới project
@login_required(login_url='/login/')
@user_passes_test(only_admin)
def create_project(request):
    if request.method == 'POST':
        form = SoftwareForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.size_mb = round(project.file.size / (1024 * 1024), 2)
            project.save()
            return redirect('dashboard')
    else:
        form = SoftwareForm()
    return render(request, 'projects/create.html', {'form': form})

# ✅ Cập nhật project
@login_required(login_url='/login/')
@user_passes_test(only_admin)
def update_project(request, pk):
    project = get_object_or_404(SoftwareProject, pk=pk)
    if request.method == 'POST':
        form = SoftwareForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            old_file = project.file
            project = form.save(commit=False)
            project.size_mb = round(project.file.size / (1024 * 1024), 2)
            project.save()
            old_file.delete(save=False)
            return redirect('dashboard')
    else:
        form = SoftwareForm(instance=project)
    return render(request, 'projects/update.html', {'form': form})

# ✅ Xóa project
@login_required(login_url='/login/')
@user_passes_test(only_admin)
def delete_project(request, pk):
    project = get_object_or_404(SoftwareProject, pk=pk)
    project.file.delete(save=False)
    project.delete()
    return redirect('dashboard')

# ✅ Bật/tắt URL download
@login_required(login_url='/login/')
@user_passes_test(only_admin)
def toggle_url_status(request, pk):
    project = get_object_or_404(SoftwareProject, pk=pk)
    project.url_status = not project.url_status
    project.save()
    return redirect('dashboard')

# ✅ Tải file bằng UUID
@login_required(login_url='/login/')
@user_passes_test(only_admin)
def download_file(request, uuid):
    project = get_object_or_404(SoftwareProject, download_uuid=uuid)
    if not project.url_status:
        raise Http404("Link bị khóa.")
    return FileResponse(project.file.open(), as_attachment=True, filename=project.filename())
