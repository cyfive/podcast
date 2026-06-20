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
import glob
import yaml
import cerberus

logging_format = '%(asctime)s %(levelname)s %(message)s'

schema_validator = cerberus.Validator()
schemas = {}

for key, schema_file in {'config': 'schemas/config.yaml', 'item': 'schemas/item.yaml'}.items():
    if os.path.exists(schema_file):
        try:
            with open(schema_file, 'r') as schema_yaml:
                try:
                    schemas[key] = yaml.safe_load(schema_yaml)
                except yaml.YAMLError as yaml_error:
                    logging.error('File whith config schema is not valid yaml file')
                    logging.error(yaml_error)
        except OSError as e:
            logging.error(e)

def get_settings(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    parser = argparse.ArgumentParser(description='Generate static RSS feed for podcast')
    parser.add_argument('-c', '--config', type=str, help='Path to main podcast config file', default='./podcast.yaml')
    parser.add_argument('--google', action='store_const', const=True, default=False, help='Use Google podcast scheme, default value: False')
    parser.add_argument('--apple', action='store_const', const=True, default=True, help='Use Apple iTunes podcast scheme, default value: True')

    args = parser.parse_args(argv)

    if not os.path.exists(args.config):
        parser.print_help()
        return None

    config = {}
    config['use_google'] = args.google
    config['use_apple'] = args.apple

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
        sys.exit(1)

    if not schema_validator.validate(config_yaml, schemas['config']):
        logging.error('Config file schema is not valid!')
        logging.error(str(schema_validator.errors))
        sys.exit(1)

    config['channel'] = config_yaml['channel']

    defaults = {
        'items_path': ('./', os.path.expanduser),
        'items_mask': ('*.yaml', None),
        'rss_output': ('./out', os.path.expanduser),
        'rss_file': ('podcast.xml', None),
    }
    for key, (default, transform) in defaults.items():
        if key in config_yaml:
            value = config_yaml[key]
            config[key] = os.path.expanduser(value) if transform else value
        else:
            config[key] = default

    return config

def make_rss(config):
    new_rss = rss.PodcastRss(google_scheme=config['use_google'], apple_scheme=config['use_apple'])

    new_rss.add_channel(
       title = config['channel']['title'],
       owner = config['channel']['owner'],
       author = config['channel']['author'],
       description = config['channel']['description'],
       image = config['channel']['image'],
       language = config['channel']['language'],
       link = config['channel']['link'],
       category = config['channel'].get('category', '')
    )

    for item_filename in glob.glob(os.path.join(config['items_path'], config['items_mask'])):
        try:
            with open(item_filename, 'r') as item_file:
                try:
                    item_yaml = yaml.safe_load(item_file)
                except yaml.YAMLError as yaml_error:
                    logging.error('Provided config is not valid yaml file')
                    logging.error(yaml_error)
                    sys.exit(3)
        except OSError as e:
            logging.error(e)
            sys.exit(1)

        if not schema_validator.validate(item_yaml, schemas['item']):
            logging.error(f'Validation schema for {item_filename} failed')
            logging.error(str(schema_validator.errors))
            sys.exit(1)

        new_rss.add_item(
            title = item_yaml['title'],
            description = item_yaml['description'],
            pubdate=item_yaml['pubdate'].strftime('%a, %d %b %Y %H:%M:%S %z'),
            enclosure={
                'url': item_yaml['enclosure']['url'],
                'type': item_yaml['enclosure']['type'],
                'length': str(item_yaml['enclosure']['length'])
            },
            duration=str(item_yaml['duration']),
            guid=item_yaml['guid']
        )

    if not os.path.isdir(config['rss_output']):
        os.makedirs(name=config['rss_output'], exist_ok=False)

    new_rss.write(output_file=os.path.join(config['rss_output'], config['rss_file']))

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, format=logging_format)
    config = get_settings()
    if config:
        make_rss(config)
