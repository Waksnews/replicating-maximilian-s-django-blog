
from django.shortcuts import render,get_object_or_404,redirect
from .models import Post
from .forms import CommentForm
from django.http import HttpResponseRedirect

# Create your views here.

def starting_page(request):
    latest_posts= Post.objects.all().order_by('-date')[:3]  #order in descending latest comes up
    return render(request,'blog/index.html',{
        'posts':latest_posts
    })

def posts(request):
    all_posts=Post.objects.all().order_by('-date')
    return render(request,'blog/all-posts.html',{
        'all_posts':all_posts
    })

def post_detail(request,slug):
    identified_post=get_object_or_404(Post,slug=slug)

    if request.method=='POST':
        comment_form=CommentForm(request.POST)
        if comment_form.is_valid():
            comment=comment_form.save(commit=False)
            comment.post=identified_post
            comment.save()
            
            return redirect('post-detail-page',slug=slug)
    else:
        comment_form=CommentForm()

    return render (request,'blog/post-detail.html',{
        'post':identified_post,
        'post_tags':identified_post.tags.all(),
        'comment_form':comment_form,
        'comments':identified_post.comments.all().order_by('-id')
    })


def ReadLater(request):


    stored_posts=request.session.get('stored_posts')
    if stored_posts is None:
        stored_posts=[]
    post_id=int(request.POST['post_id'])

    if post_id not in stored_posts:
        stored_posts.append(post_id)

    return HttpResponseRedirect('/')



 