from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

# Create your views here.

def register(request):
    """Регистрирует нового пользователя."""
    if request.method != 'POST':
        # Вывод пустой формы регистрации.
        form = UserCreationForm()
    else:
        # Обработка заполенной формы.
        form = UserCreationForm(data=request.POST)

        if form.is_valid():
            new_user = form.save()
            # Выполнение входа и перенаправление на главную страницу.
            login(request, new_user)
            return redirect('NoteHubs:index')

    # Вывод пустой или недействительной формы.
    context = {'form': form}
    return render(request, 'registration/register.html', context)