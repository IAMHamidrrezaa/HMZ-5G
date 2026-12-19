<div align="center">
  <img src="vendor/mark.png" width="100" alt="HMZ">
  <h1>HMZ 5G</h1>
  <p>Cellular network monitor and mode selector for Android</p>
  <p><strong>Android 9+ &nbsp; · &nbsp; فارسی / English &nbsp; · &nbsp; v4.0.0</strong></p>
  <p><a href="https://github.com/IAMHamidrrezaa/HMZ-5G/releases/download/v4.0.0/HMZ-5G-4.0.0.apk"><strong>دانلود برنامه اندروید · Download APK</strong></a></p>
  <p><a href="https://github.com/IAMHamidrrezaa/HMZ-5G/releases">نسخه‌ها</a> &nbsp; · &nbsp; <a href="https://t.me/hmz_ir">Telegram</a> &nbsp; · &nbsp; <a href="https://github.com/IAMHamidrrezaa">GitHub</a></p>
</div>

## شروع کار

برای بررسی پوشش شبکه، از بالای صفحه سیم‌کارت را انتخاب کنید. صفحهٔ «پایش شبکه» تغییرات سیگنال و ترافیک دیتای موبایل را نشان می‌دهد. در بخش «ابزارها» می‌توانید وضعیت اتصال گوشی را بررسی کنید.

نسخهٔ ۴ برای ارزیابی روی دستگاه‌های مختلف منتشر شده است. ساخت، امضا و منطق برنامه با آزمون‌های محلی و داده‌های شبیه‌سازی‌شده بررسی شده‌اند. آزمایش روی گوشی واقعی و تغییر شبکهٔ مودم هنوز تأیید نشده است.

## انتخاب شبکه

| حالت | کاربرد |
| --- | --- |
| 4G · LTE Only | استفاده از LTE در مناطقی که پوشش 5G ناپایدار است |
| 5G · NR + LTE | مجاز بودن هر دو فناوری 4G و 5G |
| 5G · NR Only | استفاده از 5G مستقل در صورت پشتیبانی گوشی و اپراتور |

روش پیش‌فرض، انتخاب دستی در تنظیمات گوشی است. برای تغییر مستقیم به مجوز Shizuku یا دسترسی Root و پشتیبانی دستگاه نیاز دارید. در گوشی‌هایی که منوی اطلاعات رادیو در دسترس نیست، تنظیمات عادی باز می‌شود.

**احتیاط** محدود کردن شبکه ممکن است تماس یا دیتای موبایل را قطع کند. برای بازیابی، در تنظیمات سیم‌کارت حالت شبکه را به خودکار برگردانید.

## پایش و حریم خصوصی

- در صورت دسترسی به داده‌های مودم، برنامه مقادیر RSRP، RSRQ و SINR را نمایش می‌دهد. در حالت 5G غیرمستقل ممکن است اتصال پایه LTE باشد.
- سرعت بر اساس ترافیک واقعی همهٔ سیم‌کارت‌ها محاسبه می‌شود. در صفحهٔ پایش می‌توانید نمودار را متوقف و حداکثر ۱۲ نمونهٔ انتخابی را برای مقایسه روی گوشی ذخیره کنید.
- مجوز وضعیت تلفن برای خواندن اطلاعات شبکه و سیم‌کارت است. برنامه مجوز موقعیت مکانی یا اینترنت درخواست نمی‌کند. لینک‌ها در برنامهٔ خارجی باز می‌شوند.
- گزارش شبکه را فقط در صورت تمایل کپی کنید یا از طریق پنجرهٔ اشتراک‌گذاری اندروید بفرستید.

## English

Choose a SIM, check signal measurements and actual mobile traffic, and review a preferred radio mode. The default method opens system settings. Direct switching requires device support and authorized Shizuku or root access. Restricting radio modes may interrupt calls and data. Restore automatic mode in SIM settings if service drops.

Version 4.0.0 is a **pre-release**. Build and signature checks and simulated tests passed. Real-device installation and radio switching remain unverified.

## ساخت و آزمون

برای ساخت APK به پایتون ۳٫۱۰ به بالا و برای آزمون رابط به Node.js نسخهٔ ۱۸ به بالا نیاز دارید. از ریشهٔ مخزن اجرا کنید.

```sh
python -m pip install -r requirements.txt
python build.py
python tests/check.py dist/HMZ-5G-4.0.0.apk
python tests/bridge_test.py dist/HMZ-5G-4.0.0.apk
node tests/ui.test.js
```

خروجی در پوشهٔ `dist` است. در اولین ساخت یک کلید شخصی در `private.pem` ساخته می‌شود. کلید را خصوصی و خارج از مخزن نگه دارید. برای ارتقا روی یک نصب قبلی، کلید امضا باید با کلید همان نصب مطابقت داشته باشد. کلید انتشار این مخزن در سورس نیست.

| مسیر | محتوا |
| --- | --- |
| `assets/` | رابط کاربری، متن‌ها، فونت‌ها و اعلان‌های مجوز |
| `buildtools/` | کد اندروید، دسترسی به تلفن، منابع، ساخت و امضا |
| `tests/` | آزمون‌های محلی و اسکریپت راه‌اندازی روی شبیه‌ساز |
| `vendor/` | نشان برنامه و کتابخانهٔ کامپایل‌شدهٔ Shizuku |
| `ci/android.yml` | الگوی اختیاری ساخت و آزمون در GitHub Actions |

برای فعال کردن ساخت اختیاری، محتوای الگوی `ci/android.yml` را در یک فایل جدید به نام `.github/workflows/android.yml` قرار دهید. گردش‌کار HMZ Android بدون کلید اختصاصی هر بار خروجی آزمایشی با امضای جدید می‌سازد.

## گزارش مشکل

هنگام گزارش مشکل، مدل گوشی، نسخهٔ اندروید، روش تغییر شبکه و مراحل تکرار خطا را بنویسید. پیش از ارسال تصویر یا گزارش، شماره تلفن و شناسه‌های شخصی را حذف کنید.

## Third-party components

Shizuku API © 2021 RikkaW, distributed under the [MIT license](assets/NOTICE-Shizuku.txt). The included library was extracted from Switcher5G. [Noto Sans Arabic](assets/NOTICE-Noto.txt) and [Space Grotesk](assets/NOTICE-SpaceGrotesk.txt) use the SIL Open Font License.

<div align="center"><strong>Powered by HMZ</strong></div>
