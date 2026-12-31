from typing import Any
import collections.abc
import bisect

class Song:
  def __init__(self, title: str, seconds: int) -> None:
    self.title = title
    self.seconds = seconds

class Playlist(collections.abc.Sequence):
  def __init__(self, name: str, initial=None) -> None:
    self.name = name
    self._songs = [] if initial is None else sorted(initial)

  def __str__(self) -> str:
    output = []
    total_time = self._format_time(sum(map(lambda s:s.seconds, self._songs)))
    output.append(f"♫ {self.name} ({len(self)} songs, {total_time})")
    for count, song in enumerate(self._songs, 1):
      output.append(f" {count}. {song.title} ........ {self._format_time(song.seconds)}")
    return '\n'.join(output)

  def __getitem__(self, index: int) -> Any:
    return self._songs[index]

  def __len__(self) -> int:
    return len(self._songs)

  def add(self, inTitle: str, inSeconds: int):
    bisect.insort(self._songs, Song(inTitle, inSeconds), key=lambda s:s.title)

  @staticmethod
  def _format_time(seconds: int) -> str:
    m, s = divmod(seconds, 60)
    return f"{m}:{s:02d}"

def main() -> None:
  p = Playlist("Road Trip")
  for title, seconds in [("Intro", 95), ("Verse", 210), ("Outro", 65)]:
    p.add(title, seconds)
  print(p)
  print(f"Songs: {len(p)} | Last: {p[-1].title}")
  print(" → ".join(song.title for song in p[:2]))

if __name__ == "__main__":
  main()