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
        return render(request, 'main/signin.html')

    def post(self, request):
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
        if user:
            login(request, user)
            if user.username == 'Admin':
                return redirect('admin_dashboard')
            return redirect('dashboard')
        messages.error(request, 'Неверный логин или пароль')
        return render(request, 'main/signin.html')


class SignOutView(View):
    def get(self, request):
        logout(request)
        return redirect('signin')


class DashboardView(LoginRequiredMixin, View):
    def get(self, request):
        requests = Request.objects.filter(user=request.user)
        feedbacks = Feedback.objects.filter(user=request.user)
        return render(request, 'main/dashboard.html', {
            'requests': requests,
            'feedbacks': feedbacks,
        })


class CreateRequestView(LoginRequiredMixin, View):
    def get(self, request):
        form = RequestForm()
        return render(request, 'main/create_request.html', {'form': form})

    def post(self, request):
        form = RequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            req.user = request.user
            req.save()
            messages.success(request, 'Заявка отправлена!')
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
            messages.success(request, 'Спасибо за отзыв!')
        return redirect('dashboard')


class AdminDashboardView(LoginRequiredMixin, View):
    def dispatch(self, request, *args, **kwargs):
        if request.user.username != 'Admin':
            messages.error(request, 'Доступ запрещен')
            return redirect('dashboard')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        requests = Request.objects.all().select_related('user')
        return render(request, 'main/admin_dashboard.html', {'requests': requests})

    def post(self, request, request_id):
        req = get_object_or_404(Request, id=request_id)
        req.status = request.POST['status']
        req.save()
        messages.success(request, f'Статус заявки #{request_id} изменен на "{req.status}"')
        return redirect('admin_dashboard')
