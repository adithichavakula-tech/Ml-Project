from setuptools import find_packages,setup
from typing import List
e='-e .'
def get_req(file_path:str)->List[str]:
    '''
    this returns list of requirememts
    '''
    requirements=[]
    with open(file_path) as file_Obj:
        requirements=file_Obj.readlines()
        requirements=[req.replace("\n","") for req in requirements]
        if e in requirements:
            requirements.remove(e)
    return requirements
setup(
    name='mlproject',
    version='0.0.1',
    author='test',
    author_email='adithichavakula@gmail.com',
    packages=find_packages(),
    install_requires=get_req('requirements.txt'))