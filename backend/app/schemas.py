from typing import Literal

from pydantic import BaseModel

MediaType = Literal["movie", "tv"]


class MediaBrief(BaseModel):
    id: int
    media_type: MediaType
    title: str
    poster_path: str | None = None


class NewGameResponse(BaseModel):
    start: MediaBrief
    target: MediaBrief


class DailyGameResponse(BaseModel):
    """Same payload as a new game, plus what makes it *the* game of the day."""

    date: str
    number: int
    """Which daily puzzle number this is — shown in the share text."""
    level: str = "buff"
    """Today's difficulty level — drawn at random each day."""
    par: int
    """Shortest possible chain length in moves, over the pool graph."""
    next_in_seconds: int
    start: MediaBrief
    target: MediaBrief


class CastMember(BaseModel):
    person_id: int
    name: str
    character: str
    order: int
    profile_path: str | None = None
    is_director: bool = False
    episode_count: int | None = None
    """Series only: episodes this person appeared in across the whole run."""
    popularity: float | None = None
    """TMDb's popularity score for the person — used to pick recognisable links."""


class MediaCastResponse(BaseModel):
    media_type: MediaType
    media_id: int
    cast: list[CastMember]
    """The main cast — what the picker shows first and what the pool graph links on."""
    more_cast: list[CastMember] = []
    """Everyone else worth finding by search (recurring and guest players)."""
    directors: list[CastMember] = []


class CreditItem(BaseModel):
    media_id: int
    media_type: MediaType
    title: str
    character: str
    episode_count: int | None = None
    poster_path: str | None = None
    release_date: str | None = None
    vote_average: float | None = None
    vote_count: int | None = None
    is_animation: bool = False


class ActorCreditsResponse(BaseModel):
    person_id: int
    credits: list[CreditItem]


class SolutionStep(BaseModel):
    """One hop: the shared actor, and the title they lead to."""

    actor: CastMember
    media: MediaBrief


class SolutionResponse(BaseModel):
    """A worked answer, shown when the player gives up."""

    start: MediaBrief
    steps: list[SolutionStep]
    hops: int


class MCQRoundResponse(BaseModel):
    """Multiple-choice 'guess the title from the cast' round — the answer is sent
    openly, just like SolutionResponse; the client controls the reveal progress."""

    options: list[MediaBrief]
    answer: MediaBrief
    cast: list[CastMember]
