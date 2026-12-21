TARGET := iphone:clang:latest:15.0
THEOS_PACKAGE_SCHEME = rootless
INSTALL_TARGET_PROCESSES = SpringBoard

include $(THEOS)/makefiles/common.mk

TWEAK_NAME = n0NoDock

n0NoDock_FILES = Tweak.x
n0NoDock_CFLAGS = -fobjc-arc

include $(THEOS_MAKE_PATH)/tweak.mk
