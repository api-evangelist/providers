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
  type: Blog
  url: https://bouqs.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://bouqs.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/the-bouqs/security/the-bouqs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-bouqs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bouqs.com/
- group: operate
  title: ''
  type: Support
  url: https://bouqs.com/help
created: '2026-07-17'
description: 'The Bouqs Co. is a direct-from-farm online flower and plant delivery service headquartered in Marina del Rey, California, offering fresh cut bouquets, potted plants, wedding and event florals, and recurring flower subscriptions sourced from sustainable farm partners in South America and California. It was surfaced in the API Evangelist network as a portfolio company of Partech. This is a direct-to-consumer e-commerce brand: as of this enrichment pass it publishes no public developer API, API documentation, developer portal, SDKs, or machine-readable API artifacts. This profile captures verifiable company identity plus live domain-security posture only.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-bouqs.png
layout: provider
modified: '2026-10-06'
name: The Bouqs
nav: Providers
network: true
overview: 'The Bouqs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Flowers, E-Commerce, and Retail.


  The Bouqs'' developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.84
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-bouqs/the-bouqs-2026-09-02T163328.png
security:
- kind: domain-security
  name: The Bouqs Domain Security
  slug: the-bouqs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the-bouqs
tags:
- Company
- Consumer
- Flowers
- E-Commerce
- Retail
- Subscription
website: https://bouqs.com/
---
