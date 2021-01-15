import podcast_rss as rss

new_rss = rss.PodcastRss()

new_rss.add_channel(
    title = 'test title',
    owner = 'vasia@vasia.net',
    author = 'Vasily V. Pupkin',
    description = 'test description',
    image = 'http://ya.ru/1.jpg',
    language = 'ru_ru',
    link = 'http://ya.ru/'
)

new_rss.add_item(
    title = 'test item',
    description = 'item description',
    pubdate='Tue, 14 Mar 2017 12:00:00 GMT',
    enclosure={
        'url': 'http://ya.ru/s0e0.mp3',
        'type': 'audio/mpeg',
        'length': '0'
    },
    duration='0',
    guid='{0000-0000-0000-0000}'

)

new_rss.write(output_file='1.xml')

#if __name__ == 'main':
#