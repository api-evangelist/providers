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
  href: https://artifacts.apis.io/hearst-corporation/security/hearst-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hearst-corporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hearst.com/
- group: company
  title: ''
  type: About
  url: https://www.hearst.com/about
- group: company
  title: ''
  type: Newsroom
  url: https://www.hearst.com/newsroom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hearst
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Hearst_Communications
created: '2026-05-23'
description: Hearst is a privately held, diversified American media, information, and services conglomerate headquartered in the Hearst Tower in New York City. Founded in 1887 by William Randolph Hearst, the company spans more than 360 businesses across magazines, newspapers, broadcast television, cable networks, business and financial information, healthcare information, automotive data, and venture investments. Hearst reported approximately US$13B in revenue (2024) with ~22,000 employees worldwide.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hearst-corporation.png
layout: provider
modified: '2026-05-23'
name: Hearst
nav: Providers
network: true
overview: Hearst is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Publishing, Broadcasting, Magazines, and Newspapers.
random_paper: 12
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.46
  coverage:
    artifact_dirs: 3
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hearst Domain Security
  slug: hearst-corporation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hearst-corporation
tags:
- Media
- Publishing
- Broadcasting
- Magazines
- Newspapers
- Television
- Cable Networks
- Healthcare Information
- Financial Information
- Automotive Data
- Syndication
- Conglomerate
- Private
website: https://www.hearst.com/
---
