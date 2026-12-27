---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/scondoo/security/scondoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scondoo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scondoo.de
- group: operate
  title: ''
  type: Support
  url: https://scondoo.de/hilfe
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scondoo.de/nutzungsbedingungen
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scondoo.de/datenschutz
- group: other
  title: ''
  type: X-App-Android
  url: https://play.google.com/store/apps/details?id=de.scondoo.android
- group: other
  title: ''
  type: X-App-iOS
  url: https://apps.apple.com/de/app/scondoo-cashback-app/id592386187
- group: commercial
  href: https://artifacts.apis.io/scondoo/terms/scondoo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scondoo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scondoo/privacy/scondoo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scondoo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scondoo/eligibility/scondoo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scondoo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scondoo/ai-preferences/scondoo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scondoo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scondoo/data-license/scondoo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scondoo-data-license.yml
created: '2026-07-17'
description: Scondoo is a German consumer cashback and coupon platform, operated by acardo group AG, that lets shoppers earn money back on everyday grocery and drugstore purchases. Users browse exclusive cashback deals in the scondoo iOS and Android apps, buy the qualifying products at any supermarket or drugstore (Kaufland, REWE, EDEKA, Netto, Aldi, Lidl, dm, Rossmann and many more), then snap a photo of the receipt to have the cashback credited to their balance and paid out via bank transfer or PayPal. The service is consumer-facing and mobile-only; it publishes no public developer API, SDKs, or partner integration surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scondoo.png
layout: provider
modified: '2026-07-21'
name: Scondoo
nav: Providers
network: true
overview: 'Scondoo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cashback, Coupons, Retail, and Consumer.


  Scondoo''s developer surface includes support and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scondoo/scondoo-2026-10-11T125552.png
security:
- kind: domain-security
  name: Scondoo Domain Security
  slug: scondoo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scondoo
tags:
- Company
- Cashback
- Coupons
- Retail
- Consumer
- Mobile App
- Germany
- Shopping
website: https://scondoo.de
---
