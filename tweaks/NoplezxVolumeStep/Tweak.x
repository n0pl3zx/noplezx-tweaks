#import <UIKit/UIKit.h>

@interface AVSystemController : NSObject
+ (instancetype)sharedSystemController;
- (void)changeVolumeByStep:(float)step;
@end

%hook AVSystemController
- (void)changeVolumeByStep:(float)step {
    // Шаг громкости в 4 раза меньше -> 64 деления вместо 16, плавнее регулировка
    %orig(step / 4.0);
}
%end

%ctor {
    %init;
}
