from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from .models import Request, Feedback
from .forms import SignUpForm, RequestForm, FeedbackForm


class SignUpView(View):
    def get(self, request):
        return render(request, 'main/signup.html', {'form': SignUpForm()})

    def post(self, request):
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
        return render(request, 'main/signup.html', {'form': form})


class SignInView(View):
    def get(self, request):
        if request.session.get('is_admin'):
            return redirect('admin_dashboard')
        return render(request, 'main/signin.html')

    def post(self, request):
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        if username == 'Admin26' and password == 'Demo20':
            request.session['is_admin'] = True
            return redirect('admin_dashboard')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Неверный логин или пароль')
        return render(request, 'main/signin.html')


class SignOutView(View):
    def get(self, request):
        request.session.pop('is_admin', None)
        logout(request)
        return redirect('signin')


class DashboardView(LoginRequiredMixin, View):
    def dispatch(self, request, *args, **kwargs):
        if request.session.get('is_admin'):
            return redirect('admin_dashboard')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        requests = Request.objects.filter(user=request.user)
        feedbacks = Feedback.objects.filter(user=request.user)
        return render(request, 'main/dashboard.html', {
            'requests': requests,
            'feedbacks': feedbacks,
        })


class CreateRequestView(LoginRequiredMixin, View):
    def dispatch(self, request, *args, **kwargs):
        if request.session.get('is_admin'):
            return redirect('admin_dashboard')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        return render(request, 'main/create_request.html', {'form': RequestForm()})

    def post(self, request):
        form = RequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            req.user = request.user
            req.save()
            messages.success(request, 'Заявка отправлена')
            return redirect('dashboard')
        return render(request, 'main/create_request.html', {'form': form})


class CreateFeedbackView(LoginRequiredMixin, View):
    def post(self, request, request_id):
        req = get_object_or_404(Request, id=request_id, user=request.user)
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.request = req
            feedback.save()
            messages.success(request, 'Отзыв добавлен')
        return redirect('dashboard')


class AdminDashboardView(View):
    def dispatch(self, request, *args, **kwargs):
        if not request.session.get('is_admin'):
            return redirect('signin')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        requests = Request.objects.all().select_related('user')
        return render(request, 'main/admin_dashboard.html', {'requests': requests})

    def post(self, request, request_id):
        req = get_object_or_404(Request, id=request_id)
        req.status = request.POST['status']
        req.save()
        messages.success(request, 'Статус обновлен')
        return redirect('admin_dashboard')
