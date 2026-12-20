#import <UIKit/UIKit.h>

// ЭКСПЕРИМЕНТАЛЬНЫЙ твик: класс статус-бара отличается между версиями iOS.
// Проверь на устройстве через FLEX, что setTimeString: существует на твоей iOS 15.x,
// иначе (%orig с другим форматом) часы могут сломаться.
@interface UIStatusBarTimeItemView : UIView
- (void)setTimeString:(id)string;
@end

%hook UIStatusBarTimeItemView
- (void)setTimeString:(id)string {
    NSDateFormatter *fmt = [[NSDateFormatter alloc] init];
    fmt.dateFormat = @"HH:mm:ss";
    %orig([fmt stringFromDate:[NSDate date]]);
}
%end

%ctor {
    %init;
}
