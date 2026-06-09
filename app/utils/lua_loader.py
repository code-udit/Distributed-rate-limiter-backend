from pathlib import Path


def load_lua_script(file_name: str):
    lua_path = (
        Path(__file__)
        .parent.parent
        / "lua"
        / file_name
    )

    with open(lua_path, "r") as file:
        return file.read()