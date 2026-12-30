#import <UIKit/UIKit.h>

// Experimental use of UIKit's internal secure text canvas. No privacy guarantee.
@interface SecureCard : UIView
@property(nonatomic,strong) UITextField *field;
@property(nonatomic,strong) UIView *canvas;
@property(nonatomic,strong) UIView *identity;
@property(nonatomic,assign) BOOL available;
- (void)setMode:(NSInteger)mode;
@end
@implementation SecureCard
- (instancetype)initWithFrame:(CGRect)frame {
    if ((self = [super initWithFrame:frame])) {
        self.backgroundColor = UIColor.secondarySystemBackgroundColor;
        self.layer.cornerRadius = 16;
        self.field = [[UITextField alloc] initWithFrame:self.bounds];
        self.field.secureTextEntry = YES;
        self.field.userInteractionEnabled = NO;
        [self addSubview:self.field];
        [self.field layoutIfNeeded];
        // Private implementation detail: absence is explicitly reported to the tester.
        for (UIView *view in self.field.subviews) {
            if ([NSStringFromClass(view.class) containsString:@"CanvasView"]) {
                self.canvas = view;
                break;
            }
        }
        self.available = self.canvas != nil;
        self.identity = [[UIView alloc] initWithFrame:CGRectZero];
        UILabel *avatar = [[UILabel alloc] initWithFrame:CGRectMake(12, 14, 54, 54)];
        avatar.text = @"АК";
        avatar.textAlignment = NSTextAlignmentCenter;
        avatar.textColor = UIColor.whiteColor;
        avatar.backgroundColor = UIColor.systemBlueColor;
        avatar.layer.cornerRadius = 27;
        avatar.clipsToBounds = YES;
        [self.identity addSubview:avatar];
        UILabel *name = [[UILabel alloc] initWithFrame:CGRectMake(80, 12, 230, 28)];
        name.text = @"Алексей — ТЕСТ";
        name.font = [UIFont boldSystemFontOfSize:19];
        [self.identity addSubview:name];
        UILabel *detail = [[UILabel alloc] initWithFrame:CGRectMake(80, 44, 230, 44)];
        detail.text = @"@fictional_contact\n+0 000 000-00-00";
        detail.numberOfLines = 2;
        detail.font = [UIFont systemFontOfSize:14];
        [self.identity addSubview:detail];
        [self setMode:0];
    }
    return self;
}
- (void)layoutSubviews {
    [super layoutSubviews];
    self.field.frame = self.bounds;
    [self.field layoutIfNeeded];
    self.identity.frame = self.bounds;
}
- (void)setMode:(NSInteger)mode {
    [self.identity removeFromSuperview];
    self.field.hidden = mode != 2;
    self.identity.hidden = mode == 1;
    if (mode == 2 && self.available) {
        [self.canvas addSubview:self.identity];
    } else {
        [self addSubview:self.identity];
    }
    [self setNeedsLayout];
}
@end

@interface DemoController : UIViewController
@property(nonatomic,strong) SecureCard *card;
@property(nonatomic,strong) UISegmentedControl *mode;
@property(nonatomic,strong) UILabel *status;
@property(nonatomic,strong) UILabel *capture;
@end
@implementation DemoController
- (UILabel *)label:(NSString *)text size:(CGFloat)size {
    UILabel *label = [UILabel new];
    label.text = text;
    label.numberOfLines = 0;
    label.font = [UIFont systemFontOfSize:size];
    return label;
}
- (void)viewDidLoad {
    [super viewDidLoad];
    self.view.backgroundColor = UIColor.systemBackgroundColor;
    UIStackView *stack = [UIStackView new];
    stack.axis = UILayoutConstraintAxisVertical;
    stack.spacing = 18;
    stack.translatesAutoresizingMaskIntoConstraints = NO;
    [self.view addSubview:stack];
    [NSLayoutConstraint activateConstraints:@[
        [stack.topAnchor constraintEqualToAnchor:self.view.safeAreaLayoutGuide.topAnchor constant:20],
        [stack.leadingAnchor constraintEqualToAnchor:self.view.leadingAnchor constant:20],
        [stack.trailingAnchor constraintEqualToAnchor:self.view.trailingAnchor constant:-20]
    ]];
    [stack addArrangedSubview:[self label:@"Privacy Capture Test" size:25]];
    [stack addArrangedSubview:[self label:@"Отдельный тест. Все данные вымышлены. Вход в Telegram не нужен." size:15]];
    self.mode = [[UISegmentedControl alloc] initWithItems:@[@"Обычный", @"Скрыть", @"Захват"]];
    self.mode.selectedSegmentIndex = 0;
    [self.mode addTarget:self action:@selector(changeMode) forControlEvents:UIControlEventValueChanged];
    [stack addArrangedSubview:self.mode];
    self.card = [[SecureCard alloc] initWithFrame:CGRectMake(0, 0, 340, 106)];
    [self.card.heightAnchor constraintEqualToConstant:106].active = YES;
    [stack addArrangedSubview:self.card];
    [stack addArrangedSubview:[self label:@"Привет! Это текст переписки.\nОн должен оставаться видимым во всех режимах, на скриншотах и записи." size:18]];
    self.status = [self label:@"" size:15];
    [stack addArrangedSubview:self.status];
    self.capture = [self label:@"" size:14];
    [stack addArrangedSubview:self.capture];
    [stack addArrangedSubview:[self label:@"Проверка: выбери «Захват», сделай системный скриншот и запись экрана. Открой результат в «Фото». Имя и аватарка должны исчезнуть только в результате. Любая утечка — тест НЕ пройден." size:15]];
    [[NSNotificationCenter defaultCenter] addObserver:self selector:@selector(captureChanged) name:UIScreenCapturedDidChangeNotification object:nil];
    [[NSNotificationCenter defaultCenter] addObserver:self selector:@selector(captureChanged) name:UIApplicationDidBecomeActiveNotification object:nil];
    [self changeMode];
    [self captureChanged];
}
- (void)changeMode {
    NSInteger mode = self.mode.selectedSegmentIndex;
    [self.card setMode:mode];
    self.status.text = mode == 2 ? (self.card.available ? @"Эксперимент включён. Наличие защищённой области НЕ доказывает защиту: проверь файл в «Фото»." : @"НЕ ПОДДЕРЖИВАЕТСЯ: защищённая область не найдена. Данные не защищены.") : (mode == 1 ? @"Данные скрыты и на экране, и в захвате." : @"Защита выключена — контрольный режим.");
    self.status.textColor = mode == 2 ? UIColor.systemOrangeColor : UIColor.secondaryLabelColor;
}
- (void)captureChanged {
    UIScreen *screen = self.view.window.screen ?: UIScreen.mainScreen;
    self.capture.text = screen.isCaptured ? @"iOS сообщает: захват экрана активен." : @"iOS сообщает: захват экрана не активен.";
}
- (void)dealloc { [[NSNotificationCenter defaultCenter] removeObserver:self]; }
@end

@interface AppDelegate : UIResponder <UIApplicationDelegate>
@property(nonatomic,strong) UIWindow *window;
@end
@implementation AppDelegate
- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)options {
    self.window = [[UIWindow alloc] initWithFrame:UIScreen.mainScreen.bounds];
    self.window.rootViewController = [DemoController new];
    [self.window makeKeyAndVisible];
    return YES;
}
@end
int main(int argc, char *argv[]) {
    @autoreleasepool { return UIApplicationMain(argc, argv, nil, NSStringFromClass(AppDelegate.class)); }
}
