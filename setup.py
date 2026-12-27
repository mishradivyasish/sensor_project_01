# setup.py is used to configure and package the Python project.
# It reads the required libraries from requirements.txt,
# identifies all packages in the project, and provides project metadata
# such as name, version, and author information for installation.
from setuptools import find_packages,setup 
from typing import List #typing helps us specify what types of values a function expects and returns. It makes code easier to understand but is not mandatory.
def get_requirements(file_path:str)->List[str]:#here str tells what argument is expected and List[str] tells what output is expected
    requirements=[]
    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        requirements=[req.replace('\n',"") for req in requirements]
    return requirements
setup(
    name='Fault detection',
    version='0.0.1',
    author='Divyasish',
    author_email='mishradivyasish@gmail.com',
    install_requirements=get_requirements('requirements.txt'),
    packages=find_packages()#find packages present in our project # Automatically finds all Python packages in the project for installation.

)