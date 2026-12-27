---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/joy-io/rate-limits/joy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/joy-io-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://joy.io/
- group: operate
  title: Joy FAQ (help center)
  type: Support
  url: https://faq.joy.io/
- group: company
  title: ''
  type: Blog
  url: https://joy.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://joy.io/nos-offres
- group: start
  title: Joy manager app sign-in
  type: Login
  url: https://app.joy.io/
- group: commercial
  title: Privateaser CGU (PDF)
  type: TermsOfService
  url: https://www.privateaser.com/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joy.io/politique-de-confidentialite
- group: agent
  href: https://artifacts.apis.io/joy-io/llms/joy-io-llms.txt
  title: llms.txt (verbatim from faq.joy.io)
  type: LLMsTxt
  url: llms/joy-io-llms.txt
- group: commercial
  href: https://artifacts.apis.io/joy-io/plans/joy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/joy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/joy-io/components/joy-io-components.yml
  title: Embeddable booking form / reservation widget
  type: Components
  url: components/joy-io-components.yml
- group: build
  href: https://artifacts.apis.io/joy-io/packages/joy-io-packages.yml
  title: ''
  type: Packages
  url: packages/joy-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/joy-io/security/joy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joy-io-domain-security.yml
- group: other
  href: https://artifacts.apis.io/joy-io/privacy/joy-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/joy-io-privacy-policy.yml
coverage:
  checked: '2026-08-17'
  detail: Joy ships software only as an end-user product — a manager web/mobile app plus a hosted booking widget — and publishes no developer portal, API reference, OpenAPI, webhook catalogue or SDK; the private backend its own app calls, manager-api.privateaser.com (read from https://app.joy.io/config.js), returns HTTP 404 on /openapi.json and every other spec path and is gated by an AWS Cognito user pool, and the 90-article help-center index at faq.joy.io/llms.txt never uses the word "api".
  evidence:
  - status: 404
    url: https://manager-api.privateaser.com/openapi.json
  - status: 200
    url: https://joy.io/sitemap.xml
  - status: 200
    url: https://faq.joy.io/llms.txt
  - status: 200
    url: https://api.github.com/orgs/Privateaser-Joy/repos?per_page=100
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: 'Joy is a French SaaS platform for bars, restaurants and venues that turns group and event enquiries into confirmed bookings. Founded in 2014 as Privateaser, the company now runs a two-sided business: privateaser.com, the group-venue marketplace that captures demand, and Joy, the manager-facing application (web plus iOS/Android) where an establishment centralises requests from Google, Instagram, its own website, WhatsApp and Privateaser, then works them through a unified calendar and messaging inbox, an SEO/GEO-optimised event showcase page, a virtual phone assistant, quotes, French-compliant invoicing, and Stripe-backed deposits and prepayments. Joy reports more than 3,000 partner establishments and over EUR100M in bookings managed in 2025. It publishes no public API, SDK, webhook catalogue or developer portal; the only integration surfaces it documents for customers are an embeddable iframe booking form, Reserve-with-Google, and a one-click reservation copy into Zenchef.'
image: https://joy.io/og-image.png
layout: provider
modified: '2026-08-17'
name: Joy (ex-Privateaser)
nav: Providers
network: true
overview: 'Joy (ex-Privateaser) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Reservations, Booking, and Restaurant.


  Joy (ex-Privateaser)''s developer surface includes support, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Joy (ex-Privateaser) Plans Pricing
  plan_count: 3
  slug: joy-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Joy (ex-Privateaser) Rate Limits
  slug: joy-io-rate-limits
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.32
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 19.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joy-io/joy-io-2026-09-02T145953.png
security:
- kind: domain-security
  name: Joy (ex-Privateaser) Domain Security
  slug: joy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: joy-io
tags:
- Company
- Marketplace
- Reservations
- Booking
- Restaurant
- Hospitality
- Event
- Software-as-a-Service
- France
website: https://joy.io/
---
