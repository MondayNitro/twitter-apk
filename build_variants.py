from apkmirror import Version
from utils import patch_apk

X_INCLUDES = [
    "Add ability to copy media link",
    "Block redirecting to X Lite",
    "Block update screen",
    "Bring back twitter",
    "Clear tracking params",
    "Control video auto scroll",
    "Custom download folder",
    "Custom share menu",
    "Custom sharing domain",
    "Customize Inline action Bar items",
    "Customize Navigation Bar items",
    "Customize explore tabs",
    "Customize profile tabs",
    "Customize search suggestions",
    "Customize search tab items",
    "Customize side bar items",
    "Customize timeline top bar",
    "Delete from database",
    "Disable auto timeline scroll on launch",
    "Disable chirp font",
    "Download patch",
    "Enable Undo Posts",
    "Fix 20 photos support",
    "Force enable translate",
    "Handle custom twitter links",
    "Hide Banner",
    "Hide FAB",
    "Hide promote button",
    "Hook feature flag",
    "Import/Export login token",
    "Legacy share links",
    "Native downloader",
    "Native reader mode",
    "Native translator",
    "No shortened URL",
    "Remove Ads",
    "Remove premium upsell",
    "Selectable Text",
    "Share Tweet as Image",
    "Show poll results",
    "Spoof client version",
    "Support external downloader",
]

PATCH_TABLE: dict[str, dict[str, list[str]]] = {
    "twitter": {
        "base": X_INCLUDES,
    }
}


def build_apks(latest_version: Version, app):
    apk = "big_file_merged.apk"
    patches = "bins/patches.mpp"
    cli = "bins/morphe-cli.jar"

    table = PATCH_TABLE[app.key]
    v = latest_version.version

    patch_apk(
        cli,
        patches,
        apk,
        apk_dir=app.name,
        includes=table["base"],
        out=f"{app.prefix}-xlite-v{v}.apk",
    )
