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
  type: Website
  url: https://apnamart.in/
- group: company
  title: ''
  type: Blog
  url: https://apnamart.in/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apnamart.in/privacy-policy
- group: auth
  href: https://artifacts.apis.io/apnamart/security/apnamart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apnamart-domain-security.yml
- group: other
  href: https://artifacts.apis.io/apnamart/privacy/apnamart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apnamart-privacy-policy.yml
created: '2026-07-17'
description: ApnaMart (Apna Mart) is a Bengaluru-based Indian retail and quick-commerce company founded in 2022 by Chetan Kumar Garg and Abhishek Singh. It operates a network of franchise-model neighborhood grocery and FMCG stores combined with a 15-minute delivery app, serving customers across roughly 14 cities including tier-2 and tier-3 markets such as Ranchi, Hazaribagh, and Bilaspur. Backed by Accel, Peak XV, and Fundamentum, the company blends brick-and-mortar retail with on-demand delivery of daily essentials. ApnaMart is a consumer retail business and does not publish a public developer platform or API surface; this profile in the API Evangelist network captures its identity, domain-security posture, and published web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apnamart.png
layout: provider
modified: '2026-07-17'
name: ApnaMart
nav: Providers
network: true
overview: 'ApnaMart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, Grocery, and Quick Commerce.


  ApnaMart''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.46
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apnamart/apnamart-2026-07-25T200647.png
security:
- kind: domain-security
  name: ApnaMart Domain Security
  slug: apnamart-domain-security
  summary_line: TLSv1.3 · HSTS
slug: apnamart
tags:
- Company
- Consumer
- Retail
- Grocery
- Quick Commerce
- E-Commerce
- Delivery
- India
website: https://apnamart.in/
---
