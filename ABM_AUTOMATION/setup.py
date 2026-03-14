from setuptools import setup, find_packages

setup(
    name = 'abm_automation',
    version='1.0.0',
    description='IOT Alarm Automation and QA tools',
    author = 'Revathi',
    packages = find_packages(),
    install_requires = [
        'requests',
        'pytest',
    ],
)