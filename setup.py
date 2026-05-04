from setuptools import setup, find_packages

def get_requirements(file_path):
    requirements = []
    with open(file_path) as f:
        requirements = f.read().splitlines()

        # remove editable install line if present
        if "-e ." in requirements:
            requirements.remove("-e .")

    return requirements


setup(
    name="mlproject",
    version="0.0.1",
    author="Vasundara Byreddy",
    author_email="bvasundarareddy@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt"),
)