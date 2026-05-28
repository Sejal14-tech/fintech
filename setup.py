from setuptools import find_packages,setup
from typing import List

def get_requirements(path : str) -> List[str]:
    """
    this function will return the list of requirements
    """
    requirements = []
    with open(path) as file:
        requirements = file.readlines()
        requirements = [req.replace("\n","") for req in requirements] 
    if "-e ." in requirements:
        requirements.remove("-e .") 

    return requirements



setup(name = "fintech_project",
version = '0.0.1',
author = 'Sejal',
author_email = 'gsejal1411@gmail.com',
packages = find_packages(),
install_requires = get_requirements("requirements.txt")
)