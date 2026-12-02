"""
I want to stop running xdg-open aftery every submission, so this seemed like the best workaround
"""

import aocd
import aocd.post

_original_submit = aocd.post.submit


def submit_without_reopen(*args, **kwargs):
    kwargs.setdefault("reopen", False)
    return _original_submit(*args, **kwargs)


aocd.post.submit = submit_without_reopen
aocd._impartial_submit = submit_without_reopen
