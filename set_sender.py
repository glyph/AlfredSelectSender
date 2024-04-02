#!/Users/glyph/.virtualenvs/MacScripting/bin/python

from common import cached_senders_file, refresh_command
from appscript import app #, k
from appscript.reference import CommandError
from aem.aemsend import EventError
import sys

se = app("System Events")

def debugwrite(s: str) -> None:
    sys.stderr.write(f"{s}\n")
    sys.stderr.flush()

# sys.argv[1] will be sender

def notice(title: str, information: str) -> None:
    from AppKit import NSAlert, NSInformationalAlertStyle, NSApplication, NSApplicationActivationPolicyAccessory
    alert = NSAlert.alloc().init()
    alert.setMessageText_(title)
    alert.setInformativeText_(information)
    alert.setAlertStyle_(NSInformationalAlertStyle)
    app = NSApplication.sharedApplication()
    app.setActivationPolicy_(NSApplicationActivationPolicyAccessory)
    app.activateIgnoringOtherApps_(True)
    alert.runModal()

argument = sys.argv[1]

def main() -> None:
    # debugwrite("main waking up")
    try:
        from_button = se.application_processes['Mail'].windows[1].pop_up_buttons['From:']()
    except CommandError:
        notice("No Mail Composer",
               "Open Mail.app and have a composer window in the foreground.")
        return
    from_button.click()
    from_menu = from_button.menus[1]
    menu_items = from_menu.entire_contents()

    if argument == refresh_command:
        menu_texts = [each.title() for each in menu_items]
        from_menu.cancel()
        import json
        with open(cached_senders_file, "w") as f:
            json.dump(menu_texts, f)
    else:
        # debugwrite("menu items!")
        for idx, item in enumerate(menu_items):
            # debugwrite(f"{idx}: {item}")
            try:
                title = item.title()
            except (EventError, CommandError) as ee:
                debugwrite(f"ee: {ee}")
            if title == argument:
                item.click()
                # menu is gone, future things will be reference errors
                return

main()
