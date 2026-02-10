from setuptools import setup, find_packages

setup(
    name="platform-lib",          # pip name (dash OK)
    version="1.0.0",
    packages=find_packages(),     # will now find platform_lib
)
