# Commands

This module houses stand-alone commands that can be run from a command line interface.

## Creating a new command

Copy the following skel to a new command file such as `foobar.py`:

```python
from app import bootstrap

if __name__ == "__main__":
    print("This is my new command!")
```

## Running a command

On dev, you can `make shell` into a container and then run:

```bash
python -m app.commands.foobar
```
