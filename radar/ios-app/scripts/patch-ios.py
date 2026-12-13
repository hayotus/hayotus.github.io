#!/usr/bin/env python3
"""Build oldidan iOS loyihani tayyorlash (GitHub macOS runner da ishlaydi):
- Info.plist: joylashuv ruxsati matnlari, fon rejimlari, eksport cheklovi
- AppIcon: assets/icon.png -> AppIcon.appiconset
- Splash: assets/splash.png -> Splash.imageset (3 fayl ham almashtiriladi)
"""
import plistlib
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / 'ios' / 'App' / 'App'
ASSETS = ROOT / 'assets'

plist_path = APP / 'Info.plist'
with open(plist_path, 'rb') as f:
    plist = plistlib.load(f)

plist['NSLocationWhenInUseUsageDescription'] = (
    'TLC Radar joylashuvingizni xaritada ko\u2019rsatish, aeroportlargacha '
    'ETA hisoblash va talab zonalarini topish uchun ishlatadi. '
    '(TLC Radar uses your location to show you on the map, calculate '
    'airport ETAs and find demand zones.)'
)
plist['NSLocationAlwaysAndWhenInUseUsageDescription'] = (
    'Haydash paytida ilova fonda bo\u2019lsa ham tezlik va ETA yangilanib '
    'turishi uchun joylashuv kerak. '
    '(Location is needed so speed and ETAs keep updating while you '
    'drive with the app in the background.)'
)
plist['UIBackgroundModes'] = ['location', 'remote-notification']
plist['ITSAppUsesNonExemptEncryption'] = False

with open(plist_path, 'wb') as f:
    plistlib.dump(plist, f)
print('Info.plist yangilandi:', plist_path)

icon_dst = APP / 'Assets.xcassets' / 'AppIcon.appiconset' / 'AppIcon-512@2x.png'
shutil.copyfile(ASSETS / 'icon.png', icon_dst)
print('Icon:', icon_dst)

splash_dir = APP / 'Assets.xcassets' / 'Splash.imageset'
for name in ('splash-2732x2732.png', 'splash-2732x2732-1.png',
             'splash-2732x2732-2.png'):
    shutil.copyfile(ASSETS / 'splash.png', splash_dir / name)
print('Splash:', splash_dir)
