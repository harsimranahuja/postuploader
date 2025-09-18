from django.contrib import messages
from django.views.generic import TemplateView, DetailView, FormView
from .models import Post
from .forms import PostForm

class HomePageView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['posts'] = Post.objects.all().order_by('-id')  # Order by id in descending order
        return context
    

class PostDetailView(DetailView):
    template_name = "detail.html"
    model = Post
    
class AddPostView(FormView):
    template_name = "new_post.html"
    form_class = PostForm
    success_url = '/'

    def dispatch(self, request, *args, **kwargs):
       self.request = request
       # You can add custom logic here if needed
       return super().dispatch(request, *args, **kwargs)
    

    def form_valid(self, form):
        # For terminal print output
        print(form.cleaned_data['text'])
        print(form.cleaned_data['image'])

        # Here you would typically save the form data to the database
        # Create a new Post instance
        Post.objects.create(
            text=form.cleaned_data['text'],
            image=form.cleaned_data['image']
        )
        messages.add_message(self.request, messages.SUCCESS, 'Post added successfully!')
        return super().form_valid(form)
    
class AboutView(TemplateView):
    template_name = "about.html"