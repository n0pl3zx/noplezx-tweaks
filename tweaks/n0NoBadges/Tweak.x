#import <UIKit/UIKit.h>

@interface SBIconView : UIView
@end

static void n0HideMatching(UIView *view, NSString *needle, int depth) {
    if (depth > 5) return;
    for (UIView *sub in view.subviews) {
        NSString *name = [NSStringFromClass(sub.class) lowercaseString];
        if ([name containsString:needle]) {
            sub.hidden = YES;
            sub.alpha = 0.0;
        } else {
            n0HideMatching(sub, needle, depth + 1);
        }
    }
}

%hook SBIconView
- (void)layoutSubviews {
    %orig;
    n0HideMatching(self, @"badge", 0);
}
%end
