from django.shortcuts import render
from .forms import InputForm
import requests
from .models import NumberSet
from django.http import HttpResponse
from .models import NumberSet



def principal(request):
    error = None
    warn_negative=None
    average=None
    number_even_or_odd = None   
    list_numbers= None   
    sorted_filtered= None 
    original_number = None  

    if request.method == "POST":
        form = InputForm(request.POST)
        if form.is_valid():
            val_a = int(form.cleaned_data['a'])
            val_b = int(form.cleaned_data['b'])
            val_c = int(form.cleaned_data['c'])
            val_d = int(form.cleaned_data['d'])
            val_e = int(form.cleaned_data['e'])
            original_number = [val_a, val_b, val_c, val_d, val_e]
            warn_negative = warn_negative_def(val_a,val_b,val_c,val_d,val_e)
            average = average_def(val_a,val_b,val_c,val_d,val_e)
            number_even_or_odd = number_even_or_odd_def(val_a,val_b,val_c,val_d,val_e)
            list_numbers, sorted_filtered = create_and_sort()

            NumberSet.objects.create(
            val_a=val_a,
            val_b=val_b,
            val_c=val_c,
            val_d=val_d,
            original_number=original_number,
            warn_negative=warn_negative,
            average=average,
            number_even_or_odd=number_even_or_odd,
            list_numbers=list_numbers,
            sorted_filtered=sorted_filtered
)


        else:
            error = "Invalid input."         
           
    else:
        form = InputForm()

    return render(request, "result.html", {
        "form": form,
        "original_number": original_number,
        "warn_negative": warn_negative,
        "average": average,
        "number_even_or_odd": number_even_or_odd,
        "list_numbers": list_numbers,
        "sorted_filtered": sorted_filtered,
        "error": error,
        "client_ip": get_instance_public_ip()
    })

def get_instance_public_ip():
    try:
        response = requests.get("http://checkip.amazonaws.com", timeout=2)
        if response.status_code == 200:
            return response.text.strip()
    except requests.RequestException:
        return "IP address not available"


def warn_negative_def(val_a, val_b, val_c, val_d, val_e):
    number = [val_a, val_b, val_c, val_d, val_e]
    result = [] 
    for i, num in enumerate(number, start=1):
        if num < 0:
            result.append(f"num{i} is negative")
    return result

def average_def(val_a, val_b, val_c, val_d, val_e):
    number = [val_a, val_b, val_c, val_d, val_e]
    result = [] 
    avg = sum(number) / len(number)
    if avg > 50:
        result.append(f"Average is {avg:.2f} and greater than 50")
    else:
        result.append(f"Average is {avg:.2f} and not greater than 50")        
    return result

def number_even_or_odd_def(val_a, val_b, val_c, val_d, val_e):
    number = [val_a, val_b, val_c, val_d, val_e]
    result = [] 
    positive_count = 0

    for i, num in enumerate(number, start=1):
        if num > 0:
            positive_count += 1
        if num & 1 == 0:
            result.append(f"num{i} is even.")
        else:
            result.append(f"num{i} is odd.")
    result.append(f"Total positive numbers: {positive_count}")
    return result

def create_and_sort():
    list_numbers = [14, 15, 19, 22, 11, 17, 30, 3]

    sorted_filtered = sorted([num for num in list_numbers if num > 10])

    return list_numbers, sorted_filtered


def list_number_sets(request):
    sets = NumberSet.objects.all().order_by('-created_at')

    output = "<h2>Row:</h2><br>"
    for s in sets:
        output += f"""
        <strong>{s.created_at.strftime('%Y-%m-%d %H:%M:%S')}</strong><br>
        A: {s.val_a}, B: {s.val_b}, C: {s.val_c}, D: {s.val_d}, E: {s.val_e}<br>
        Original Number: {s.original_number}<br>
        Warn Negative: {s.warn_negative}<br>
        Average: {s.average}<br>
        Even/Odd: {s.number_even_or_odd}<br>
        Complete List: {s.list_numbers}<br>
        Sorted Values (greater than 10): {s.sorted_filtered}<br><br>
        """
    return HttpResponse(output)
