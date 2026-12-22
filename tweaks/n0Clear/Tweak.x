#import <UIKit/UIKit.h>
#import <spawn.h>

#define PREFS_DOMAIN CFSTR("com.n0.clear")

static BOOL n0Bool(NSString *key, BOOL def) {
    CFPreferencesAppSynchronize(PREFS_DOMAIN);
    Boolean exists = false;
    Boolean v = CFPreferencesGetAppBooleanValue((__bridge CFStringRef)key, PREFS_DOMAIN, &exists);
    return exists ? v : def;
}

static double n0DockAlpha(void) {
    CFPreferencesAppSynchronize(PREFS_DOMAIN);
    double value = 0.0;
    CFPropertyListRef v = CFPreferencesCopyAppValue(CFSTR("DockAlpha"), PREFS_DOMAIN);
    if (v) {
        if (CFGetTypeID(v) == CFNumberGetTypeID()) {
            CFNumberGetValue((CFNumberRef)v, kCFNumberDoubleType, &value);
        }
        CFRelease(v);
    }
    if (value < 0.0) value = 0.0;
    if (value > 1.0) value = 1.0;
    return value;
}

static void n0HideMatching(UIView *view, NSString *needle, int depth) {
    if (depth > 6) return;
    for (UIView *sub in view.subviews) {
        NSString *name = [NSStringFromClass(sub.class) lowercaseString];
        if ([name containsString:needle]) {
            sub.alpha = 0.0;
            sub.hidden = YES;
        } else {
            n0HideMatching(sub, needle, depth + 1);
        }
    }
}

@interface SBDockView : UIView
- (void)setBackgroundAlpha:(double)alpha;
@end

%hook SBDockView
- (void)setBackgroundAlpha:(double)alpha {
    if (!n0Bool(@"DockEnabled", YES)) {
        %orig(alpha);
        return;
    }
    double configured = n0DockAlpha();
    %orig(configured >= 0.999 ? alpha : alpha * configured);
}
- (void)layoutSubviews {
    %orig;
    if (n0Bool(@"DockEnabled", YES) && n0DockAlpha() < 0.05) {
        n0HideMatching(self, @"background", 0);
        n0HideMatching(self, @"backdrop", 0);
        n0HideMatching(self, @"blur", 0);
    }
}
%end

@interface SBIconView : UIView
@end

%hook SBIconView
- (void)layoutSubviews {
    %orig;
    if (n0Bool(@"HideLabels", YES)) {
        n0HideMatching(self, @"label", 0);
    }
    if (n0Bool(@"HideBadges", YES)) {
        n0HideMatching(self, @"badge", 0);
    }
}
%end

%ctor {
    %init;
}
