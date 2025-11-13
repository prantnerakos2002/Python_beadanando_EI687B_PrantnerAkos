from dataclasses import dataclass

@dataclass
class PASeries:
    title: str
    year: int | None = None
    genre: str | None = None
    imdb_rating: float | None = None
    imdb_id: str | None = None
    seasons: int | None = None

    def pa_key(self):
        return f"{self.title} ({self.year})" if self.year else self.title
