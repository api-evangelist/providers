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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://myr.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://myr.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://myr.io/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://myr.io/help/
- group: start
  title: ''
  type: Login
  url: https://admin.koomi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myr.io/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myr.io/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/myr/security/myr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myr-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/myr/terms/myr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/myr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/myr/privacy/myr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/myr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/myr/eligibility/myr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/myr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/myr/ai-preferences/myr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/myr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/myr/data-license/myr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/myr-data-license.yml
created: '2026-07-17'
description: MYR (formerly Koomi) is a cloud-based point-of-sale (POS) platform built for quick-service restaurants (QSRs) across North America, serving 1,500+ locations including coffee shops, food trucks, burger joints, pizzerias, sushi shops and bubble tea shops. The all-in-one system handles order processing across in-store, online-ordering and delivery channels, inventory management, digital loyalty programs, real-time reporting and hardware (iPads, payment terminals, receipt printers). MYR ships pre-built integrations with delivery marketplaces (Uber Eats, DoorDash, Grubhub, Skip, Ritual), accounting (QuickBooks Online, Wave, Sage, Acumatica), scheduling (7shifts), inventory (WISK) and loyalty/gift-card platforms (DataCandy). It does not publish a public developer program or API at this time; the merchant back office runs at admin.koomi.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/myr.png
layout: provider
modified: '2026-07-20'
name: MYR
nav: Providers
network: true
overview: 'MYR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Point-of-Sale, Restaurant, Quick Service Restaurant, and Food Service Technology.


  MYR''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/myr/myr-2026-08-07T184536.png
security:
- kind: domain-security
  name: MYR Domain Security
  slug: myr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myr
tags:
- Company
- Point-of-Sale
- Restaurant
- Quick Service Restaurant
- Food Service Technology
- Payments
- Loyalty
- Restaurant Management
- Integration
website: https://myr.io/
---
