#!/usr/bin/env python3
# GhostCART3R-NumberToDetails - modified edition based on PhoneIntel (GPL-3.0)
from setuptools import setup, find_packages

setup(
    name='ghostcart3r-numbertodetails',
    version='1.0.0',
    description='Phone number information tool by GHOST CART3R.',
    author='GHOST CART3R',
    license='GPL-3.0',
    url='https://github.com/GhostCART3R/GhostCART3R-NumberToDetails',
    packages=find_packages(include=['ghostcart3r_numbertodetails', 'ghostcart3r_numbertodetails.src', 'ghostcart3r_numbertodetails.src.utils']),
    include_package_data=True,
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    install_requires=[
        'colorama==0.4.6',
        'phonenumbers==8.13.42',
        'requests==2.32.3',
        'beautifulsoup4==4.12.3',
    ],
    entry_points={
        'console_scripts': [
            'ghostcart3r-numbertodetails=ghostcart3r_numbertodetails.main:main',
        ],
    },
)
