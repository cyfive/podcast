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
# along with Podcast. If not, see <https://www.gnu.org/licenses/>.

import podcast_rss as rss
import argparse
import logging
import sys
import os
import yaml
import cerberus

#static configuration
logging_format = '%(asctime)s %(levelname)s %(message)s'
#
config = {}
#
schema_validator = cerberus.Validator()
#
schema_files = {}
schema_files['config'] = 'schemas/config.yaml'
schema_files['item'] = 'schemas/item.yaml'
#
schemas = {}
# loading schemas
for key, schema_file in schema_files.items():
    if os.path.exists(schema_file):
        try:
            with open(schema_file, 'r') as schema_yaml:
                try:
                    schemas[key] = yaml.safe_load(schema_yaml)
                except yaml.YAMLError as yaml_error:
                    logging.error('File whith config schema is not valid yaml file')
                    logging.error(yaml_error)
                
                schema_yaml.close()
        except OSError as e:
            logging.error(e)

def get_settings():
    global args
    parser = argparse.ArgumentParser(description='Generate static RSS feed for podcast')
    parser.add_argument('-c', '--config', type=str, help='Path to main podcast config file', default='./podcast.yaml')
    parser.add_argument('--google', action='store_const', const=True, default=False, help='Use Google podcast scheme, default value: False')
    parser.add_argument('--apple', action='store_const', const=True, default=True, help='Use Apple iTunes podcast scheme, default value: True')
    
    args = parser.parse_args(sys.argv[1:])

    config['use_google'] = args.google
    config['use_apple'] = args.apple

    if os.path.exists(args.config):
        try:
            with open(args.config, 'r') as config_file:
                try:
                    config_yaml = yaml.safe_load(config_file)
                except yaml.YAMLError as yaml_error:
                    logging.error('Provided config is not valid yaml file')
                    logging.error(yaml_error)
                    sys.exit(2)
        except OSError as e:
            logging.error(e)
        #
        if not schema_validator.validate(config_yaml, schemas['config']):
            logging.error('Config file schema is not valid!')
            logging.error(str(schema_validator.errors))
            sys.exit(1)
        # check not required parameters
        # TODO: refactor to use predefined dict and loop
        if 'use_google' in config_yaml:
            config['use_google'] = config_yaml['use_google']
        #
        if 'use_apple' in config_yaml:
            config['use_apple'] = config_yaml['use_apple']
        #
        if 'items_path' in config_yaml:
            config['items_path'] = config_yaml['items_path']
        else:
            config['items_path'] = './' # default value
        #
        if 'items_mask' in config_yaml:
            config['items_mask'] = config_yaml['items_mask']
        else:
            config['items_mask'] = '*.yaml' # default value
    else:
        parser.print_help()

def print_usage():
    pass

def make_rss():
    pass

#def main():
#    get_settings()
#    pass


#new_rss = rss.PodcastRss()

#new_rss.add_channel(
#    title = 'test title',
#    owner = 'vasia@vasia.net',
#    author = 'Vasily V. Pupkin',
#    description = 'test description',
#    image = 'http://ya.ru/1.jpg',
#    language = 'ru_ru',
#    link = 'http://ya.ru/'
#)

#new_rss.add_item(
#    title = 'test item',
#    description = 'item description',
#    pubdate='Tue, 14 Mar 2017 12:00:00 GMT',
#    enclosure={
#        'url': 'http://ya.ru/s0e0.mp3',
#        'type': 'audio/mpeg',
#        'length': '0'
#    },
#    duration='0',
#    guid='{0000-0000-0000-0000}'
#)

#new_rss.write(output_file='1.xml')

if __name__ == '__main__':
    # start logging from default level, after reading config
    # switch to configured
    logging.basicConfig(level=logging.INFO, format=logging_format)
    get_settings()
    make_rss()
