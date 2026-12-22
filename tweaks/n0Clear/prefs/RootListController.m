#import "RootListController.h"
#import <spawn.h>

extern char **environ;

@interface n0ClearHeaderView : UIView
@end

@implementation n0ClearHeaderView
- (id)initWithSpecifier:(id)specifier {
    self = [super initWithFrame:CGRectMake(0, 0, [UIScreen mainScreen].bounds.size.width, 176)];
    if (self) {
        self.backgroundColor = [UIColor systemGroupedBackgroundColor];

        UIImageView *iconView = [[UIImageView alloc] initWithFrame:CGRectMake(0, 18, 76, 76)];
        iconView.center = CGPointMake(self.center.x, 56);
        iconView.layer.cornerRadius = 17;
        iconView.layer.masksToBounds = YES;
        iconView.contentMode = UIViewContentModeScaleAspectFill;
        NSBundle *bundle = [NSBundle bundleForClass:[n0ClearHeaderView class]];
        UIImage *icon = [UIImage imageNamed:@"n0Clear" inBundle:bundle compatibleWithTraitCollection:nil];
        iconView.image = icon;
        [self addSubview:iconView];

        UILabel *title = [[UILabel alloc] initWithFrame:CGRectMake(16, 104, self.bounds.size.width - 32, 30)];
        title.text = @"n0Clear";
        title.font = [UIFont systemFontOfSize:26 weight:UIFontWeightSemibold];
        title.textAlignment = NSTextAlignmentCenter;
        title.textColor = [UIColor labelColor];
        [self addSubview:title];

        UILabel *subtitle = [[UILabel alloc] initWithFrame:CGRectMake(16, 136, self.bounds.size.width - 32, 22)];
        subtitle.text = @"Чистый хоумскрин · версия 1.0.0";
        subtitle.font = [UIFont systemFontOfSize:14];
        subtitle.textAlignment = NSTextAlignmentCenter;
        subtitle.textColor = [UIColor secondaryLabelColor];
        [self addSubview:subtitle];
    }
    return self;
}
@end

@implementation n0ClearPrefsListController

- (id)specifiers {
    if (!_specifiers) {
        _specifiers = [self loadSpecifiersFromPlistName:@"Root" target:self];
    }
    return _specifiers;
}

- (UIView *)headerView {
    static n0ClearHeaderView *header = nil;
    if (!header) {
        header = [[n0ClearHeaderView alloc] initWithSpecifier:nil];
    }
    return header;
}

- (void)respring {
    pid_t pid;
    const char *argv[] = {"/bin/bash", "-c", "killall -9 SpringBoard", NULL};
    posix_spawn(&pid, argv[0], NULL, NULL, (char *const *)argv, environ);
}

@end
