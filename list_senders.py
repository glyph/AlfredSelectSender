#!/Users/glyph/.virtualenvs/MacScripting/bin/python

import sys
import os
import json
import dataclasses
from typing import Optional, Literal, Union, Iterable

from common import cached_senders_file, refresh_command

@dataclasses.dataclass
class Icon:
    type: Optional[Union[Literal["fileicon"], Literal["filetype"]]] = None


def item(title: str, arg: str, icon: Optional[Icon] = None, uid: Optional[str] = None, subtitle: Optional[str] = None) -> dict:
    result = {"title": title, "arg": arg}
    if uid is not None:
        result["uid"] = uid
    if subtitle is not None:
        result["subtitle"] = subtitle
    return result

def items(arg: str) -> Iterable[dict]:
    if os.path.exists(cached_senders_file):
        import json
        with open(cached_senders_file) as f:
            stuff = json.load(f)
        for each in stuff:
            yield item(
                "Select Sender: " + each,
                each,
            )
    yield item(
        "Refresh Senders", refresh_command,
        subtitle="Refresh all email senders by popping up the 'From:' menu."
    )

def main(arg: str) -> None:
    sys.stderr.write(f"main: {arg}\n")
    sys.stderr.flush()
    json.dump(
        dict(items=list(items(arg.casefold()))),
        sys.stdout
    )

main(sys.argv[1] if len(sys.argv) > 1 else "")
