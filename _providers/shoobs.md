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
  href: https://artifacts.apis.io/shoobs/security/shoobs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shoobs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shoobs.com/
- group: company
  title: ''
  type: Blog
  url: https://shoobs.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shoobs.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shoobs.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/shoobs/terms/shoobs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shoobs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shoobs/privacy/shoobs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shoobs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shoobs/eligibility/shoobs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shoobs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/shoobs/data-license/shoobs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shoobs-data-license.yml
created: '2026-07-17'
description: Shoobs is a UK-based online events discovery and ticketing platform focused on urban culture — Afrobeats, R&B, hip-hop, dancehall, comedy, theatre, festivals, brunches and club nights across London and other British cities. Founded as a Y Combinator-backed startup, Shoobs helps fans find and book tickets to events that match their taste, and lets promoters list and sell tickets for urban and Black-British cultural events. The platform pairs an events listing and discovery site with an integrated editorial blog covering artists, concerts and nightlife. Shoobs is a consumer web product; it does not publish a public developer API, SDKs, or API documentation.
image: https://shoobs.com/assets/logo-pink-90a77a0d508d5a5934eb47c88ae06e0dfeaaf9724fb8e35a8882a3f0719a278a.svg
layout: provider
modified: '2026-07-21'
name: Shoobs
nav: Providers
network: true
overview: 'Shoobs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event, Ticketing, Entertainment, and Nightlife.


  Shoobs'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.4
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
screenshot: https://apis.io/screenshots/shoobs/shoobs-2026-09-02T155253.png
security:
- kind: domain-security
  name: Shoobs Domain Security
  slug: shoobs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shoobs
tags:
- Company
- Event
- Ticketing
- Entertainment
- Nightlife
- Music
- Discovery
- Consumer
website: https://www.shoobs.com/
---
