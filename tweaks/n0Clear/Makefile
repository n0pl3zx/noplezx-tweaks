TARGET := iphone:clang:latest:15.0
THEOS_PACKAGE_SCHEME = rootless
INSTALL_TARGET_PROCESSES = SpringBoard

include $(THEOS)/makefiles/common.mk

TWEAK_NAME = n0Clear

n0Clear_FILES = Tweak.x
n0Clear_CFLAGS = -fobjc-arc

BUNDLE_NAME = n0ClearPrefs

n0ClearPrefs_FILES = prefs/RootListController.m
n0ClearPrefs_CFLAGS = -fobjc-arc
n0ClearPrefs_FRAMEWORKS = UIKit
n0ClearPrefs_PRIVATE_FRAMEWORKS = Preferences
n0ClearPrefs_INSTALL_PATH = /Library/PreferenceBundles
n0ClearPrefs_RESOURCE_DIRS = prefs/Resources

include $(THEOS_MAKE_PATH)/tweak.mk
include $(THEOS_MAKE_PATH)/bundle.mk
