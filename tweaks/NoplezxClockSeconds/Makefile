TARGET := iphone:clang:latest:15.0
THEOS_PACKAGE_SCHEME = rootless
INSTALL_TARGET_PROCESSES = SpringBoard

include $(THEOS)/makefiles/common.mk

TWEAK_NAME = NoplezxClockSeconds

NoplezxClockSeconds_FILES = Tweak.x
NoplezxClockSeconds_CFLAGS = -fobjc-arc

include $(THEOS_MAKE_PATH)/tweak.mk
