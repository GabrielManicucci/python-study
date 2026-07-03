from . import create

def create_full_name(name: str, last_name: str) -> str:
    return create.create_name(name) + ' ' + create.create_name(last_name)