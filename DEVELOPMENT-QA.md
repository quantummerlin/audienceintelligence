# Aether Intel development and QA

## Release standards

Audit the current tool and preserve working routes, saved data and brand assets. Keep the core task free, private and usable without registration. Remove distractions and unnecessary dependencies. Reuse shared components where practical. Document assumptions and verify calculations against primary sources.

Before release, check keyboard access, readable mobile and desktop layouts, navigation, error recovery, local data, performance, discovery, sharing and offline behaviour where applicable. Review the cost of running the tool and why someone would use it again. Record implementation, tests, deployment and live verification separately. Keep critical defects open until verified fixed.

## Roadmap and decisions, 14 December 2026

- Business Idea Scorecard is tracked separately in PR #1.
- Token calculator keeps the public resources/token-cost-calculator.html route and four workload examples. The resources.html directory links to it. No new images, dependencies or logo changes. Archived copies are untouched.
- Replace legacy model presets with dated standard text rates and a custom option. Recheck both linked provider pages whenever pricing changes. No server or account required.
- Next audit the database and directory for broken records and filters, then Campaign Studio, sentiment tools and the extension.

## Calculator checks

- [x] Verify preset prices and independently check seven monthly totals, four workloads, zero usage, budget comparisons, invalid state handling and report text with mocked controls.
- [ ] Run python tests/token_calculator.py with Playwright and Chromium. Check 320, 375, 768 and 1366 px, actual form validity and download behaviour.
- [ ] Review keyboard focus, iPhone Safari and Resources navigation.
- [ ] After deployment verify both entry links, pricing, downloads and cache freshness on the public site.
