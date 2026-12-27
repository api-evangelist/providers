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
- description: API documentation not publicly available; attempts to fetch OpenAPI spec at common endpoints returned no files.
  name: Bravegroup API
  slug: bravegroup-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bravegroup/hosts/bravegroup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bravegroup-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bravegroup/security/bravegroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bravegroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bravegroup.com
coverage:
  checked: '2026-10-03'
  detail: OpenAPI spec endpoints on api.bravegroup.com returned no files (HTTP 0 or 404).
  evidence:
  - status: 0
    url: https://api.bravegroup.com/openapi.json
  - status: 0
    url: https://api.bravegroup.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: Bravegroup is a Spanish communications and design agency specializing in exterior advertising supports and stand design for fairs and conferences. They offer services such as graphic design, stand construction, promotional monoposts, event management, and marketing strategies for outdoor media. The company serves clients including regional governments and private brands, providing turnkey solutions from concept to installation.
layout: provider
modified: '2026-10-03'
name: Bravegroup
nav: Providers
network: true
overview: Bravegroup is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Communications, Design, Advertising, and Event Management.
random_paper: 5
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.3
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/bravegroup/bravegroup-2026-11-03T122514.png
security:
- kind: domain-security
  name: Bravegroup Domain Security
  slug: bravegroup-domain-security
  summary_line: TLSv1.3
slug: bravegroup
tags:
- Company
- Communications
- Design
- Advertising
- Event Management
website: https://bravegroup.com
---
