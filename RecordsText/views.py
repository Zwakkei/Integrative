from django.shortcuts import render

from django.http import HttpResponse
from .models import TextRecord

def add_record(request):
    new_record = TextRecord.objects.create(
        content="Hello, Django! This record was inserted via the /add endpoint."
    )
    html = f"""
    <html><body>
    <h1>Record Added!</h1>
    <p><strong>ID:</strong> {new_record.pk}</p>
    <p><strong>Content:</strong> {new_record.content}</p>
    <p><strong>Created:</strong> {new_record.created_at}</p>
    <br>
    <a href="/add">Add Another</a> | <a href="/show">View All Records</a>
    </body></html>
    """
    return HttpResponse(html)

def show_records(request):
    records = TextRecord.objects.all()
    rows = "".join(
        f"<tr><td>{r.pk}</td><td>{r.content}</td><td>{r.created_at}</td></tr>"
        for r in records
    )
    html = f"""
    <html><body>
    <h1>All Records ({records.count()} total)</h1>
    <table border="1">
      <tr><th>ID</th><th>Content</th><th>Created At</th></tr>
      {rows}
    </table>
    <br><a href="/add">Add New Record</a>
    </body></html>
    """
    return HttpResponse(html)
