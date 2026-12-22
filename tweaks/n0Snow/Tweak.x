#import <UIKit/UIKit.h>
#import <QuartzCore/QuartzCore.h>

#define PREFS_DOMAIN CFSTR("com.n0.snow")

static BOOL n0Bool(NSString *key, BOOL def) {
    CFPreferencesAppSynchronize(PREFS_DOMAIN);
    Boolean exists = false;
    Boolean v = CFPreferencesGetAppBooleanValue((__bridge CFStringRef)key, PREFS_DOMAIN, &exists);
    return exists ? v : def;
}

static double n0Number(NSString *key, double def) {
    CFPreferencesAppSynchronize(PREFS_DOMAIN);
    double value = def;
    CFPropertyListRef v = CFPreferencesCopyAppValue((__bridge CFStringRef)key, PREFS_DOMAIN);
    if (v) {
        if (CFGetTypeID(v) == CFNumberGetTypeID()) {
            CFNumberGetValue((CFNumberRef)v, kCFNumberDoubleType, &value);
        }
        CFRelease(v);
    }
    return value;
}

@interface n0SnowView : UIView
@property (nonatomic, strong) CAEmitterLayer *emitter;
@property (nonatomic, strong) CAEmitterCell *cell;
- (void)refreshSettings;
@end

@implementation n0SnowView

- (id)initWithFrame:(CGRect)frame {
    self = [super initWithFrame:frame];
    if (self) {
        self.userInteractionEnabled = NO;
        self.backgroundColor = [UIColor clearColor];
        self.opaque = NO;

        UIGraphicsBeginImageContextWithOptions(CGSizeMake(24, 24), NO, 0);
        CGContextRef ctx = UIGraphicsGetCurrentContext();
        CGContextSetFillColorWithColor(ctx, [UIColor whiteColor].CGColor);
        CGContextFillEllipseInRect(ctx, CGRectMake(3, 3, 18, 18));
        UIImage *dot = UIGraphicsGetImageFromCurrentImageContext();
        UIGraphicsEndImageContext();

        _emitter = [CAEmitterLayer layer];
        _emitter.emitterShape = kCAEmitterLayerLine;
        _emitter.renderMode = kCAEmitterLayerUnordered;

        _cell = [CAEmitterCell emitterCell];
        _cell.contents = (__bridge id)dot.CGImage;
        _cell.birthRate = 6.0;
        _cell.lifetime = 14.0;
        _cell.lifetimeRange = 6.0;
        _cell.velocity = 70.0;
        _cell.velocityRange = 40.0;
        _cell.yAcceleration = 12.0;
        _cell.xAcceleration = 4.0;
        _cell.scale = 0.22;
        _cell.scaleRange = 0.25;
        _cell.scaleSpeed = -0.02;
        _cell.spin = 0.6;
        _cell.spinRange = 2.0;
        _cell.color = [UIColor whiteColor].CGColor;
        _cell.alphaSpeed = -0.05;

        _emitter.emitterCells = @[_cell];
        [self.layer addSublayer:_emitter];
        [self refreshSettings];
    }
    return self;
}

- (void)layoutSubviews {
    [super layoutSubviews];
    _emitter.frame = self.bounds;
    _emitter.emitterPosition = CGPointMake(self.bounds.size.width / 2.0, -12);
    _emitter.emitterSize = CGSizeMake(self.bounds.size.width, 1);
}

- (void)refreshSettings {
    BOOL enabled = n0Bool(@"SnowEnabled", YES);
    double density = n0Number(@"Density", 50.0);
    double speed = n0Number(@"Speed", 100.0);
    if (density < 0) density = 0;
    if (density > 100) density = 100;
    if (speed < 0) speed = 0;
    if (speed > 300) speed = 300;
    _cell.birthRate = enabled ? (density / 100.0) * 22.0 : 0.0;
    _cell.velocity = 45.0 + speed * 0.8;
    _cell.velocityRange = 25.0 + speed * 0.3;
    self.hidden = !enabled;
}

