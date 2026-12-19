# معماری لایه‌ای و رابط کامپوننت‌ها (Layered Architecture & Interfaces)

## ۱. معماری پیشنهادی
برای سامانه نوبت‌دهی مشاوره دانشگاهی، معماری سه‌لایه پیشنهاد می‌شود. این انتخاب مسئولیت نمایش، منطق سیستم و ذخیره‌سازی را از هم جدا می‌کند و نگهداری و آزمون را آسان‌تر می‌سازد.

```plantuml
@startuml
skinparam componentStyle rectangle
skinparam defaultFontName Arial
skinparam shadowing false

package "لایه ارائه (Presentation)" {
  [رابط دانشجو]
  [پنل مشاور]
  [پنل مدیر]
}
package "لایه منطق کسب‌وکار (Business Logic)" {
  [Authentication Service]
  [Availability Service]
  [Booking Service]
  [Appointment Service]
  [User Administration Service]
  [Notification Service]
}
package "لایه دسترسی به داده (Data Access)" {
  [User Repository]
  [Counselor Repository]
  [Availability Repository]
  [Appointment Repository]
}
database "پایگاه داده سامانه" as DB

[رابط دانشجو] --> [Authentication Service]
[رابط دانشجو] --> [Availability Service]
[رابط دانشجو] --> [Booking Service]
[رابط دانشجو] --> [Appointment Service]
[پنل مشاور] --> [Authentication Service]
[پنل مشاور] --> [Availability Service]
[پنل مشاور] --> [Appointment Service]
[پنل مدیر] --> [Authentication Service]
[پنل مدیر] --> [User Administration Service]

[Authentication Service] --> [User Repository]
[Availability Service] --> [Availability Repository]
[Booking Service] --> [Availability Service]
[Booking Service] --> [Appointment Repository]
[Appointment Service] --> [Appointment Repository]
[User Administration Service] --> [User Repository]
[Notification Service] ..> [Booking Service] : رویداد رزرو
[User Repository] --> DB
[Counselor Repository] --> DB
[Availability Repository] --> DB
[Appointment Repository] --> DB
@enduml
```

## ۲. مسئولیت لایه‌ها
### لایه ارائه
صفحه‌ها و فرم‌های مخصوص دانشجو، مشاور و مدیر را نمایش می‌دهد، ورودی‌ها را دریافت می‌کند و نتیجه سرویس‌ها را به شکل پیام قابل فهم نشان می‌دهد. این لایه نباید قواعد اصلی رزرو یا دسترسی به پایگاه داده را اجرا کند.

### لایه منطق کسب‌وکار
قواعد سیستم در این لایه قرار می‌گیرند: بررسی نقش، آزادبودن زمان، جلوگیری از رزرو تکراری، اعتبارسنجی لغو، مدیریت وضعیت نوبت و اعمال مجوز مدیر. این لایه مستقل از نوع رابط کاربری است.

### لایه دسترسی به داده
ذخیره، بازیابی و به‌روزرسانی کاربران، مشاوران، زمان‌ها و نوبت‌ها را انجام می‌دهد. جزئیات پایگاه داده از لایه منطق پنهان می‌شود.

## ۳. قراردادهای رابط سرویس‌ها
رابط‌ها قرارداد ورودی، خروجی و خطاهای هر سرویس را مشخص می‌کنند. نام‌ها شبه‌امضای تحلیلی هستند و زبان برنامه‌نویسی خاصی را تحمیل نمی‌کنند.

| رابط | ورودی | خروجی موفق | خطاهای مهم |
|---|---|---|---|
| `authenticate(username, password)` | نام کاربری، گذرواژه | UserId و Role یا توکن نشست | InvalidCredentials, AccountDisabled |
| `getAvailableSlots(counselorId, dateRange)` | شناسه مشاور و بازه تاریخ | فهرست زمان‌های آزاد | CounselorNotFound, InvalidDateRange |
| `bookAppointment(studentId, slotId, reason)` | دانشجو، زمان، توضیح اختیاری | AppointmentId و وضعیت Confirmed | SlotUnavailable, Unauthorized, InvalidInput |
| `cancelAppointment(studentId, appointmentId)` | دانشجو و شناسه نوبت | وضعیت Cancelled | AppointmentNotFound, NotOwner, AlreadyCancelled, CancellationNotAllowed |
| `getStudentAppointments(studentId, statusFilter)` | شناسه دانشجو و فیلتر وضعیت | فهرست نوبت‌های دانشجو | Unauthorized |
| `getCounselorAppointments(counselorId, dateRange)` | مشاور و بازه تاریخ | فهرست نوبت‌های مشاور | Unauthorized, InvalidDateRange |
| `createAvailability(counselorId, start, end)` | مشاور و بازه زمانی | AvailabilityId | InvalidTimeRange, OverlappingSlot |
| `updateAccount(adminId, userId, status, role)` | مدیر و تغییرات حساب | نتیجه به‌روزرسانی | Unauthorized, UserNotFound, InvalidRole |

## ۴. قواعد فنی مهم
- زمان‌ها باید با منطقه زمانی مشخص ذخیره شوند و شروع از پایان کوچک‌تر باشد.
- ثبت رزرو باید در یک تراکنش انجام شود تا دو درخواست هم‌زمان یک زمان را به دو نفر ندهند.
- هر سرویس باید خطاهای قابل پیش‌بینی را به صورت قرارداد مشخص برگرداند.
- احراز هویت به‌تنهایی کافی نیست؛ هر عملیات باید مجوز نقش و مالکیت داده را نیز بررسی کند.

## ۵. مزایای معماری
- امکان تغییر رابط کاربری بدون بازنویسی قواعد رزرو
- امکان جایگزینی پایگاه داده با تغییر محدود در Repositoryها
- تست مستقل سرویس‌های کسب‌وکار
- جداسازی مسئولیت‌ها و افزایش نگهداشت‌پذیری

## ۶. قواعد قرارداد و نسخه‌بندی Interface

- هر رابط باید ورودی معتبر، خروجی موفق، خطاهای دامنه و سطح دسترسی لازم را مشخص کند.
- سرویس‌ها نباید شیء یا جدول داخلی Repository را مستقیماً به رابط کاربر افشا کنند؛ از DTO یا مدل پاسخ استفاده شود.
- عملیات رزرو و لغو باید نتیجه قابل تکرار و وضعیت نهایی مشخص داشته باشند؛ در درخواست تکراری از ثبت دوباره جلوگیری شود.
- تغییر ناسازگار در پارامتر یا خروجی عمومی، تغییر نسخه قرارداد محسوب می‌شود و باید مصرف‌کنندگان، تست‌ها و مستندات بررسی شوند.
- خطاهای پیشنهادی: `VALIDATION_ERROR`، `UNAUTHENTICATED`، `FORBIDDEN`، `NOT_FOUND`، `SLOT_UNAVAILABLE`، `CONFLICT` و `INTERNAL_ERROR`.

## ۷. نمونه قرارداد پاسخ

```json
{
  "success": true,
  "data": { "appointmentId": "APT-1001", "status": "CONFIRMED" },
  "error": null
}
```

نمونه خطا:

```json
{
  "success": false,
  "data": null,
  "error": { "code": "SLOT_UNAVAILABLE", "message": "این زمان دیگر آزاد نیست." }
}
```

این JSON نمونه آموزشی قرارداد است، نه خروجی سامانه پیاده‌سازی‌شده.
