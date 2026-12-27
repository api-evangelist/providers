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
api_count: 1
apis:
- description: API documentation not publicly available; no machine-readable contract found.
  name: Membrion API
  slug: membrion-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/membrion/hosts/membrion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/membrion-hosts.yml
- group: other
  href: https://artifacts.apis.io/membrion/vendors/membrion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/membrion-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://membrion.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://membrion.com/resources/category/blog/
- group: auth
  href: https://artifacts.apis.io/membrion/security/membrion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/membrion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://membrion.com
created: '2026-12-15'
description: Membrion provides industrial wastewater treatment solutions using Electro-Ceramic Desalination (ECD) technology. Their platform helps semiconductor, metal‑finishing, food & beverage, and other high‑water‑use industries stabilize treatment performance, increase water recovery, and enable zero‑liquid‑discharge strategies without replacing existing infrastructure. Based in Seattle, Membrion partners globally with Fortune‑500 and other operators to deliver practical innovation for complex water challenges.
image: https://membrion.com/wp-content/uploads/2026/04/home-site-OG-image2.jpg
layout: provider
modified: '2026-12-15'
name: Membrion
nav: Providers
network: true
overview: 'Membrion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water Tech, Industrial, Wastewater, and Electro Ceramic.


  Membrion''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 7.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Membrion Domain Security
  slug: membrion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: membrion
tags:
- Company
- Water Tech
- Industrial
- Wastewater
- Electro Ceramic
website: https://membrion.com
---
