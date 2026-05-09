from django.shortcuts import render, redirect
from.models import Comment


def comment_view(request):
    if request.method == "POST":
        user_name = request.POST.get("user_name")
        text = request.POST.get("text")
        Comment.objects.create(user_name=user_name, text=text)
        return redirect("comments")
    
    comments = Comment.objects.all()
    return render(request,  "comments.html",  {"comments":  comments})


