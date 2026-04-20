from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from Adminpanel.models import Category,Topic
from django.db.models import Q
from django.db.models.functions import Random
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_protect

def index(request):
    stud = Category.objects.all().order_by("id")
    topics = Topic.objects.all().order_by("id")

    paginator = Paginator(topics,6)
    page = request.GET.get("page")
    studs = paginator.get_page(page)
    data = {
        "form":studs, 
        "navlink": stud
    }
    return render(request,"index.html",data)

def category(request, id):
    topics = Topic.objects.filter(category=id).order_by("id")
    stud = Category.objects.get(id=id)
    navlink = Category.objects.all().order_by("id")
    data = {
        "form":stud.category,
        "rec": topics,
        "navlink":navlink
    }
    return render(request, "category.html", data)

def topic(request,id):
    navlink = Category.objects.all().order_by("id")
    topic = Topic.objects.get(id=id)
    random = Topic.objects.all().order_by(Random())[:3] 
    
    # Previous And Next Topic
    topics = Topic.objects.all()
    current_topic = get_object_or_404(Topic, id=id)
    try:
        current_index = list(topics).index(current_topic)
    except ValueError:
        current_index = -1

    previous_topic_id = None
    next_topic_id = None
    
    if current_index > 0:
        previous_topic_id = topics[current_index - 1].id
    if current_index < len(topics) - 1:
        next_topic_id = topics[current_index + 1].id
    data = {
        "navlink":navlink,
        "topic":topic,
        "form":random,
        'previous_topic_id': previous_topic_id,
        'next_topic_id': next_topic_id,
    }
    return render(request, "topic.html", data)

def search(request):
    if request.method == "GET" :

        query = request.GET.get("search")
        catids = Category.objects.filter(
            Q(category__icontains=query)
        ).values_list('id', flat=True)
        if query:
            topics = Topic.objects.filter(
                Q(topic_title__icontains=query) |
                Q(short_description__icontains=query) |
                Q(category_id__in=catids)
            )
        else :
            topics = ""

        navlink = Category.objects.all().order_by("id")

        data = {
            'topics': topics,
            "navlink":navlink
        }
        return render(request, 'search.html', data)
    else:
        return redirect("/")
    


def Page(request):
    numbers_list = range(1, 100)
    page = request.GET.get('page', 1)
    paginator = Paginator(numbers_list, 20)
    try:
        numbers = paginator.page(page)
    except PageNotAnInteger:
        numbers = paginator.page(1)
    except EmptyPage:
        numbers = paginator.page(paginator.num_pages)
    return render(request, 'home.html', {'numbers': numbers})


@csrf_protect
def loadmore(request):
    try:
        if request.method == "POST":
            points = int(request.POST.get("points", 1))
            
            # Fetch all topics and paginate
            topics = Topic.objects.all().order_by("id")
            paginator = Paginator(topics, 6)
            
            # Get the page based on points (assuming points is the page number)
            page_obj = paginator.get_page(points)
            
            # Serialize the page_obj to extract the necessary data
            data = []
            for topic in page_obj.object_list:
                data.append({
                    'id': topic.id,
                    'name': topic.topic_title, 
                    'image_url': topic.image.url,
                    'description': topic.short_description, 
                    # Add other fields as necessary
                })

            return JsonResponse({"data": data, "has_next": page_obj.has_next()})
    except Exception as e:
        # Print the exception to the console for debugging purposes
        print(f"Error: {e}")
        return JsonResponse({"error": "Internal server error"}, status=500)
    
    return JsonResponse({"error": "Invalid request"}, status=400)