from django.shortcuts import redirect, render

from .forms import ContactMessageForm

def accueil(request):
    return render(request, 'conseil_trancendal/index.html', {"active_page": "accueil"})

def a_propos(request):
    return render(request, 'conseil_trancendal/a_propos.html', {"active_page": "a_propos"})

def programmes(request):
    sent = request.GET.get("envoye") == "1"
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/programmes/?envoye=1#contact")
    else:
        form = ContactMessageForm()
    return render(request, 'conseil_trancendal/programmes.html', {
        "active_page": "programmes",
        "form": form,
        "sent": sent,
    })
