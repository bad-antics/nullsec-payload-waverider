from setuptools import setup,find_packages
setup(name="nullsec-payload-waverider",version="2.0.0",author="bad-antics",description="WiFi Pineapple wave analysis payload",packages=find_packages(where="src"),package_dir={"":"src"},python_requires=">=3.8")
