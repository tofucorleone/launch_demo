from setuptools import setup
import os
from glob import glob

package_name = 'launch_demo'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
         glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    entry_points={
        'console_scripts': [
            'publisher = launch_demo.publisher:main',
            'subscriber = launch_demo.subscriber:main',
        ],
    },
)
