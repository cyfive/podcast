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

class PodcastRss:
    def __init__(self, google_scheme = True, apple_scheme = True):
        self.google_scheme = google_scheme
        self.apple_scheme = apple_scheme

        rss_attrib = {'version': '2.0'}
        if self.google_scheme:
            rss_attrib['xmlns:googleplay'] = 'http://www.google.com/schemas/play-podcasts/1.0'
        if self.apple_scheme:
            rss_attrib['xmlns:itunes'] = 'http://www.itunes.com/dtds/podcast-1.0.dtd'
        self.rss_feed = xml.Element("rss", attrib=rss_attrib)


    def add_channel(self, title, owner, author, description, image, language, link, category=''):
        self.channel = xml.Element('channel')
        self.rss_feed.append(self.channel)
        
        channel_title = xml.SubElement(self.channel, "title")
        channel_title.text = title

        if self.google_scheme:
            channel_owner = xml.SubElement(self.channel, "googleplay:owner")
            channel_owner.text = owner

            channel_author = xml.SubElement(self.channel, "googleplay:author")
            channel_author.text = owner

            channel_image = xml.SubElement(self.channel, "googleplay:image")
            channel_image.set('href', image)

        if self.apple_scheme:
            channel_author_itunes = xml.SubElement(self.channel, "itunes:author")
            channel_author_itunes.text = author

            channel_image_itunes = xml.SubElement(self.channel, "itunes:image")
            channel_image_itunes.set('href', image)

            if category:
                channel_category = xml.SubElement(self.channel, "itunes:category")
                channel_category.set('text', category)

        channel_description = xml.SubElement(self.channel, "description")
        channel_description.text = description

        channel_language = xml.SubElement(self.channel, "language")
        channel_language.text = language

        channel_image_rss = xml.SubElement(self.channel, "image")
        image_url = xml.SubElement(channel_image_rss, "url")
        image_url.text = image
        image_title = xml.SubElement(channel_image_rss, "title")
        image_title.text = title
        image_link = xml.SubElement(channel_image_rss, "link")
        image_link.text = link

        channel_link = xml.SubElement(self.channel, "link")
        channel_link.text = link

    def add_item(self, title, description, pubdate, enclosure, duration, guid):
        item = xml.Element('item')
        self.channel.append(item)

        item_title = xml.SubElement(item, "title")
        item_title.text = title

        item_description = xml.SubElement(item, "description")
        item_description.text = description

        item_pubdate = xml.SubElement(item, "pubDate")
        item_pubdate.text = pubdate

        item_enclosure = xml.SubElement(item, "enclosure")
        item_enclosure.set('url', enclosure['url'])
        item_enclosure.set('type', enclosure['type'])
        item_enclosure.set('length', enclosure['length'])
        #item_enclosure.text = enclosure

        if self.apple_scheme:
            item_duration = xml.SubElement(item, "itunes:duration")
            item_duration.text = duration

        item_guid = xml.SubElement(item, 'guid')
        item_guid.set('isPermaLink', 'false')
        item_guid.text = guid

    def write(self, output_file):
        rss_tree = xml.ElementTree(self.rss_feed)
        rss_tree.write(output_file)

