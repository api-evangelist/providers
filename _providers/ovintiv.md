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
  url: https://www.ovintiv.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ovintiv.com/feed/
- group: auth
  href: https://artifacts.apis.io/ovintiv/security/ovintiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ovintiv-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ovintiv
- group: company
  title: Ovintiv Corporate Website
  type: Website
  url: https://www.ovintiv.com
created: '2026-03-21'
description: Ovintiv is a Fortune 500 oil and natural gas exploration and production company headquartered in Denver, Colorado. The company operates across North America with a focus on multi-basin development. This repository captures the APIs, developer tools, and machine-readable API artifacts associated with Ovintiv.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ovintiv.png
layout: provider
modified: '2026-10-06'
name: Ovintiv
nav: Providers
network: true
overview: 'Ovintiv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Fortune 500, and Oil and Gas.


  Ovintiv''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 4.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.7
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ovintiv/ovintiv-2026-06-20T191243.png
security:
- kind: domain-security
  name: Ovintiv Domain Security
  slug: ovintiv-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ovintiv
tags:
- Energy
- Fortune 500
- Oil and Gas
website: https://www.ovintiv.com
---
