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
  url: https://www.iaventures.com
- group: other
  title: ''
  type: Portfolio
  url: https://twitter.com/i/lists/31108395
- group: auth
  href: https://artifacts.apis.io/ia-ventures/security/ia-ventures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ia-ventures-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ia-ventures/well-known/ia-ventures-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ia-ventures-well-known.yml
created: '2026-07-17'
description: 'IA Ventures is an early-stage venture capital firm based in New York City, at 920 Broadway, 15th Floor. It backs founders building data-driven businesses across financial technology, machine learning, and infrastructure, typically at the seed and early stage. IA Ventures was surfaced as a portfolio-adjacent firm within the API Evangelist network and is profiled here as a venture-capital company rather than an API producer: it publishes a minimal single-page website and does not expose a public API, developer portal, or event surface. This profile captures the firm''s identity and the security posture of its public domain.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ia-ventures.png
layout: provider
modified: '2026-07-19'
name: IA Ventures
nav: Providers
network: true
overview: IA Ventures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, Early Stage, Seed, and Fintech.
random_paper: 19
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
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
screenshot: https://apis.io/screenshots/ia-ventures/ia-ventures-2026-07-25T221944.png
security:
- kind: domain-security
  name: IA Ventures Domain Security
  slug: ia-ventures-domain-security
  summary_line: TLSv1.3
slug: ia-ventures
tags:
- Company
- Venture Capital
- Early Stage
- Seed
- Fintech
- Data
- New York
website: https://www.iaventures.com
---
