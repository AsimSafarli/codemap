using Notes.Services;
using Notes.Models;

var builder = WebApplication.CreateBuilder(args);
builder.Services.AddSingleton<NoteService>();
var app = builder.Build();
app.MapGet("/notes", (NoteService s) => s.All());
app.MapPost("/notes", (NoteService s, Note n) => s.Add(n.Text));
app.Run();
