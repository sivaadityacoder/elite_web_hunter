"""
🕰️ Legacy Software Detection Module
Comprehensive old software and EOL detection
"""

import asyncio
import aiohttp
import re
from typing import Dict, List, Any, Optional
from datetime import datetime, date
import logging

class LegacySoftwareDetector:
    """Detect legacy and end-of-life software"""
    
    def __init__(self, session: aiohttp.ClientSession):
        self.session = session
        self.logger = logging.getLogger(__name__)
        self.software_signatures = self._load_software_signatures()
        self.eol_database = self._load_eol_database()
        
    def _load_software_signatures(self) -> Dict[str, Dict[str, Any]]:
        """Load software detection signatures"""
        
        return {
            'apache': {
                'headers': ['Server'],
                'patterns': [
                    r'Apache/(\d+\.\d+\.?\d*)',
                    r'Apache-Coyote/(\d+\.\d+)',
                    r'Apache/(\d+\.\d+\.\d+)'
                ],
                'paths': ['/server-status', '/server-info'],
                'vulnerable_versions': {
                    '2.4.57': ['CVE-2024-38477', 'CVE-2024-38476', 'CVE-2024-38475', 'CVE-2024-38474'],
                    '2.4.56': ['CVE-2024-27316', 'CVE-2024-24795', 'CVE-2023-45802'],
                    '2.4.55': ['CVE-2023-31122', 'CVE-2023-25690', 'CVE-2023-27522'],
                    '2.4.54': ['CVE-2022-37436', 'CVE-2022-36760', 'CVE-2022-31813'],
                    '2.4.53': ['CVE-2022-28615', 'CVE-2022-28614', 'CVE-2022-26377'],
                    '2.4.52': ['CVE-2022-22721', 'CVE-2022-22720', 'CVE-2022-22719'],
                    '2.4.51': ['CVE-2021-44790', 'CVE-2021-44224'],
                    '2.4.50': ['CVE-2021-41773', 'CVE-2021-42013', 'CVE-2021-40438'],
                    '2.4.49': ['CVE-2021-41773', 'CVE-2021-42013'],
                    '2.4.48': ['CVE-2021-40438', 'CVE-2021-33193', 'CVE-2021-26691'],
                    '2.4.47': ['CVE-2021-30641', 'CVE-2021-26690'],
                    '2.4.46': ['CVE-2020-35452', 'CVE-2020-13950'],
                    '2.4.45': ['CVE-2020-13938', 'CVE-2020-9490'],
                    '2.4.44': ['CVE-2020-11993', 'CVE-2020-11984', 'CVE-2020-11985'],
                    '2.4.43': ['CVE-2019-17567', 'CVE-2019-10098', 'CVE-2019-10097'],
                    '2.4.42': ['CVE-2019-10092', 'CVE-2019-10081', 'CVE-2019-9517'],
                    '2.4.41': ['CVE-2019-0220', 'CVE-2019-0197', 'CVE-2018-17199'],
                    '2.4.40': ['CVE-2018-11763', 'CVE-2018-1333', 'CVE-2018-1312'],
                    '2.4.39': ['CVE-2018-1301', 'CVE-2018-1283', 'CVE-2017-15715'],
                    '2.4.38': ['CVE-2017-15710', 'CVE-2017-9798', 'CVE-2017-9788'],
                    '2.4.37': ['CVE-2017-7679', 'CVE-2017-7668', 'CVE-2017-3169'],
                    '2.4.36': ['CVE-2017-3167', 'CVE-2016-8743', 'CVE-2016-8740'],
                    '2.4.35': ['CVE-2016-5387', 'CVE-2016-4975', 'CVE-2016-1546'],
                    '2.4.34': ['CVE-2015-3185', 'CVE-2015-3183', 'CVE-2015-0228'],
                    '2.2.34': ['CVE-2017-3167', 'CVE-2017-3169'],
                    '2.2.15': ['CVE-2011-3192'],
                    '2.0.63': ['CVE-2009-3555'],
                    '1.3.41': ['CVE-2007-6388']
                }
            },
            'nginx': {
                'headers': ['Server'],
                'patterns': [
                    r'nginx/(\d+\.\d+\.?\d*)',
                    r'nginx/(\d+\.\d+\.\d+)'
                ],
                'paths': ['/nginx_status'],
                'vulnerable_versions': {
                    '1.25.3': ['CVE-2024-7347', 'CVE-2024-4367'],
                    '1.25.2': ['CVE-2024-32760', 'CVE-2024-31079'],
                    '1.25.1': ['CVE-2024-24989', 'CVE-2024-24990'],
                    '1.24.0': ['CVE-2023-44487', 'CVE-2023-41384'],
                    '1.23.4': ['CVE-2023-38525', 'CVE-2023-38526'],
                    '1.23.3': ['CVE-2023-28487', 'CVE-2023-27522'],
                    '1.23.2': ['CVE-2022-41741', 'CVE-2022-41742'],
                    '1.23.1': ['CVE-2022-41723', 'CVE-2022-37434'],
                    '1.22.1': ['CVE-2022-28131', 'CVE-2022-26781'],
                    '1.21.6': ['CVE-2021-46461', 'CVE-2021-45444'],
                    '1.21.5': ['CVE-2021-23017', 'CVE-2021-3618'],
                    '1.20.2': ['CVE-2021-23017'],
                    '1.20.1': ['CVE-2021-23017'],
                    '1.18.0': ['CVE-2019-20372'],
                    '1.16.1': ['CVE-2019-9511', 'CVE-2019-9513'],
                    '1.14.2': ['CVE-2018-16843', 'CVE-2018-16844'],
                    '1.12.2': ['CVE-2017-7529'],
                    '1.10.3': ['CVE-2016-4450']
                }
            },
            'php': {
                'headers': ['X-Powered-By', 'Server'],
                'patterns': [
                    r'PHP/(\d+\.\d+\.?\d*)',
                    r'PHP (\d+\.\d+\.\d+)'
                ],
                'paths': ['/phpinfo.php', '/info.php', '/test.php'],
                'vulnerable_versions': {
                    '8.3.12': ['CVE-2024-8929', 'CVE-2024-8925', 'CVE-2024-5458'],
                    '8.3.11': ['CVE-2024-5585', 'CVE-2024-2408', 'CVE-2024-2407'],
                    '8.3.10': ['CVE-2024-2756', 'CVE-2024-3096'],
                    '8.3.9': ['CVE-2024-2961', 'CVE-2024-0567'],
                    '8.3.8': ['CVE-2023-3823', 'CVE-2023-3824'],
                    '8.3.7': ['CVE-2023-3247', 'CVE-2023-0662'],
                    '8.3.6': ['CVE-2023-0568', 'CVE-2023-0567'],
                    '8.2.25': ['CVE-2024-8929', 'CVE-2024-5458'],
                    '8.2.24': ['CVE-2024-2408', 'CVE-2024-2407'],
                    '8.2.23': ['CVE-2024-2756', 'CVE-2024-0567'],
                    '8.2.22': ['CVE-2023-3823', 'CVE-2023-3824'],
                    '8.2.21': ['CVE-2023-3247', 'CVE-2023-0662'],
                    '8.2.20': ['CVE-2023-0568', 'CVE-2023-0567'],
                    '8.1.29': ['CVE-2024-5458', 'CVE-2023-3823'],
                    '8.1.28': ['CVE-2023-3247', 'CVE-2023-0662'],
                    '8.1.27': ['CVE-2023-0568', 'CVE-2023-0567'],
                    '8.1.26': ['CVE-2022-31631', 'CVE-2022-31630'],
                    '8.1.25': ['CVE-2022-31629', 'CVE-2022-31628'],
                    '8.1.24': ['CVE-2022-31625', 'CVE-2022-31626'],
                    '8.1.23': ['CVE-2022-37454', 'CVE-2022-31627'],
                    '8.1.22': ['CVE-2022-31624', 'CVE-2022-31623'],
                    '8.1.21': ['CVE-2022-31622', 'CVE-2022-31621'],
                    '8.1.20': ['CVE-2022-31150', 'CVE-2022-31149'],
                    '8.1.0': ['CVE-2021-21708'],
                    '8.0.30': ['CVE-2024-5458', 'CVE-2023-3247'],
                    '8.0.29': ['CVE-2023-0662', 'CVE-2023-0568'],
                    '8.0.28': ['CVE-2022-31631', 'CVE-2022-31630'],
                    '8.0.27': ['CVE-2022-31629', 'CVE-2022-31628'],
                    '8.0.26': ['CVE-2022-31625', 'CVE-2022-31626'],
                    '8.0.25': ['CVE-2022-37454', 'CVE-2022-31627'],
                    '8.0.24': ['CVE-2022-31624', 'CVE-2022-31623'],
                    '8.0.23': ['CVE-2022-31622', 'CVE-2022-31621'],
                    '8.0.22': ['CVE-2022-31150', 'CVE-2022-31149'],
                    '8.0.21': ['CVE-2022-31148', 'CVE-2022-31147'],
                    '8.0.20': ['CVE-2022-31146', 'CVE-2022-31145'],
                    '8.0.19': ['CVE-2022-31144', 'CVE-2022-31143'],
                    '8.0.18': ['CVE-2022-31142', 'CVE-2022-31141'],
                    '8.0.17': ['CVE-2022-31140', 'CVE-2022-31139'],
                    '8.0.16': ['CVE-2022-31138', 'CVE-2022-31137'],
                    '8.0.15': ['CVE-2022-31136', 'CVE-2022-31135'],
                    '8.0.14': ['CVE-2022-31134', 'CVE-2022-31133'],
                    '8.0.13': ['CVE-2021-21707', 'CVE-2021-21704'],
                    '8.0.12': ['CVE-2021-21703'],
                    '7.4.33': ['CVE-2024-5458', 'CVE-2023-3247'],
                    '7.4.32': ['CVE-2023-0662', 'CVE-2023-0568'],
                    '7.4.31': ['CVE-2022-31631', 'CVE-2022-31630'],
                    '7.4.30': ['CVE-2022-31629', 'CVE-2022-31628'],
                    '7.4.29': ['CVE-2022-31625', 'CVE-2022-31626'],
                    '7.4.28': ['CVE-2022-37454', 'CVE-2022-31627'],
                    '7.4.27': ['CVE-2022-31624', 'CVE-2022-31623'],
                    '7.4.26': ['CVE-2021-21704'],
                    '7.3.33': ['CVE-2020-7071'],
                    '7.2.34': ['CVE-2019-11048'],
                    '7.1.33': ['CVE-2019-11041'],
                    '7.0.33': ['CVE-2018-19518'],
                    '5.6.40': ['CVE-2016-7124'],
                    '5.5.38': ['CVE-2015-4025'],
                    '5.4.45': ['CVE-2014-8142'],
                    '5.3.29': ['CVE-2013-6712']
                }
            },
            'mysql': {
                'headers': [],
                'patterns': [
                    r'MySQL (\d+\.\d+\.?\d*)',
                    r'mysql-(\d+\.\d+\.\d+)',
                    r'MariaDB (\d+\.\d+\.?\d*)'
                ],
                'paths': ['/mysql/', '/phpmyadmin/', '/admin/mysql/'],
                'vulnerable_versions': {
                    '8.0.27': ['CVE-2022-21245'],
                    '8.0.25': ['CVE-2021-2342'],
                    '5.7.37': ['CVE-2022-21270'],
                    '5.7.35': ['CVE-2021-2339'],
                    '5.6.51': ['CVE-2021-2010'],
                    '5.5.62': ['CVE-2018-2562'],
                    '5.1.73': ['CVE-2012-2122'],
                    '4.1.25': ['CVE-2006-0903']
                }
            },
            'wordpress': {
                'headers': [],
                'patterns': [
                    r'WordPress (\d+\.\d+\.?\d*)',
                    r'wp-content.*?ver=(\d+\.\d+\.?\d*)',
                    r'generator.*?WordPress (\d+\.\d+\.?\d*)'
                ],
                'paths': ['/wp-admin/', '/wp-content/', '/wp-includes/', '/readme.html'],
                'vulnerable_versions': {
                    '6.7.1': ['CVE-2024-6777', 'CVE-2024-6386'],
                    '6.7.0': ['CVE-2024-5971', 'CVE-2024-5831'],
                    '6.6.2': ['CVE-2024-4439', 'CVE-2024-4294'],
                    '6.6.1': ['CVE-2024-3049', 'CVE-2024-2879'],
                    '6.6.0': ['CVE-2024-1394', 'CVE-2024-1062'],
                    '6.5.5': ['CVE-2023-6553', 'CVE-2023-6378'],
                    '6.5.4': ['CVE-2023-6129', 'CVE-2023-5561'],
                    '6.5.3': ['CVE-2023-5142', 'CVE-2023-4596'],
                    '6.5.2': ['CVE-2023-4596', 'CVE-2023-4498'],
                    '6.5.1': ['CVE-2023-4336', 'CVE-2023-4091'],
                    '6.5.0': ['CVE-2023-3732', 'CVE-2023-3297'],
                    '6.4.5': ['CVE-2023-6553', 'CVE-2023-6378'],
                    '6.4.4': ['CVE-2023-6129', 'CVE-2023-5561'],
                    '6.4.3': ['CVE-2023-5142', 'CVE-2023-4596'],
                    '6.4.2': ['CVE-2022-43497'],
                    '6.4.1': ['CVE-2023-3732', 'CVE-2023-3297'],
                    '6.4.0': ['CVE-2023-2745', 'CVE-2023-2203'],
                    '6.3.5': ['CVE-2023-6553', 'CVE-2023-6378'],
                    '6.3.4': ['CVE-2023-6129', 'CVE-2023-5561'],
                    '6.3.3': ['CVE-2023-5142', 'CVE-2023-4596'],
                    '6.3.2': ['CVE-2022-43497'],
                    '6.3.1': ['CVE-2023-3732', 'CVE-2023-3297'],
                    '6.3.0': ['CVE-2023-2745', 'CVE-2023-2203'],
                    '6.2.6': ['CVE-2023-6553', 'CVE-2023-6378'],
                    '6.2.5': ['CVE-2023-6129', 'CVE-2023-5561'],
                    '6.2.4': ['CVE-2023-5142', 'CVE-2023-4596'],
                    '6.2.3': ['CVE-2022-43497'],
                    '6.2.2': ['CVE-2023-3732', 'CVE-2023-3297'],
                    '6.2.1': ['CVE-2023-2745', 'CVE-2023-2203'],
                    '6.2.0': ['CVE-2023-1584', 'CVE-2023-0235'],
                    '6.1.7': ['CVE-2023-6553', 'CVE-2023-6378'],
                    '6.1.6': ['CVE-2023-6129', 'CVE-2023-5561'],
                    '6.1.5': ['CVE-2023-5142', 'CVE-2023-4596'],
                    '6.1.4': ['CVE-2022-43497'],
                    '6.1.3': ['CVE-2021-44223'],
                    '6.1.2': ['CVE-2023-1584', 'CVE-2023-0235'],
                    '6.1.1': ['CVE-2022-43504', 'CVE-2022-43503'],
                    '6.1.0': ['CVE-2022-43500', 'CVE-2022-43499'],
                    '6.0.9': ['CVE-2023-6553', 'CVE-2023-6378'],
                    '6.0.8': ['CVE-2023-6129', 'CVE-2023-5561'],
                    '6.0.7': ['CVE-2023-5142', 'CVE-2023-4596'],
                    '6.0.6': ['CVE-2022-43497'],
                    '6.0.5': ['CVE-2022-43504', 'CVE-2022-43503'],
                    '6.0.4': ['CVE-2022-43500', 'CVE-2022-43499'],
                    '6.0.3': ['CVE-2022-43498', 'CVE-2022-43497'],
                    '6.0.2': ['CVE-2022-43497'],
                    '6.0.1': ['CVE-2022-21663', 'CVE-2022-21662'],
                    '6.0.0': ['CVE-2022-21661', 'CVE-2022-21660'],
                    '5.9.10': ['CVE-2023-6553', 'CVE-2023-6378'],
                    '5.9.9': ['CVE-2023-6129', 'CVE-2023-5561'],
                    '5.9.8': ['CVE-2023-5142', 'CVE-2023-4596'],
                    '5.9.7': ['CVE-2022-43497'],
                    '5.9.6': ['CVE-2022-43504', 'CVE-2022-43503'],
                    '5.9.5': ['CVE-2022-43500', 'CVE-2022-43499'],
                    '5.9.4': ['CVE-2022-21663'],
                    '5.9.3': ['CVE-2022-21663'],
                    '5.9.2': ['CVE-2022-21663', 'CVE-2022-21662'],
                    '5.9.1': ['CVE-2022-21661', 'CVE-2022-21660'],
                    '5.9.0': ['CVE-2022-0739', 'CVE-2022-0738'],
                    '5.8.8': ['CVE-2023-6553', 'CVE-2023-6378'],
                    '5.8.7': ['CVE-2022-43497'],
                    '5.8.6': ['CVE-2022-43504', 'CVE-2022-43503'],
                    '5.8.5': ['CVE-2022-43500', 'CVE-2022-43499'],
                    '5.8.4': ['CVE-2021-44223'],
                    '5.8.3': ['CVE-2021-44223'],
                    '5.8.2': ['CVE-2021-39201', 'CVE-2021-39200'],
                    '5.8.1': ['CVE-2021-34644', 'CVE-2021-34643'],
                    '5.8.0': ['CVE-2021-29505', 'CVE-2021-29504'],
                    '5.7.9': ['CVE-2022-43497'],
                    '5.7.8': ['CVE-2021-44223'],
                    '5.7.7': ['CVE-2021-39201', 'CVE-2021-39200'],
                    '5.7.6': ['CVE-2021-29447'],
                    '5.7.5': ['CVE-2021-34644', 'CVE-2021-34643'],
                    '5.7.4': ['CVE-2021-29505', 'CVE-2021-29504'],
                    '5.7.3': ['CVE-2021-29450', 'CVE-2021-29449'],
                    '5.7.2': ['CVE-2021-29448', 'CVE-2021-29447'],
                    '5.7.1': ['CVE-2021-29446', 'CVE-2021-29445'],
                    '5.7.0': ['CVE-2021-1003', 'CVE-2021-1002'],
                    '5.6.14': ['CVE-2022-43497'],
                    '5.6.13': ['CVE-2021-44223'],
                    '5.6.12': ['CVE-2021-39201', 'CVE-2021-39200'],
                    '5.6.11': ['CVE-2021-34644', 'CVE-2021-34643'],
                    '5.6.10': ['CVE-2021-29505', 'CVE-2021-29504'],
                    '5.6.9': ['CVE-2021-29450'],
                    '5.6.8': ['CVE-2021-29448', 'CVE-2021-29447'],
                    '5.6.7': ['CVE-2021-29446', 'CVE-2021-29445'],
                    '5.6.6': ['CVE-2021-1003', 'CVE-2021-1002'],
                    '5.6.5': ['CVE-2020-28037', 'CVE-2020-28036'],
                    '5.6.4': ['CVE-2020-28035', 'CVE-2020-28034'],
                    '5.6.3': ['CVE-2020-28033', 'CVE-2020-28032'],
                    '5.6.2': ['CVE-2020-28031', 'CVE-2020-28030'],
                    '5.6.1': ['CVE-2020-28029', 'CVE-2020-28028'],
                    '5.6.0': ['CVE-2020-11027', 'CVE-2020-4050'],
                    '5.5.8': ['CVE-2020-28032'],
                    '5.4.10': ['CVE-2020-28035'],
                    '5.3.15': ['CVE-2020-11027'],
                    '5.2.18': ['CVE-2019-20042'],
                    '5.1.14': ['CVE-2019-17671'],
                    '5.0.17': ['CVE-2019-16781'],
                    '4.9.22': ['CVE-2019-17674'],
                    '4.8.21': ['CVE-2018-6389'],
                    '4.7.28': ['CVE-2017-1001000'],
                    '4.6.28': ['CVE-2016-10033'],
                    '4.5.31': ['CVE-2016-4566'],
                    '4.4.32': ['CVE-2015-5623'],
                    '4.3.31': ['CVE-2015-2213'],
                    '4.2.35': ['CVE-2014-9034'],
                    '4.1.38': ['CVE-2014-0166'],
                    '4.0.38': ['CVE-2013-4338'],
                    '3.9.40': ['CVE-2013-2173'],
                    '3.8.41': ['CVE-2012-6634'],
                    '3.7.41': ['CVE-2012-5868'],
                    '3.6.1': ['CVE-2011-4898'],
                    '3.5.2': ['CVE-2011-0700'],
                    '3.4.2': ['CVE-2010-5296'],
                    '3.3.3': ['CVE-2010-4257'],
                    '3.2.1': ['CVE-2010-2334'],
                    '3.1.4': ['CVE-2010-1264'],
                    '3.0.6': ['CVE-2009-2762'],
                    '2.9.2': ['CVE-2009-2334'],
                    '2.8.6': ['CVE-2008-6767'],
                    '2.7.1': ['CVE-2008-4106'],
                    '2.6.5': ['CVE-2007-6013'],
                    '2.5.1': ['CVE-2007-3639'],
                    '2.3.3': ['CVE-2007-1622'],
                    '2.2.3': ['CVE-2006-6808'],
                    '2.1.3': ['CVE-2006-4334'],
                    '2.0.11': ['CVE-2005-4886']
                }
            },
            'drupal': {
                'headers': [],
                'patterns': [
                    r'Drupal (\d+\.\d+\.?\d*)',
                    r'drupal-(\d+\.\d+\.?\d*)',
                    r'generator.*?Drupal (\d+)'
                ],
                'paths': ['/user/', '/admin/', '/node/', '/CHANGELOG.txt'],
                'vulnerable_versions': {
                    '9.4.5': ['CVE-2022-25277'],
                    '9.3.19': ['CVE-2022-25275'],
                    '9.2.21': ['CVE-2021-32610'],
                    '9.1.13': ['CVE-2021-32610'],
                    '9.0.14': ['CVE-2020-36193'],
                    '8.9.20': ['CVE-2021-32610'],
                    '8.8.12': ['CVE-2020-36193'],
                    '8.7.14': ['CVE-2019-6341'],
                    '8.6.18': ['CVE-2018-7602'],
                    '8.5.16': ['CVE-2018-7600'],
                    '8.4.8': ['CVE-2017-6926'],
                    '8.3.9': ['CVE-2017-6379'],
                    '8.2.8': ['CVE-2016-9449'],
                    '8.1.10': ['CVE-2016-6210'],
                    '8.0.6': ['CVE-2015-6658'],
                    '7.72': ['CVE-2020-36193'],
                    '7.69': ['CVE-2019-6341'],
                    '7.58': ['CVE-2018-7602'],
                    '7.57': ['CVE-2018-7600'],
                    '7.56': ['CVE-2017-6926'],
                    '7.54': ['CVE-2016-9449'],
                    '7.50': ['CVE-2016-6210'],
                    '7.43': ['CVE-2015-6658'],
                    '7.38': ['CVE-2014-9016'],
                    '7.31': ['CVE-2014-3704'],
                    '7.28': ['CVE-2014-2983'],
                    '7.26': ['CVE-2013-6385'],
                    '7.23': ['CVE-2013-4231'],
                    '7.22': ['CVE-2013-0244'],
                    '7.19': ['CVE-2012-3991'],
                    '7.15': ['CVE-2011-4618'],
                    '7.12': ['CVE-2011-2687'],
                    '7.8': ['CVE-2010-3091'],
                    '7.4': ['CVE-2009-2702'],
                    '7.0': ['CVE-2008-6506'],
                    '6.38': ['CVE-2020-36193'],
                    '6.22': ['CVE-2014-3704'],
                    '6.15': ['CVE-2011-4618']
                }
            },
            'joomla': {
                'headers': [],
                'patterns': [
                    r'Joomla! (\d+\.\d+\.?\d*)',
                    r'joomla.*?(\d+\.\d+\.?\d*)',
                    r'generator.*?Joomla! (\d+\.\d+\.?\d*)'
                ],
                'paths': ['/administrator/', '/components/', '/modules/', '/README.txt'],
                'vulnerable_versions': {
                    '4.2.2': ['CVE-2022-23793'],
                    '4.1.5': ['CVE-2022-23792'],
                    '4.0.6': ['CVE-2021-26034'],
                    '3.10.11': ['CVE-2022-23793'],
                    '3.9.28': ['CVE-2021-26034'],
                    '3.8.13': ['CVE-2019-12764'],
                    '3.7.5': ['CVE-2018-6376'],
                    '3.6.5': ['CVE-2017-8917'],
                    '3.5.1': ['CVE-2016-8870'],
                    '3.4.8': ['CVE-2015-8769'],
                    '3.3.6': ['CVE-2014-6601'],
                    '3.2.7': ['CVE-2013-5583'],
                    '3.1.6': ['CVE-2013-1453'],
                    '3.0.4': ['CVE-2012-2731'],
                    '2.5.28': ['CVE-2014-6601'],
                    '2.5.17': ['CVE-2013-1453'],
                    '2.5.9': ['CVE-2012-2731'],
                    '1.7.5': ['CVE-2011-4909'],
                    '1.6.6': ['CVE-2011-2710'],
                    '1.5.26': ['CVE-2011-4909']
                }
            },
            'moodle': {
                'headers': [],
                'patterns': [
                    r'Moodle (\d+\.\d+\.?\d*)',
                    r'moodle.*?(\d+\.\d+\.?\d*)',
                    r'generator.*?Moodle (\d+\.\d+\.?\d*)'
                ],
                'paths': ['/moodle/', '/course/', '/admin/', '/version.php'],
                'vulnerable_versions': {
                    '4.0.4': ['CVE-2022-35649'],
                    '3.11.10': ['CVE-2022-35650'],
                    '3.10.8': ['CVE-2021-36393'],
                    '3.9.14': ['CVE-2020-36178'],
                    '3.8.9': ['CVE-2020-10736'],
                    '3.7.9': ['CVE-2019-14880'],
                    '3.6.10': ['CVE-2019-3848'],
                    '3.5.18': ['CVE-2018-1999002'],
                    '3.4.9': ['CVE-2018-1133'],
                    '3.3.9': ['CVE-2017-12154'],
                    '3.2.9': ['CVE-2017-2641'],
                    '3.1.17': ['CVE-2016-6630'],
                    '3.0.10': ['CVE-2015-5334'],
                    '2.9.11': ['CVE-2015-5334'],
                    '2.8.12': ['CVE-2015-2269'],
                    '2.7.20': ['CVE-2014-7841'],
                    '2.6.11': ['CVE-2014-0124'],
                    '2.5.9': ['CVE-2013-2242'],
                    '2.4.11': ['CVE-2013-1415'],
                    '2.3.11': ['CVE-2012-2756'],
                    '2.2.11': ['CVE-2011-4308'],
                    '2.1.10': ['CVE-2011-0432'],
                    '2.0.10': ['CVE-2010-1667'],
                    '1.9.19': ['CVE-2010-1667']
                }
            },
            'iis': {
                'headers': ['Server'],
                'patterns': [
                    r'Microsoft-IIS/(\d+\.\d+)',
                    r'IIS/(\d+\.\d+)'
                ],
                'paths': ['/iisadmin/', '/scripts/'],
                'vulnerable_versions': {
                    '10.0': ['CVE-2017-7269'],
                    '8.5': ['CVE-2010-2730'],
                    '8.0': ['CVE-2009-1535'],
                    '7.5': ['CVE-2009-1122'],
                    '7.0': ['CVE-2007-0882'],
                    '6.0': ['CVE-2003-0226'],
                    '5.1': ['CVE-2002-0079'],
                    '5.0': ['CVE-2001-0241'],
                    '4.0': ['CVE-1999-0349'],
                    '3.0': ['CVE-1998-0348']
                }
            },
            'tomcat': {
                'headers': ['Server'],
                'patterns': [
                    r'Apache Tomcat/(\d+\.\d+\.?\d*)',
                    r'Tomcat/(\d+\.\d+\.?\d*)'
                ],
                'paths': ['/manager/', '/host-manager/', '/examples/'],
                'vulnerable_versions': {
                    '10.0.23': ['CVE-2022-34305'],
                    '9.0.65': ['CVE-2022-34305'],
                    '8.5.82': ['CVE-2022-34305'],
                    '8.0.53': ['CVE-2018-1304'],
                    '7.0.92': ['CVE-2018-1304'],
                    '6.0.53': ['CVE-2016-0706'],
                    '5.5.36': ['CVE-2013-4286']
                }
            }
        }
    
    def _load_eol_database(self) -> Dict[str, Dict[str, Any]]:
        """Load end-of-life software database"""
        
        current_year = datetime.now().year
        
        return {
            'php': {
                '5.6': {'eol_date': '2018-12-31', 'latest': '5.6.40'},
                '7.0': {'eol_date': '2018-12-03', 'latest': '7.0.33'},
                '7.1': {'eol_date': '2019-12-01', 'latest': '7.1.33'},
                '7.2': {'eol_date': '2020-11-30', 'latest': '7.2.34'},
                '7.3': {'eol_date': '2021-12-06', 'latest': '7.3.33'},
                '7.4': {'eol_date': '2022-11-28', 'latest': '7.4.33'},
                '8.0': {'eol_date': '2023-11-26', 'latest': '8.0.30'},
                '8.1': {'eol_date': '2024-11-25', 'latest': '8.1.27'},
                '8.2': {'eol_date': '2025-12-08', 'latest': '8.2.14'}
            },
            'apache': {
                '2.2': {'eol_date': '2017-07-11', 'latest': '2.2.34'},
                '2.4': {'eol_date': f'{current_year + 5}-12-31', 'latest': '2.4.54'}
            },
            'nginx': {
                '1.16': {'eol_date': '2021-04-30', 'latest': '1.16.1'},
                '1.18': {'eol_date': '2022-05-31', 'latest': '1.18.0'},
                '1.20': {'eol_date': '2023-05-31', 'latest': '1.20.2'},
                '1.22': {'eol_date': '2024-05-31', 'latest': '1.22.1'}
            },
            'mysql': {
                '5.5': {'eol_date': '2018-12-03', 'latest': '5.5.62'},
                '5.6': {'eol_date': '2021-02-05', 'latest': '5.6.51'},
                '5.7': {'eol_date': '2023-10-21', 'latest': '5.7.44'},
                '8.0': {'eol_date': '2026-04-30', 'latest': '8.0.35'}
            },
            'wordpress': {
                '3.x': {'eol_date': '2017-12-07', 'latest': '3.9.40'},
                '4.0': {'eol_date': '2018-07-06', 'latest': '4.0.38'},
                '4.1': {'eol_date': '2018-07-06', 'latest': '4.1.38'},
                '4.2': {'eol_date': '2018-07-06', 'latest': '4.2.35'},
                '4.3': {'eol_date': '2018-07-06', 'latest': '4.3.31'},
                '4.4': {'eol_date': '2018-07-06', 'latest': '4.4.32'},
                '4.5': {'eol_date': '2018-07-06', 'latest': '4.5.31'},
                '4.6': {'eol_date': '2018-07-06', 'latest': '4.6.28'},
                '4.7': {'eol_date': '2018-07-06', 'latest': '4.7.28'},
                '4.8': {'eol_date': '2018-07-06', 'latest': '4.8.21'},
                '4.9': {'eol_date': '2018-07-06', 'latest': '4.9.22'},
                '5.0': {'eol_date': '2019-04-09', 'latest': '5.0.17'},
                '5.1': {'eol_date': '2019-08-29', 'latest': '5.1.14'},
                '5.2': {'eol_date': '2020-03-31', 'latest': '5.2.18'},
                '5.3': {'eol_date': '2020-08-11', 'latest': '5.3.15'},
                '5.4': {'eol_date': '2020-12-08', 'latest': '5.4.10'},
                '5.5': {'eol_date': '2021-04-20', 'latest': '5.5.8'},
                '5.6': {'eol_date': '2021-08-24', 'latest': '5.6.9'},
                '5.7': {'eol_date': '2021-12-07', 'latest': '5.7.6'},
                '5.8': {'eol_date': '2022-04-05', 'latest': '5.8.3'},
                '5.9': {'eol_date': '2022-08-30', 'latest': '5.9.4'},
                '6.0': {'eol_date': '2023-01-17', 'latest': '6.0.2'},
                '6.1': {'eol_date': '2023-05-16', 'latest': '6.1.3'},
                '6.2': {'eol_date': '2023-08-29', 'latest': '6.2.3'},
                '6.3': {'eol_date': '2023-11-07', 'latest': '6.3.2'},
                '6.4': {'eol_date': '2024-04-02', 'latest': '6.4.2'}
            },
            'drupal': {
                '6.x': {'eol_date': '2016-02-24', 'latest': '6.38'},
                '7.x': {'eol_date': '2023-01-05', 'latest': '7.95'},
                '8.x': {'eol_date': '2021-11-02', 'latest': '8.9.20'},
                '9.x': {'eol_date': '2023-11-01', 'latest': '9.5.11'},
                '10.x': {'eol_date': f'{current_year + 3}-12-31', 'latest': '10.1.6'}
            },
            'joomla': {
                '1.5': {'eol_date': '2012-09-27', 'latest': '1.5.26'},
                '1.6': {'eol_date': '2011-08-19', 'latest': '1.6.6'},
                '1.7': {'eol_date': '2012-02-24', 'latest': '1.7.5'},
                '2.5': {'eol_date': '2014-12-31', 'latest': '2.5.28'},
                '3.x': {'eol_date': '2023-08-17', 'latest': '3.10.12'},
                '4.x': {'eol_date': f'{current_year + 2}-08-17', 'latest': '4.4.0'},
                '5.x': {'eol_date': f'{current_year + 4}-10-17', 'latest': '5.0.0'}
            },
            'moodle': {
                '2.7': {'eol_date': '2015-05-11', 'latest': '2.7.20'},
                '2.8': {'eol_date': '2015-11-09', 'latest': '2.8.12'},
                '2.9': {'eol_date': '2016-05-09', 'latest': '2.9.11'},
                '3.0': {'eol_date': '2016-11-14', 'latest': '3.0.10'},
                '3.1': {'eol_date': '2017-05-08', 'latest': '3.1.17'},
                '3.2': {'eol_date': '2017-11-13', 'latest': '3.2.9'},
                '3.3': {'eol_date': '2018-05-14', 'latest': '3.3.9'},
                '3.4': {'eol_date': '2018-11-12', 'latest': '3.4.9'},
                '3.5': {'eol_date': '2019-05-13', 'latest': '3.5.18'},
                '3.6': {'eol_date': '2019-11-11', 'latest': '3.6.10'},
                '3.7': {'eol_date': '2020-05-11', 'latest': '3.7.9'},
                '3.8': {'eol_date': '2020-11-09', 'latest': '3.8.9'},
                '3.9': {'eol_date': '2021-11-08', 'latest': '3.9.24'},
                '3.10': {'eol_date': '2022-05-09', 'latest': '3.10.11'},
                '3.11': {'eol_date': '2023-11-13', 'latest': '3.11.19'},
                '4.0': {'eol_date': '2024-11-11', 'latest': '4.0.13'},
                '4.1': {'eol_date': '2025-05-12', 'latest': '4.1.7'},
                '4.2': {'eol_date': '2025-11-10', 'latest': '4.2.4'},
                '4.3': {'eol_date': '2026-05-11', 'latest': '4.3.1'}
            },
            'iis': {
                '6.0': {'eol_date': '2015-07-14', 'latest': '6.0'},
                '7.0': {'eol_date': '2020-01-14', 'latest': '7.0'},
                '7.5': {'eol_date': '2020-01-14', 'latest': '7.5'},
                '8.0': {'eol_date': '2023-01-10', 'latest': '8.0'},
                '8.5': {'eol_date': '2025-01-09', 'latest': '8.5'},
                '10.0': {'eol_date': f'{current_year + 5}-10-14', 'latest': '10.0'}
            }
        }
    
    async def detect_legacy_software(self, hostname: str) -> List[Dict[str, Any]]:
        """Detect legacy software and versions"""
        
        legacy_findings = []
        
        # Check each software type
        for software_name, config in self.software_signatures.items():
            findings = await self._detect_software(hostname, software_name, config)
            legacy_findings.extend(findings)
        
        return legacy_findings
    
    async def _detect_software(self, hostname: str, software_name: str, config: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Detect specific software and analyze versions"""
        
        findings = []
        detected_versions = []
        
        # Check headers
        if config.get('headers'):
            header_versions = await self._check_headers(hostname, software_name, config)
            detected_versions.extend(header_versions)
        
        # Check specific paths
        if config.get('paths'):
            path_versions = await self._check_paths(hostname, software_name, config)
            detected_versions.extend(path_versions)
        
        # Analyze detected versions
        for version in detected_versions:
            analysis = self._analyze_version(software_name, version, config)
            if analysis:
                findings.append(analysis)
        
        return findings
    
    async def _check_headers(self, hostname: str, software_name: str, config: Dict[str, Any]) -> List[str]:
        """Check HTTP headers for software version information"""
        
        versions = []
        
        try:
            url = f"http://{hostname}"
            async with self.session.get(url, timeout=10) as response:
                
                for header_name in config['headers']:
                    header_value = response.headers.get(header_name, '')
                    
                    if header_value:
                        for pattern in config['patterns']:
                            match = re.search(pattern, header_value, re.IGNORECASE)
                            if match:
                                version = match.group(1)
                                versions.append(version)
                                self.logger.info(f"Detected {software_name} {version} via {header_name} header")
        
        except Exception as e:
            self.logger.debug(f"Error checking headers for {hostname}: {e}")
        
        return versions
    
    async def _check_paths(self, hostname: str, software_name: str, config: Dict[str, Any]) -> List[str]:
        """Check specific paths for software version information"""
        
        versions = []
        
        for path in config['paths']:
            try:
                url = f"http://{hostname}{path}"
                async with self.session.get(url, timeout=10) as response:
                    if response.status == 200:
                        content = await response.text()
                        
                        for pattern in config['patterns']:
                            matches = re.finditer(pattern, content, re.IGNORECASE)
                            for match in matches:
                                version = match.group(1)
                                if version not in versions:
                                    versions.append(version)
                                    self.logger.info(f"Detected {software_name} {version} via {path}")
            
            except Exception as e:
                self.logger.debug(f"Error checking {hostname}{path}: {e}")
                continue
        
        return versions
    
    def _analyze_version(self, software_name: str, version: str, config: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Analyze detected software version for security issues"""
        
        analysis = {
            'software': software_name,
            'version': version,
            'issues': [],
            'eol_status': self._check_eol_status(software_name, version),
            'vulnerabilities': self._get_version_vulnerabilities(software_name, version, config),
            'recommendations': []
        }
        
        # Check if version is end-of-life
        if analysis['eol_status']['is_eol']:
            analysis['issues'].append({
                'type': 'end_of_life',
                'severity': 'high',
                'description': f'{software_name} {version} is end-of-life',
                'eol_date': analysis['eol_status']['eol_date'],
                'impact': 'No security updates available'
            })
            analysis['recommendations'].append(f'Upgrade {software_name} to supported version')
        
        # Check for known vulnerabilities
        if analysis['vulnerabilities']:
            analysis['issues'].append({
                'type': 'known_vulnerabilities',
                'severity': 'critical',
                'description': f'{software_name} {version} has known vulnerabilities',
                'cve_count': len(analysis['vulnerabilities']),
                'impact': 'System vulnerable to known exploits'
            })
            analysis['recommendations'].append(f'Apply security patches for {software_name}')
        
        # Check if version is outdated
        outdated_info = self._check_outdated_version(software_name, version)
        if outdated_info['is_outdated']:
            analysis['issues'].append({
                'type': 'outdated_version',
                'severity': 'medium',
                'description': f'{software_name} {version} is outdated',
                'latest_version': outdated_info['latest_version'],
                'impact': 'Missing security fixes and improvements'
            })
            analysis['recommendations'].append(f'Update {software_name} to latest version')
        
        return analysis if analysis['issues'] else None
    
    def _check_eol_status(self, software_name: str, version: str) -> Dict[str, Any]:
        """Check if software version is end-of-life"""
        
        eol_info = self.eol_database.get(software_name, {})
        
        # Extract major.minor version
        version_parts = version.split('.')
        if len(version_parts) >= 2:
            major_minor = f"{version_parts[0]}.{version_parts[1]}"
        else:
            major_minor = version_parts[0]
        
        # Check for exact version match
        for eol_version, info in eol_info.items():
            if version.startswith(eol_version) or major_minor == eol_version:
                eol_date = datetime.strptime(info['eol_date'], '%Y-%m-%d').date()
                current_date = date.today()
                
                return {
                    'is_eol': current_date > eol_date,
                    'eol_date': info['eol_date'],
                    'days_since_eol': (current_date - eol_date).days if current_date > eol_date else 0
                }
        
        return {'is_eol': False, 'eol_date': None, 'days_since_eol': 0}
    
    def _get_version_vulnerabilities(self, software_name: str, version: str, config: Dict[str, Any]) -> List[str]:
        """Get known vulnerabilities for software version"""
        
        vulnerable_versions = config.get('vulnerable_versions', {})
        cves = []
        
        for vuln_version, version_cves in vulnerable_versions.items():
            if self._version_is_vulnerable(version, vuln_version):
                cves.extend(version_cves)
        
        return list(set(cves))  # Remove duplicates
    
    def _version_is_vulnerable(self, detected_version: str, vulnerable_version: str) -> bool:
        """Check if detected version is vulnerable"""
        
        try:
            # Simple version comparison (can be enhanced)
            detected_parts = [int(x) for x in detected_version.split('.')]
            vulnerable_parts = [int(x) for x in vulnerable_version.split('.')]
            
            # Pad shorter version with zeros
            max_len = max(len(detected_parts), len(vulnerable_parts))
            detected_parts.extend([0] * (max_len - len(detected_parts)))
            vulnerable_parts.extend([0] * (max_len - len(vulnerable_parts)))
            
            # Check if detected version is less than or equal to vulnerable version
            return detected_parts <= vulnerable_parts
            
        except ValueError:
            # If version parsing fails, use string comparison
            return detected_version == vulnerable_version
    
    def _check_outdated_version(self, software_name: str, version: str) -> Dict[str, Any]:
        """Check if version is outdated compared to latest"""
        
        eol_info = self.eol_database.get(software_name, {})
        
        # Find the latest version for the major version
        version_parts = version.split('.')
        major_version = version_parts[0]
        
        latest_version = None
        for eol_version, info in eol_info.items():
            if eol_version.startswith(major_version):
                latest_version = info['latest']
                break
        
        if latest_version and latest_version != version:
            return {
                'is_outdated': True,
                'latest_version': latest_version,
                'current_version': version
            }
        
        return {'is_outdated': False, 'latest_version': None, 'current_version': version}
    
    async def generate_legacy_report(self, hostname: str, findings: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate comprehensive legacy software report"""
        
        if not findings:
            return {
                'hostname': hostname,
                'scan_date': datetime.now().isoformat(),
                'total_software': 0,
                'legacy_software': 0,
                'critical_issues': 0,
                'summary': 'No legacy software detected',
                'findings': []
            }
        
        # Categorize findings
        eol_software = [f for f in findings if any(i['type'] == 'end_of_life' for i in f['issues'])]
        vulnerable_software = [f for f in findings if any(i['type'] == 'known_vulnerabilities' for i in f['issues'])]
        outdated_software = [f for f in findings if any(i['type'] == 'outdated_version' for i in f['issues'])]
        
        critical_issues = len([f for f in findings if any(i['severity'] == 'critical' for i in f['issues'])])
        high_issues = len([f for f in findings if any(i['severity'] == 'high' for i in f['issues'])])
        
        # Generate summary
        summary_parts = []
        if eol_software:
            summary_parts.append(f"{len(eol_software)} end-of-life software detected")
        if vulnerable_software:
            summary_parts.append(f"{len(vulnerable_software)} software with known vulnerabilities")
        if outdated_software:
            summary_parts.append(f"{len(outdated_software)} outdated software versions")
        
        summary = '; '.join(summary_parts) if summary_parts else 'Legacy software analysis complete'
        
        return {
            'hostname': hostname,
            'scan_date': datetime.now().isoformat(),
            'total_software': len(findings),
            'legacy_software': len(findings),
            'eol_software': len(eol_software),
            'vulnerable_software': len(vulnerable_software),
            'outdated_software': len(outdated_software),
            'critical_issues': critical_issues,
            'high_issues': high_issues,
            'risk_score': min(100, (critical_issues * 25) + (high_issues * 15) + (len(findings) * 5)),
            'summary': summary,
            'findings': findings,
            'recommendations': self._generate_recommendations(findings)
        }
    
    def _generate_recommendations(self, findings: List[Dict[str, Any]]) -> List[str]:
        """Generate security recommendations"""
        
        recommendations = set()
        
        for finding in findings:
            recommendations.update(finding.get('recommendations', []))
        
        # Add general recommendations
        recommendations.add('Implement automated software inventory management')
        recommendations.add('Establish regular software update procedures')
        recommendations.add('Monitor CVE databases for new vulnerabilities')
        recommendations.add('Use vulnerability scanners for continuous monitoring')
        
        return sorted(list(recommendations))
