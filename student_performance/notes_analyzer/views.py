from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import NotesFile, VTUPaper
from .forms import NotesUploadForm


def extract_topics_from_text(text):
    """Simple topic extraction - can be enhanced with NLP"""
    sentences = text.split('. ')
    topics = [s.strip() for s in sentences[:5] if len(s.strip()) > 20]
    return ', '.join(topics)


@login_required
def upload_notes(request):
    if not request.user.is_student:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = NotesUploadForm(request.POST, request.FILES)
        if form.is_valid():
            notes = form.save(commit=False)
            notes.student = request.user.studentprofile
            
            # Read file and create summary
            try:
                file_content = request.FILES['uploaded_file'].read().decode('utf-8', errors='ignore')
                notes.summary = file_content[:500]  # First 500 chars as summary
                notes.important_topics = extract_topics_from_text(file_content)
            except:
                notes.summary = "Unable to process file"
                notes.important_topics = "N/A"
            
            notes.save()
            return redirect('notes_list')
    else:
        form = NotesUploadForm()
    return render(request, 'notes_analyzer/upload_notes.html', {'form': form})


@login_required
def notes_list(request):
    if not request.user.is_student:
        return redirect('dashboard')
    
    notes = NotesFile.objects.filter(student=request.user.studentprofile).order_by('-uploaded_at')
    context = {'notes': notes}
    return render(request, 'notes_analyzer/notes_list.html', context)


@login_required
def notes_detail(request, note_id):
    if not request.user.is_student:
        return redirect('dashboard')
    
    note = NotesFile.objects.get(id=note_id)
    if note.student != request.user.studentprofile:
        return redirect('dashboard')
    
    # Get VTU questions related to subject
    vtu_papers = VTUPaper.objects.filter(subject=note.subject)
    context = {'note': note, 'vtu_papers': vtu_papers}
    return render(request, 'notes_analyzer/notes_detail.html', context)
