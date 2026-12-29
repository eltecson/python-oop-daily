# Playlist

### Task:

Write a `Playlist` class that holds songs (title and length in seconds).

### Requirements:

- `add()` appends a song
- `len()`, `for` loops and `p[-1]` work on the playlist itself
- `__str__` shows name, song count and total time
- Numbered list with dot leaders and `m:ss` times

---

### Input:

```python
p = Playlist("Road Trip")
for title, seconds in [("Intro", 95), ("Verse", 210), ("Outro", 65)]:
  p.add(title, seconds)
print(p)
print(f"Songs: {len(p)} | Last: {p[-1].title}")
print(" → ".join(song.title for song in p[:2]))
```

### Output:

```python
♫ Road Trip (3 songs, 6:10)
 1. Intro ........ 1:35
 2. Verse ........ 3:30
 3. Outro ........ 1:05
Songs: 3 | Last: Outro
Intro → Verse
```

---

> *Try solving it before checking [my code](./playlist.py)*
