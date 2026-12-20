#import <UIKit/UIKit.h>

@interface SBDockView : UIView
- (void)setBackgroundAlpha:(double)alpha;
@end

%hook SBDockView
- (void)setBackgroundAlpha:(double)alpha {
    %orig(0.0); // фон дока полностью прозрачный
}
%end

%ctor {
    %init;
}
