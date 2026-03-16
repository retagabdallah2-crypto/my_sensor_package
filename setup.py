from setuptools import find_packages, setup

package_name = 'my_sensor_package'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='retag',
    maintainer_email='retag@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'talker1 = my_sensor_package.sensor1:main',
             'talker2 = my_sensor_package.sensor2:main',
             'talker3 = my_sensor_package.sensor3:main',
            'listener = my_sensor_package.subscriber:main',

        ],
    },
)
