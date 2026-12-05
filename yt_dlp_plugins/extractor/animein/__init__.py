from .animein import (
    AnimeinPlaylistIE,
    AnimeinSearchIE,
)

for _cls in (
    AnimeinPlaylistIE,
    AnimeinSearchIE,
):
    _cls.__module__ = 'yt_dlp_plugins.extractor.animein'
