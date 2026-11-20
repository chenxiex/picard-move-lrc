from pathlib import Path
from shutil import copystat, copyfileobj
from stat import S_ISREG
from weakref import WeakKeyDictionary


_source_paths = WeakKeyDictionary()


def enable(api):
    api.register_file_pre_save_processor(_remember_source)
    api.register_file_post_save_processor(_follow_audio)


def disable():
    _source_paths.clear()


def _remember_source(api, file):
    # A failed save has no post-save callback. The next attempt replaces this path.
    _source_paths[file] = Path(file.filename)


def _follow_audio(api, file):
    old_audio = _source_paths.pop(file, None)
    if old_audio is None:
        return

    source = old_audio.with_suffix(".lrc")
    target = Path(file.filename).with_suffix(".lrc")
    if source == target:
        return

    try:
        source_mode = source.lstat().st_mode
    except FileNotFoundError:
        return
    except OSError as error:
        api.logger.warning("Cannot inspect LRC %s: %s", source, error)
        return
    if not S_ISREG(source_mode):
        return

    try:
        _move_without_overwrite(source, target)
    except FileExistsError:
        api.logger.warning("LRC destination already exists: %s. Left %s in place.", target, source)
    except OSError as error:
        api.logger.warning("Cannot move LRC %s to %s: %s", source, target, error)
    else:
        api.logger.debug("Moved LRC %s to %s", source, target)


def _move_without_overwrite(source, target):
    # Exclusive creation protects existing lyrics even across concurrent writers.
    # Copying works across filesystems. Delete the source only after a complete copy.
    with source.open("rb") as lyrics:
        destination = target.open("xb")
        try:
            with destination:
                copyfileobj(lyrics, destination)
            copystat(source, target)
            source.unlink()
        except OSError:
            target.unlink()
            raise
