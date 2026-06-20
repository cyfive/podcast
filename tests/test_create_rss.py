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

import os
import sys
import shutil
import tempfile
import xml.etree.ElementTree as xml
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import create_rss

GP_NS = 'http://www.google.com/schemas/play-podcasts/1.0'
IT_NS = 'http://www.itunes.com/dtds/podcast-1.0.dtd'


def count_tag(root, tag):
    return len(list(root.iter(tag)))
TEST_CONFIG = os.path.join(os.path.dirname(__file__), '..', 'test_data', 'test_config.yaml')
TEST_ARGV = ['-c', TEST_CONFIG]


class TestCreateRssIntegration:

    def test_make_rss_creates_file(self):
        cfg = create_rss.get_settings(argv=TEST_ARGV)
        out_dir = tempfile.mkdtemp()
        try:
            cfg['rss_output'] = out_dir
            cfg['rss_file'] = 'test.xml'
            create_rss.make_rss(cfg)
            out_path = os.path.join(out_dir, 'test.xml')
            assert os.path.exists(out_path)
            tree = xml.parse(out_path)
            root = tree.getroot()
            assert root.get('version') == '2.0'
        finally:
            shutil.rmtree(out_dir)

    def test_channel_values_from_test_config(self):
        cfg = create_rss.get_settings(argv=TEST_ARGV)
        out_dir = tempfile.mkdtemp()
        try:
            cfg['rss_output'] = out_dir
            cfg['rss_file'] = 'test.xml'
            create_rss.make_rss(cfg)
            tree = xml.parse(os.path.join(out_dir, 'test.xml'))
            root = tree.getroot()
            assert root.find('.//channel/title').text == 'test channel'
            assert root.find('.//channel/description').text == 'test descriprion'
            assert root.find('.//channel/link').text == 'http://localhost/'
            assert root.find('.//channel/language').text == 'ru'
        finally:
            shutil.rmtree(out_dir)

    def test_items_loaded_from_test_data(self):
        cfg = create_rss.get_settings(argv=TEST_ARGV)
        out_dir = tempfile.mkdtemp()
        try:
            cfg['rss_output'] = out_dir
            cfg['rss_file'] = 'test.xml'
            create_rss.make_rss(cfg)
            tree = xml.parse(os.path.join(out_dir, 'test.xml'))
            root = tree.getroot()
            items = root.findall('.//item')
            assert len(items) == 5
        finally:
            shutil.rmtree(out_dir)

    def test_google_namespace_when_enabled(self):
        cfg = create_rss.get_settings(argv=TEST_ARGV)
        cfg['use_google'] = True
        out_dir = tempfile.mkdtemp()
        try:
            cfg['rss_output'] = out_dir
            cfg['rss_file'] = 'test.xml'
            create_rss.make_rss(cfg)
            tree = xml.parse(os.path.join(out_dir, 'test.xml'))
            root = tree.getroot()
            assert count_tag(root, '{%s}owner' % GP_NS) == 1
        finally:
            shutil.rmtree(out_dir)

    def test_googleplay_image_has_href(self):
        cfg = create_rss.get_settings(argv=TEST_ARGV)
        cfg['use_google'] = True
        out_dir = tempfile.mkdtemp()
        try:
            cfg['rss_output'] = out_dir
            cfg['rss_file'] = 'test.xml'
            create_rss.make_rss(cfg)
            tree = xml.parse(os.path.join(out_dir, 'test.xml'))
            root = tree.getroot()
            imgs = list(root.iter('{%s}image' % GP_NS))
            assert len(imgs) == 1
            assert imgs[0].get('href') == 'http://localhost/image.jpg'
        finally:
            shutil.rmtree(out_dir)

    def test_rss_image_element_present(self):
        cfg = create_rss.get_settings(argv=TEST_ARGV)
        out_dir = tempfile.mkdtemp()
        try:
            cfg['rss_output'] = out_dir
            cfg['rss_file'] = 'test.xml'
            create_rss.make_rss(cfg)
            tree = xml.parse(os.path.join(out_dir, 'test.xml'))
            root = tree.getroot()
            img = root.find('.//image')
            assert img is not None
            assert img.find('url').text == 'http://localhost/image.jpg'
        finally:
            shutil.rmtree(out_dir)

    def test_get_settings_returns_config_with_test_data(self):
        cfg = create_rss.get_settings(argv=TEST_ARGV)
        assert cfg is not None
        assert cfg['channel']['title'] == 'test channel'
        assert cfg['items_path'] == './test_data/items'
        assert cfg['items_mask'] == '*.yaml'
        assert cfg['rss_output'] == './out'
        assert cfg['rss_file'] == 'rss.xml'


