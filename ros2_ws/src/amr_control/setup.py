from setuptools import setup
package_name = 'amr_control'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/bringup.launch.py'] if 'amr_control'=='amr_bringup' else []),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='you',
    maintainer_email='you@example.com',
    description='AMR demo package',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': ['move_square=amr_control.move_square:main']
    },
)