# Water Quality & Soil Salinity Skill | اسکیل تحلیل کیفیت آب و شوری خاک

An AI skill for analyzing irrigation water quality and soil salinity/sodicity hazards — step-by-step, with transparent formulas.

اسکیل هوش مصنوعی برای تحلیل کیفیت آب آبیاری و خطرات شوری و سدیمی بودن خاک — گام‌به‌گام و با فرمول‌های شفاف.

## What it does | چه کاری انجام می‌دهد؟

Given a water lab report (EC, pH, major ions), this skill calculates and interprets:

با دادن نتیجه آزمایش آب (EC، pH و یون‌های اصلی)، این اسکیل محاسبه و تفسیر می‌کند:

- **Ion balance** — موازنه یونی کاتیون‌ها و آنیون‌ها
- **SAR & ESP** — نسبت جذب سدیم و درصد سدیم تبادلی (رابطه گپون)
- **Gypsum requirement** — نیاز گچی خاک (تن در هکتار)
- **Root-zone ECe** — شوری منطقه ریشه با مدل رودز، در مقایسه با آستانه تحمل محصول (پیش‌فرض: پسته)
- **Salt load** — بار نمک ورودی: تن در هر ۱۰۰۰ مترمکعب آب (`EC × 640 ÷ 1000`)
- **FAO classification** — طبقه‌بندی خطر شوری و سدیمی

## Key assumption | فرض کلیدی

> 🌾 Farmers usually have **only one water source**. This skill never recommends blending with fresher water by default — recommendations focus on managing that single source: leaching fraction + drainage, gypsum when feasible, irrigation scheduling, and root-zone EC monitoring.
>
> 🌾 کشاورزان معمولاً فقط **یک منبع آب** دارند. این اسکیل به‌صورت پیش‌فرض اختلاط با آب شیرین‌تر را توصیه نمی‌کند؛ راهکارها بر مدیریت همان یک منبع متمرکزند: کسر آبشویی + زهکشی، گچ در صورت امکان، برنامه آبیاری و پایش شوری منطقه ریشه.

## How to use | روش استفاده

1. Copy `SKILL.md` into any skill-supporting AI platform.
2. Send a water analysis like the example in `examples/test-water-sample.txt`.
3. The AI follows the step-by-step workflow and returns a structured report.

فایل `SKILL.md` را در هر پلتفرم هوش مصنوعیِ پشتیبان اسکیل قرار دهید، یک نتیجه آزمایش آب (مانند نمونه موجود در پوشه `examples`) ارسال کنید؛ مدل طبق دستورالعمل، گزارش ساخت‌یافته برمی‌گرداند.

> 💡 **No code required.** The skill works with formulas alone. The Python calculator in `scripts/salinity_tool.py` is optional — for environments that can run code, it provides exact arithmetic as a JSON dict.

## Repository structure | ساختار مخزن

```text
water-quality-skill/
├── SKILL.md                        # The skill itself | خود اسکیل
├── README.md                       # This file | همین فایل
├── scripts/
│   └── salinity_tool.py            # Optional Python calculator | ماشین‌حساب پایتون اختیاری
└── examples/
    └── test-water-sample.txt       # Sample water test | نمونه آزمایش آب تستی
```

## Example | مثال

Input: EC = 10 dS/m, Na = 65, Ca = 20, Mg = 10 meq/L (pistachio well)

Expected output includes: SAR ≈ 16.8, ESP ≈ 19%, gypsum ≈ 1.75 t/ha,
ECe ≈ 16.1 dS/m (above pistachio threshold of 12), salt load = **6.4 t per 1000 m³**.

## Notes | نکات

- Default assumptions (BD=1.5, CEC=10, LF=0.15, gypsum purity 85%) are stated in `SKILL.md` and used only when real data is unavailable.
- Gypsum replaces sodium; it does **not** reduce salinity. Salinity is managed by leaching + drainage.
- Raising the leaching fraction without drainage risks a rising water table and root asphyxia — especially dangerous for pistachio.

---
*Created for farmers and advisors working with saline/sodic water in arid regions.*
