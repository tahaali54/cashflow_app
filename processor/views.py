from django.shortcuts import render, redirect

from config import settings
from .forms import UploadForm
from .models import Execution
from .services import process_file
import traceback
import os

def upload_view(request):
    if request.method == 'POST':
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            execution = form.save()
            return redirect('process', execution.id)
    else:
        form = UploadForm()

    return render(request, 'upload.html', {'form': form})


def process_view(request, pk):
    execution = Execution.objects.get(id=pk)

    file_path = execution.input_file.path



    try:
        output_path, in_rows, out_rows = process_file(file_path)

        relative_path = os.path.relpath(output_path, settings.MEDIA_ROOT)
        execution.output_file.name = relative_path
        execution.input_rows = in_rows
        execution.output_rows = out_rows
        execution.status = 'SUCCESS'
        execution.save()

    except Exception as e:
        print("ERROR:", e)
        traceback.print_exc()   # 👈 prints full stack trace

        execution.status = 'FAILED'
        execution.save()
        return render(request, 'error.html', {'error': str(e)})    

    return redirect('history')


def history_view(request):
    executions = Execution.objects.all().order_by('-created_at')
    return render(request, 'history.html', {'executions': executions})