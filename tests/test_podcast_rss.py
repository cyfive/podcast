# This file is part of Podcast.
#
# Podcast is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# Podcast is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with Podcast.  If not, see <https://www.gnu.org/licenses/>.

import xml.etree.ElementTree as xml
import tempfile
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import podcast_rss

GP_NS = 'http://www.google.com/schemas/play-podcasts/1.0'
IT_NS = 'http://www.itunes.com/dtds/podcast-1.0.dtd'


def count_tag(root, tag):
    return len(list(root.iter(tag)))

def make_rss(google=False, apple=False, category=''):
    rss = podcast_rss.PodcastRss(google_scheme=google, apple_scheme=apple)
    rss.add_channel(
        title='Test Title',
        owner='Test Owner',
        author='Test Author',
        description='Test Description',
        image='http://example.com/image.jpg',
        language='en',
        link='http://example.com',
        category=category,
    )
    rss.add_item(
        title='Item 1',
        description='Item desc',
        pubdate='Mon, 01 Jan 2024 12:00:00 +0000',
        enclosure={'url': 'http://example.com/a.mp3', 'type': 'audio/mpeg', 'length': '12345'},
        duration='3600',
        guid='test-guid-1',
    )
    return rss

class TestPodcastRssGoogle:

    def test_namespace_present_when_enabled(self):
        rss = make_rss(google=True)
        root = rss.rss_feed
        assert root.get('xmlns:googleplay') == GP_NS

    def test_namespace_absent_when_disabled(self):
        rss = make_rss(google=False)
        root = rss.rss_feed
        assert root.get('xmlns:googleplay') is None

    def test_elements_present_when_enabled(self):
        rss = make_rss(google=True)
        root = rss.rss_feed
        assert count_tag(root, 'googleplay:owner') == 1
        assert count_tag(root, 'googleplay:author') == 1
        assert count_tag(root, 'googleplay:image') == 1

    def test_elements_absent_when_disabled(self):
        rss = make_rss(google=False)
        root = rss.rss_feed
        assert count_tag(root, 'googleplay:owner') == 0
        assert count_tag(root, 'googleplay:author') == 0
        assert count_tag(root, 'googleplay:image') == 0


class TestPodcastRssApple:

    def test_namespace_present_when_enabled(self):
        rss = make_rss(apple=True)
        root = rss.rss_feed
        assert root.get('xmlns:itunes') == IT_NS

    def test_namespace_absent_when_disabled(self):
        rss = make_rss(apple=False)
        root = rss.rss_feed
        assert root.get('xmlns:itunes') is None

    def test_channel_elements_present_when_enabled(self):
        rss = make_rss(apple=True, category='Technology')
        root = rss.rss_feed
        assert count_tag(root, 'itunes:author') == 1
        assert count_tag(root, 'itunes:image') == 1
        assert count_tag(root, 'itunes:category') == 1

    def test_channel_elements_absent_when_disabled(self):
        rss = make_rss(apple=False, category='Technology')
        root = rss.rss_feed
        assert count_tag(root, 'itunes:author') == 0
        assert count_tag(root, 'itunes:image') == 0
        assert count_tag(root, 'itunes:category') == 0

    def test_item_duration_present_when_enabled(self):
        rss = make_rss(apple=True)
        root = rss.rss_feed
        assert count_tag(root, 'itunes:duration') == 1

    def test_item_duration_absent_when_disabled(self):
        rss = make_rss(apple=False)
        root = rss.rss_feed
        assert count_tag(root, 'itunes:duration') == 0

    def test_category_omitted_when_empty(self):
        rss = make_rss(apple=True, category='')
        root = rss.rss_feed
        assert count_tag(root, 'itunes:category') == 0


class TestPodcastRssCore:

    def test_rss_version(self):
        rss = make_rss()
        root = rss.rss_feed
        assert root.get('version') == '2.0'

    def test_rss_image_element(self):
        rss = make_rss()
        root = rss.rss_feed
        img = root.find('.//image')
        assert img is not None
        assert img.find('url').text == 'http://example.com/image.jpg'
        assert img.find('title').text == 'Test Title'
        assert img.find('link').text == 'http://example.com'

    def test_channel_title(self):
        rss = make_rss()
        root = rss.rss_feed
        assert root.find('.//channel/title').text == 'Test Title'

    def test_item_title(self):
        rss = make_rss()
        root = rss.rss_feed
        assert root.find('.//item/title').text == 'Item 1'

    def test_write_creates_file(self):
        rss = make_rss()
        with tempfile.NamedTemporaryFile(suffix='.xml', delete=False) as f:
            tmp_path = f.name
        try:
            rss.write(tmp_path)
            assert os.path.exists(tmp_path)
            with open(tmp_path) as f:
                content = f.read()
            assert '<rss' in content
            assert '<channel>' in content
            assert '<item>' in content
        finally:
            os.unlink(tmp_path)
