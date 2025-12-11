import os
from contextlib import contextmanager

class TemporaryCD:
    def __init__(self, new_path):
        self.new_path = new_path
        self.original_path =  None
        
    def __enter__(self):
        if not os.path.exists(self.new_path):
            raise FileNotFoundError(f'Dir {self.new_path} not found')
        elif not os.path.isdir(self.new_path):
            raise NotADirectoryError(f'{self.new_path} is not a dir')
        self.original_path = os.getcwd()
        os.chdir(self.new_path)
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        os.chdir(self.original_path)
        
        
        
        
# print('do', os.getcwd())
# with TemporaryCD("D:\my-project\oop"):
#     print('v', os.getcwd())
# print('posle', os.getcwd())

@contextmanager
def temporarry_cd(new_path):
    """
    context manager for changing the working dir
    
    """
    if not os.path.exists(new_path):
        raise FileNotFoundError(f"it {new_path} is not found")
    elif not os.path.isdir(new_path):
        raise NotADirectoryError(f"{new_path} is not a dir")
    original_path = os.getcwd()
    yield os.chdir(new_path)
    os.chdir(original_path)
    


with temporarry_cd("D:\my-project\oop"):
    print("work in:", os.getcwd())