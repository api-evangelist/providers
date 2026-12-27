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
- group: auth
  href: https://artifacts.apis.io/wellxai/security/wellxai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellxai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wellxai.com
- group: company
  title: ''
  type: About
  url: https://wellxai.com/about
- group: company
  title: ''
  type: Blog
  url: https://wellxai.com/articles
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wellxai.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wellxai.com/legal/terms-conditions
- group: operate
  title: ''
  type: Support
  url: mailto:hello@wellxai.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wellxai
- group: other
  title: ''
  type: iOS App
  url: https://apps.apple.com/ae/app/wellx-ai/id1640492711
- group: other
  title: ''
  type: Android App
  url: https://play.google.com/store/apps/details?id=com.wellx
- group: commercial
  href: https://artifacts.apis.io/wellxai/terms/wellxai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wellxai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wellxai/privacy/wellxai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wellxai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wellxai/eligibility/wellxai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wellxai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wellxai/data-license/wellxai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wellxai-data-license.yml
created: '2026-07-17'
description: Wellx (Wellxai) is a Dubai-based health insurtech company that transforms health insurance from reactive to proactive through AI-driven behavior change. Its consumer mobile app pairs behavioral science and gamification with wearable integrations (Fitbit, Apple Watch, Whoop) so members earn xCoins rewards by hitting health goals, step and sleep challenges, and wellness programs, then redeem them with marketplace partners. Wellx also sells to corporates and SMEs and partners with brokers and insurers, positioning healthier behavior as the driver of better-value health insurance. Surfaced as a 500 Global portfolio company and profiled in the API Evangelist network; the company exposes consumer iOS/Android apps backed by a private API but publishes no public developer API, SDK, or documentation surface at this time.
image: https://framerusercontent.com/images/NcWUfVUXckxdteUqQIe3Qv1QE.png
layout: provider
modified: '2026-07-21'
name: Wellxai
nav: Providers
network: true
overview: 'Wellxai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Insurance, Insurtech, and Digital Health.


  Wellxai''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wellxai/wellxai-2026-09-02T170622.png
security:
- kind: domain-security
  name: Wellxai Domain Security
  slug: wellxai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wellxai
tags:
- Company
- Health
- Insurance
- Insurtech
- Digital Health
- Wellness
- Behavior Change
- Rewards
- Wearables
- Mobile
- United Arab Emirates
website: https://wellxai.com
---
