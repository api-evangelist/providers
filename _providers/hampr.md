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
  url: https://hampr.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://hampr.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://hampr.onelink.me/MFmx/u8cr0fte
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hampr.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hampr.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://hampr.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.tryhampr.com/en/
- group: company
  title: ''
  type: About
  url: https://hampr.com/about/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/try-hampr/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/tryhampr/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/tryhampr/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@tryhampr
- group: auth
  href: https://artifacts.apis.io/hampr/security/hampr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hampr-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hampr/terms/hampr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hampr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hampr/privacy/hampr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hampr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hampr/eligibility/hampr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hampr-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hampr/data-license/hampr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hampr-data-license.yml
created: '2026-07-17'
description: hampr is an app-based, on-demand laundry pickup and delivery service founded by Laurel Hess and backed by Techstars. Members bag their dirty laundry, tap the hampr mobile app, and a local independent "washr" collects, professionally washes, dries, folds, and returns it to their door within 24 hours at flat-rate per-load pricing with free pickup and delivery. hampr operates across 16+ US states with 1,500+ washrs, 11,000+ members, and 300,000+ loads completed, and also runs hampr for business, a commercial laundry solution for salons, spas, gyms, and short-term rentals. This profile was surfaced as a Techstars portfolio lead and enriched by the API Evangelist pipeline; hampr is a consumer/commercial mobile service and publishes no public developer API.
image: https://hampr.com/wp-content/uploads/2023/07/hampr-bin-icon.png
layout: provider
modified: '2026-07-19'
name: hampr
nav: Providers
network: true
overview: 'hampr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Laundry, On-Demand, Delivery, and Consumer Services.


  hampr''s developer surface includes pricing, signup flow, engineering blog, support, YouTube channel, and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.1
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
screenshot: https://apis.io/screenshots/hampr/hampr-2026-07-25T220605.png
security:
- kind: domain-security
  name: hampr Domain Security
  slug: hampr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hampr
tags:
- Company
- Laundry
- On-Demand
- Delivery
- Consumer Services
- Mobile App
- Gig Economy
- Commercial Laundry
website: https://hampr.com/
---
