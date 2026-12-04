# Joomla 6 & 5 E-Commerce Extensions Benchmark (2026)

Reproducible technical comparison and lightweight storefront audit script for native Joomla 6 & 5 e-commerce components: **Phoca Cart**, **HikaShop**, **J2Commerce**, **VirtueMart**, and **FlexExt Store**.

Full write-up and methodology: [Best Lightweight E-Commerce Extensions for Joomla 6 in 2026](https://flexext.dev/en-gb/blog/best-lightweight-ecommerce-extensions-joomla-6-comparison)

## Why This Repo Exists

Most Joomla e-commerce roundups repeat decade-old feature lists without checking what actually happens on a clean **Joomla 6.x + stock Cassiopeia** installation when the **Behaviour - Backward Compatibility 6** plugin is turned **OFF**.

This repository contains:
1. A factual side-by-side architecture matrix covering Joomla 6 readiness, jQuery footprint, PSR-4 adoption, payment ecosystem, and licensing.
2. `benchmark.py` - a zero-dependency Python 3 audit script you can run against any live Joomla storefront URL to inspect jQuery script loading, CSS/JS request counts, Schema.org JSON-LD coverage (`Product`, `FAQPage`, `Organization`), `/llms.txt` availability, and HTML response time.

## Architecture Comparison Matrix (2026)

| Extension | Free Core on JED | Joomla 6 Native (No B/C 6 Plugin) | Storefront jQuery | Architecture | Best Fit |
| --- | --- | --- | --- | --- | --- |
| **Phoca Cart** | Yes (GPL) | Modern J5/J6 rewrite in progress / Bootstrap 5 & UIkit | Optional / template-dependent | Mature MVC, large free feature set | Feature-rich free stores, POS, multi-vendor setups |
| **HikaShop** | Yes (Starter) | Actively updated for J5/J6 | Legacy helper paths in some views | Very mature ecosystem, 100+ plugins | Complex B2B catalogs needing years of 3rd-party integrations |
| **J2Commerce** | Core / Paid tiers | Fork of J2Store updated for J5/J6 | Depends on theme/add-ons | Article-as-product model | Content-heavy Joomla sites selling inside `com_content` articles |
| **VirtueMart** | Yes (GPL) | Historically relies on legacy patterns / B/C | Loads jQuery by default | Classic Joomla shopping cart | Legacy store migrations with existing VM overrides |
| **FlexExt Store Basic** | Yes (GPL-2.0+) | **Verified YES** (`behaviour/compat6` = `0`) | **0 jQuery files** (Vanilla JS + Bootstrap 5) | Pure PSR-4 MVC + Joomla DI ServiceProvider | Fast, lightweight native Joomla 5/6 stores on Cassiopeia (physical + digital, WCAG 2.2 AA, Stripe/PayPal/BLIK/InPost) |

### Honest Trade-Offs

- **Pick Phoca Cart** if you need an established, 100% free catalog with deep POS, multi-vendor, and community template support.
- **Pick HikaShop** if you rely on dozens of niche third-party ERP, shipping, or payment connectors built over the last decade.
- **Pick J2Commerce** if your entire editorial workflow is built around Joomla `com_content` articles as products.
- **Pick VirtueMart** if you are maintaining or upgrading an existing legacy VirtueMart catalog and custom template overrides.
- **Pick FlexExt Store Basic** if you want a clean Joomla 6 install with `Behaviour - Backward Compatibility 6` disabled, zero jQuery on the storefront, WCAG 2.2 AA Light/Dark contrast out of the box, and native Stripe / PayPal / BLIK / Przelewy24 / InPost support.

## Live Measured Reference Run (Joomla 6.1.4 + Cassiopeia)

Verified against `https://j6-demo.flexext.dev/` (Joomla 6.1.4, PHP 8.3, Cassiopeia):

- `plg_behaviour_compat6` database status: **`enabled = 0`**
- Storefront `<script>` references matching `jquery`: **`0`**
- `com_flexext_store.zip` installable component size: **7.23 MB** (`pkg_flexext_store_basic.zip`: **7.65 MB**)
- Built-in JSON-LD structured data: `Organization`, `Product`, `Offer`, `BreadcrumbList`, `FAQPage`
- Accessibility target: **WCAG 2.2 AA** Light & Dark theme contrast ratios (>= 4.5:1 normal text, >= 3:1 UI components)

## Run the Benchmark Yourself

Requires Python 3.9+ (standard library only, no `pip install` required):

```bash
python benchmark.py https://j6-demo.flexext.dev/
```

Compare multiple Joomla storefronts side by side:

```bash
python benchmark.py https://j6-demo.flexext.dev/ https://your-joomla-store.example/
```

## Official Links

- [FlexExt Store Basic on Joomla Extensions Directory (JED)](https://extensions.joomla.org/extension/e-commerce/shopping-cart/flexext-store-basic/)
- [Live Joomla 6 Demo Sandbox](https://j6-demo.flexext.dev/)
- [Full 2026 Joomla 6 E-Commerce Comparison Article](https://flexext.dev/en-gb/blog/best-lightweight-ecommerce-extensions-joomla-6-comparison)
- [FlexExt Free Open-Source Joomla Extensions](https://github.com/flexext-dev/free)

## License

MIT License (benchmark script and documentation in this repository).
