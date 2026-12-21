#import <UIKit/UIKit.h>

// Настройки хранятся в com.n0.nodock (страница в Settings).
static BOOL n0Enabled(void) {
    CFPreferencesAppSynchronize(CFSTR("com.n0.nodock"));
    Boolean keyExists = false;
    Boolean enabled = CFPreferencesGetAppBooleanValue(CFSTR("Enabled"), CFSTR("com.n0.nodock"), &keyExists);
    return keyExists ? enabled : YES;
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
    if (n0Enabled()) {
        %orig(0.0);
    } else {
        %orig(alpha);
    }
}
- (void)layoutSubviews {
    %orig;
    if (n0Enabled()) {
        n0HideDockBackground(self);
    }
}
%end

%ctor {
    %init;
}
