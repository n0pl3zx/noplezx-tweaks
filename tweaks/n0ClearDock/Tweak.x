#import <UIKit/UIKit.h>

// Настройки хранятся в com.n0.cleardock (страница в Settings).
static BOOL n0Enabled(void) {
    CFPreferencesAppSynchronize(CFSTR("com.n0.cleardock"));
    Boolean keyExists = false;
    Boolean enabled = CFPreferencesGetAppBooleanValue(CFSTR("Enabled"), CFSTR("com.n0.cleardock"), &keyExists);
    return keyExists ? enabled : YES;
}

static double n0BackgroundAlpha(void) {
    CFPreferencesAppSynchronize(CFSTR("com.n0.cleardock"));
    double value = 0.0;
    CFPropertyListRef v = CFPreferencesCopyAppValue(CFSTR("BackgroundAlpha"), CFSTR("com.n0.cleardock"));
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

// Прячем фоновые слои дока. Работает и с фонами, которые добавляют другие твики
// (FloatingDockXVI, Atria), потому что вызывается после их layout.
static void n0HideDockBackground(UIView *view) {
    for (UIView *sub in view.subviews) {
        NSString *name = [NSStringFromClass(sub.class) lowercaseString];
        if ([name containsString:@"background"] || [name containsString:@"backdrop"] || [name containsString:@"blur"]) {
            sub.alpha = 0.0;
            sub.hidden = YES;
        } else {
            n0HideDockBackground(sub);
        }
    }
}

@interface SBDockView : UIView
- (void)setBackgroundAlpha:(double)alpha;
@end

%hook SBDockView
- (void)setBackgroundAlpha:(double)alpha {
    if (!n0Enabled()) {
        %orig(alpha);
        return;
    }
    double configured = n0BackgroundAlpha();
    %orig(configured >= 0.999 ? alpha : alpha * configured);
}
- (void)layoutSubviews {
    %orig;
    if (n0Enabled() && n0BackgroundAlpha() < 0.05) {
        n0HideDockBackground(self);
    }
}
%end

%ctor {
    %init;
}
