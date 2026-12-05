# SPDX-License-Identifier: GPL-3.0-or-later
#
#  Copyright (C) 2026  Asep5K
#
import itertools
from collections.abc import Iterator
from typing import Any

from yt_dlp.extractor.common import SearchInfoExtractor
from yt_dlp.utils import ExtractorError, str_to_int

from .common import AnimeinBaseIE as Animein


class AnimeinPlaylistIE(Animein):
    """ASEP SIGMA LMAO"""

    IE_DESC = 'custom extractor for animeinweb.com'
    IE_NAME = Animein.IE_NAME
    _VALID_URL = Animein.ANIMEIN_BASE_URL_RE % r'(?P<id>\d+)$'
    _TESTS = [  # noqa
        {
            'url': 'https://animeinweb.com/anime/6307',
            'info_dict': {
                'display_id': '6307',
                'title': 'Tsue to Tsurugi no Wistoria Season 2',
                'description': 'Season ke-2 dari Tsue to Tsurugi no Wistoria',
                'view_count': '73554',
                'id': '6307',
                'playlist_mincount': 3,
            },
            'params': {'skip_download': True},
        },
        {
            'url': 'https://animeinweb.com/anime/1280',
            'info_dict': {
                'display_id': '1280',
                'title': 'Black Clover',
                'description': 'Asta dan Yuno ditinggalkan di gereja yang sama pada hari yang sama. Dibesarkan bersama sebagai anak-anak, mereka mengetahui tentang “Raja Penyihir”—gelar yang diberikan kepada penyihir terkuat di kerajaan—dan berjanji bahwa mereka akan bersaing satu sama lain untuk memperebutkan posisi Raja Penyihir berikutnya. Namun, saat mereka tumbuh dewasa, perbedaan mencolok di antara mereka menjadi jelas. Sementara Yuno mampu menggunakan sihir dengan kekuatan dan kontrol yang luar biasa, Asta tidak dapat menggunakan sihir sama sekali dan berusaha mati-matian untuk membangkitkan kekuatannya dengan berlatih secara fisik.\r\n\r\nSaat mereka mencapai usia 15 tahun, Yuno dianugerahi Grimoire yang spektakuler dengan semanggi berdaun empat, sementara Asta tidak menerima apa pun. Namun, segera setelah itu, Yuno diserang oleh seseorang bernama Lebuty, yang tujuan utamanya adalah untuk mendapatkan Grimoire milik Yuno. Asta mencoba melawan Lebuty, tetapi dia kalah. Meski tanpa harapan dan di ambang kekalahan, dia menemukan kekuatan untuk melanjutkan saat mendengar suara Yuno. Melepaskan emosi batinnya dalam kemarahan, Asta menerima Grimoire semanggi lima daun, sebuah "Black Clover" memberinya kekuatan yang cukup untuk mengalahkan Lebuty. Beberapa hari kemudian, kedua sahabat itu pergi ke dunia luar, keduanya mencari tujuan yang sama—untuk menjadi Raja Penyihir!',
                'view_count': '4944043',
                'id': '1280',
                'playlist_count': 170,
            },
            'params': {'skip_download': True},
        },
    ]

    def _real_extract(self, url: str) -> dict[str, Any]:
        anime_id = self._match_id(url)
        anime_data = self._get_anime_info(anime_id)
        return self.playlist_result(
            entries=self._yield_entries(anime_id, anime_data),  # type: ignore
            playlist_id=anime_id,
            display_id=anime_id,
            playlist_title=anime_data.get('title'),  # type: ignore
            plalist_description=anime_data.get('synopsis'),  # type: ignore
            view_count=str_to_int(anime_data.get('views')),  # type: ignore
        )


class AnimeinSearchIE(SearchInfoExtractor, Animein):
    IE_DESC = 'animeinweb Search'
    IE_NAME = Animein.IE_NAME + ':search'
    _SEARCH_KEY = r'animein(?:web(?:search)?|search)?'  # opsional animein, animeinweb, animeinsearch, animeinwebsearch

    def _search_results(self, query: str) -> Iterator[dict[str, Any]]:
        for page_num in itertools.count(0):
            if not (anime_list := self._search_anime(query, page_num)):
                if page_num == 0:
                    """Error, jika page == 0 dan tidak menemukan daftar anime,
                    loh kan mana tau nanti di page 1 ada daftar anime nya?,
                    halah nyangkem, gawe'o extractor dewe su"""
                    raise ExtractorError(f'No anime found with the title: {query!r}', expected=True)
                break  # break, jika page > 0 dan sudah tidak menemukan daftar anime lagi!

            for anime in anime_list:
                yield self.url_result(
                    url=f'https://animeinweb.com/anime/{anime.get("id")}',
                    ie=AnimeinPlaylistIE.ie_key(),
                    video_id=anime.get('id'),
                    video_title=anime.get('title'),
                )