@end

static n0SnowView *n0SnowInstance = nil;
static void n0LogReport(NSString *message);

static void n0AttachSnow(void) {
    if (n0SnowInstance && n0SnowInstance.superview) {
        [n0SnowInstance refreshSettings];
        return;
    }
    UIWindow *window = nil;
    for (UIScene *scene in [UIApplication sharedApplication].connectedScenes) {
        if (![scene isKindOfClass:[UIWindowScene class]]) continue;
        UIWindowScene *ws = (UIWindowScene *)scene;
        if (ws.activationState == UISceneActivationStateForegroundActive) {
            window = ws.keyWindow ?: ws.windows.firstObject;
            break;
        }
    }
    if (!window) {
        for (UIScene *scene in [UIApplication sharedApplication].connectedScenes) {
            if (![scene isKindOfClass:[UIWindowScene class]]) continue;
            UIWindowScene *ws = (UIWindowScene *)scene;
            window = ws.keyWindow ?: ws.windows.firstObject;
            if (window) break;
        }
    }
    if (!window) {
        n0LogReport(@"attach: no window yet");
        return;
    }
    if (!n0SnowInstance) {
        n0SnowInstance = [[n0SnowView alloc] initWithFrame:window.bounds];
        n0SnowInstance.autoresizingMask = UIViewAutoresizingFlexibleWidth | UIViewAutoresizingFlexibleHeight;
    }
    n0SnowInstance.frame = window.bounds;
    n0SnowInstance.backgroundColor = [UIColor clearColor];
    [window addSubview:n0SnowInstance];
    [window bringSubviewToFront:n0SnowInstance];
    [n0SnowInstance refreshSettings];
    n0LogReport([NSString stringWithFormat:@"attached window=%@ bounds=%@ enabled=%d density=%.1f birthRate=%.2f", NSStringFromClass(window.class), NSStringFromCGRect(window.bounds), n0Bool(@"SnowEnabled", YES), n0Number(@"Density", 50.0), n0SnowInstance.cell.birthRate]);
}

static void n0LogReport(NSString *message) {
    NSString *path = @"/var/mobile/n0snow.log";
    NSString *line = [NSString stringWithFormat:@"%@ %@\n", [NSDate date], message];
    NSFileHandle *fh = [NSFileHandle fileHandleForWritingAtPath:path];
    if (!fh) {
        [line writeToFile:path atomically:YES encoding:NSUTF8StringEncoding error:nil];
        return;
    }
    [fh seekToEndOfFile];
    [fh writeData:[line dataUsingEncoding:NSUTF8StringEncoding]];
    [fh closeFile];
}

%ctor {
    %init;
    dispatch_async(dispatch_get_main_queue(), ^{
        n0LogReport(@"ctor started");
        for (int i = 1; i <= 60; i++) {
            dispatch_after(dispatch_time(DISPATCH_TIME_NOW, (int64_t)(i * 1.0 * NSEC_PER_SEC)), dispatch_get_main_queue(), ^{
                n0AttachSnow();
            });
        }
        NSNotificationCenter *nc = [NSNotificationCenter defaultCenter];
        [nc addObserverForName:UIApplicationDidFinishLaunchingNotification object:nil queue:[NSOperationQueue mainQueue] usingBlock:^(NSNotification *n) {
            n0LogReport(@"didFinishLaunching notification");
            n0AttachSnow();
        }];
        [nc addObserverForName:UIApplicationDidBecomeActiveNotification object:nil queue:[NSOperationQueue mainQueue] usingBlock:^(NSNotification *n) {
            n0AttachSnow();
        }];
        [nc addObserverForName:UIApplicationWillEnterForegroundNotification object:nil queue:[NSOperationQueue mainQueue] usingBlock:^(NSNotification *n) {
            n0AttachSnow();
        }];
    });
}
