---
access_model:
  confidence: medium
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - sandbox
  trial: false
  try_now: false
api_count: 0
artifact_total: 3
common:
- group: build
  title: Atmosplay on GitHub
  type: GitHubOrganization
  url: https://github.com/Atmosplay
- group: docs
  title: Help Center for Publishers
  type: Documentation
  url: https://github.com/Atmosplay/Help-Center-for-Publisher
- group: build
  href: https://artifacts.apis.io/atmosplay/packages/atmosplay-packages.yml
  title: Atmosplay SDKs and mediation adapters
  type: Packages
  url: packages/atmosplay-packages.yml
- group: build
  href: https://artifacts.apis.io/atmosplay/packages/atmosplay-packages.yml
  title: Atmosplay mobile SDKs (Unity / iOS / Android)
  type: SDKs
  url: packages/atmosplay-packages.yml
- group: start
  title: Get Started with the AtmosplayAds SDK
  type: GettingStarted
  url: https://github.com/Atmosplay/AtmosplayAds-Android/wiki/GetStarted
- group: auth
  href: https://artifacts.apis.io/atmosplay/authentication/atmosplay-authentication.yml
  title: Atmosplay credential model (APP_ID / AD_UNIT_ID)
  type: Authentication
  url: authentication/atmosplay-authentication.yml
- group: design
  href: https://artifacts.apis.io/atmosplay/errors/atmosplay-error-codes.yml
  title: AtmosplayAds SDK error codes
  type: ErrorCatalog
  url: errors/atmosplay-error-codes.yml
- group: start
  href: https://artifacts.apis.io/atmosplay/sandbox/atmosplay-sandbox.yml
  title: Atmosplay published test identifiers
  type: Sandbox
  url: sandbox/atmosplay-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/atmosplay/changelog/atmosplay-changelog.yml
  title: Atmosplay SDK release notes
  type: ChangeLog
  url: changelog/atmosplay-changelog.yml
- group: design
  href: https://artifacts.apis.io/atmosplay/lifecycle/atmosplay-lifecycle.yml
  title: Atmosplay lifecycle and end-of-life record
  type: Lifecycle
  url: lifecycle/atmosplay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/atmosplay/conformance/atmosplay-conformance.yml
  title: Atmosplay standards and compliance conformance
  type: Conformance
  url: conformance/atmosplay-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/atmosplay/plans/atmosplay-plans-pricing.yml
  title: Atmosplay pricing (none published)
  type: Plans
  url: plans/atmosplay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/atmosplay/rate-limits/atmosplay-rate-limits.yml
  title: Atmosplay rate limits (none published)
  type: RateLimits
  url: rate-limits/atmosplay-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/atmosplay/llms/atmosplay-llms.txt
  title: Atmosplay llms.txt
  type: LLMsTxt
  url: llms/atmosplay-llms.txt
coverage:
  checked: '2026-08-12'
  detail: Atmosplay was acquired by ZPLAY Information Technology on 2018-01-01 and its domain has since been released — atmosplay.com now serves a HugeDomains "AtmosPlay.com is for sale" parking page that answers HTTP 200 with the same 44,825-byte HTML on every path and every subdomain (api., docs., sdk., dev., developer., platform., console., ads.), while atmosplay.net no longer resolves at all, leaving the frozen GitHub SDK organization as the only first-party surface and no callable API anywhere.
  evidence:
  - status: 200
    url: https://atmosplay.com
  - status: 200
    url: https://atmosplay.com/openapi.json
  - status: 200
    url: https://atmosplay.com/.well-known/agent-card.json
  - status: 0
    url: https://atmosplay.net
  - status: 404
    url: https://repo1.maven.org/maven2/com/atmosplayads/
  - status: 200
    url: https://github.com/Atmosplay
  reason: defunct
  state: none
created: '2026-07-17'
description: Atmosplay was a mobile advertising technology company, founded in 2014 in Budapest, Hungary, that built interactive 3D "playable" ads and an ad-monetization platform for mobile game publishers. Its ATMIQ cloud gameplay engine let users try a game inside an ad without installing it, and its self-serve builder produced playable creatives for 3D and action games. Atmosplay shipped first-party mobile SDKs (Unity, iOS, Android) plus AdMob and MoPub mediation adapters for publishers to integrate interstitial, banner, and rewarded-video formats. Speedinvest led its Series A in 2016; the company was acquired by ZPLAY Information Technology on 2018-01-01. Its websites (atmosplay.com / atmosplay.net) are no longer operational; the surviving public developer surface is its GitHub organization of SDK and adapter repositories. This profile is maintained for network completeness as an acquired/inactive portfolio lead.
image: https://avatars.githubusercontent.com/u/12141997?v=4
layout: provider
modified: '2026-08-12'
name: Atmosplay
nav: Providers
network: true
overview: 'Atmosplay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Mobile, and Playable Ads.


  Atmosplay''s developer surface includes documentation, getting-started guide, authentication, sandbox, changelog, and 9 more developer resources.'
plans:
- name: Atmosplay Plans Pricing
  plan_count: 0
  slug: atmosplay-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Atmosplay Rate Limits
  slug: atmosplay-rate-limits
screenshot: https://apis.io/screenshots/atmosplay/atmosplay-2026-07-25T201559.png
security:
- kind: authentication
  name: Atmosplay Authentication
  slug: atmosplay-authentication
  summary_line: 0 schemes
slug: atmosplay
tags:
- Company
- Advertising
- AdTech
- Mobile
- Playable Ads
- Ad Monetization
- Gaming
- SDK
---
