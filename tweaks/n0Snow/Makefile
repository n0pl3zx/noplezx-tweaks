TARGET := iphone:clang:latest:15.0
THEOS_PACKAGE_SCHEME = rootless
INSTALL_TARGET_PROCESSES = SpringBoard

include $(THEOS)/makefiles/common.mk

TWEAK_NAME = n0Snow

n0Snow_FILES = Tweak.x
n0Snow_CFLAGS = -fobjc-arc

BUNDLE_NAME = n0SnowPrefs

n0SnowPrefs_FILES = prefs/RootListController.m
n0SnowPrefs_CFLAGS = -fobjc-arc
n0SnowPrefs_FRAMEWORKS = UIKit
n0SnowPrefs_PRIVATE_FRAMEWORKS = Preferences
n0SnowPrefs_INSTALL_PATH = /Library/PreferenceBundles
n0SnowPrefs_RESOURCE_DIRS = prefs/Resources

include $(THEOS_MAKE_PATH)/tweak.mk
include $(THEOS_MAKE_PATH)/bundle.mk
