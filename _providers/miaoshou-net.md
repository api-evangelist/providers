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
- group: other
  href: https://artifacts.apis.io/miaoshou-net/hosts/miaoshou-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/miaoshou-net-hosts.yml
- group: auth
  href: https://artifacts.apis.io/miaoshou-net/security/miaoshou-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miaoshou-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.miaoshou.net
- group: docs
  title: ''
  type: Documentation
  url: https://www.miaoshou.net/doc/index.html
coverage:
  detail: No public API documentation or machine-readable contracts were found on any discovered host.
  evidence:
  - status: 200
    url: https://app.miaoshou.net/openapi.json
  - status: 200
    url: https://app.miaoshou.net/swagger.json
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Miaoshou Net operates the "妙手医生" (Miaoshou Doctor) platform, a Chinese internet medical health service offering video and audio health education, expert doctor consultations, and a comprehensive drug information library. The platform aggregates content from top-tier hospitals and specialists, providing nationwide users with trustworthy medical knowledge, video lectures, voice health talks, and a searchable database of drug specifications. It serves as a leading health education portal in China, connecting patients with authoritative medical expertise through multimedia formats.
layout: provider
modified: '2026-12-14'
name: Miaoshou Net
nav: Providers
network: true
overview: 'Miaoshou Net is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Education, Video Platform, and China.


  Miaoshou Net''s developer surface includes documentation and 3 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 6.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.51
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Miaoshou Net Domain Security
  slug: miaoshou-net-domain-security
  summary_line: TLSv1.2
slug: miaoshou-net
tags:
- Company
- Healthcare
- Medical Education
- Video Platform
- China
website: https://www.miaoshou.net
---
