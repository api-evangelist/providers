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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bloomnation.com/join/feed/podcast/bloomnation/
- group: auth
  href: https://artifacts.apis.io/bloomnation/security/bloomnation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomnation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bloomnation.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomnation.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomnation.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://help.bloomnation.com/s/?language=en_US
- group: company
  title: ''
  type: Blog
  url: https://www.bloomnation.com/join/blog/
- group: start
  title: ''
  type: SignUp
  url: https://www.bloomnation.com/join
- group: start
  title: ''
  type: Login
  url: https://www.bloomnation.com/customer/account/login/
- group: commercial
  href: https://artifacts.apis.io/bloomnation/terms/bloomnation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomnation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomnation/privacy/bloomnation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bloomnation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bloomnation/eligibility/bloomnation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomnation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomnation/ai-preferences/bloomnation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomnation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomnation/data-license/bloomnation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomnation-data-license.yml
created: '2026-07-17'
description: BloomNation is a flower-delivery marketplace that connects consumers with independent local florists for same-day and next-day delivery of handcrafted floral arrangements across 40+ U.S. cities and the UK. Customers shop florist-designed bouquets for occasions such as birthdays, anniversaries, sympathy, and get-well, then pay with credit cards, Apple Pay, Google Pay, Amazon Pay, or Afterpay. Distinctive features include BloomSnap photo delivery confirmation and video message cards. BloomNation also runs a florist-facing SaaS side (point-of-sale, website, and order management, now part of Promenade) that powers member shops. This profile was surfaced as an a16z portfolio company; no public developer API or documentation program was found during enrichment.
image: https://www.bloomnation.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: BloomNation
nav: Providers
network: true
overview: 'BloomNation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Flowers, Floral Delivery, Marketplace, and E-Commerce.


  BloomNation''s developer surface includes support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.14
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomnation/bloomnation-2026-10-11T183833.png
security:
- kind: domain-security
  name: BloomNation Domain Security
  slug: bloomnation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bloomnation
tags:
- Company
- Flowers
- Floral Delivery
- Marketplace
- E-Commerce
- Local Florists
- Same-Day Delivery
- Retail
- Payments
- Consumer
website: https://www.bloomnation.com/
---
