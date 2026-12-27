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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://swisspower.ch/security-policy
- group: auth
  href: https://artifacts.apis.io/swisspower/well-known/swisspower-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swisspower-security.txt
- group: auth
  href: https://artifacts.apis.io/swisspower/well-known/swisspower-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swisspower-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/swisspower/well-known/swisspower-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swisspower-well-known.yml
- group: other
  href: https://artifacts.apis.io/swisspower/hosts/swisspower-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swisspower-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.swisspower.ch/
- group: auth
  href: https://artifacts.apis.io/swisspower/security/swisspower-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swisspower-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swisspower/security/swisspower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swisspower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swisspower.ch/
coverage:
  checked: '2026-11-16'
  detail: The developer portal at https://dev.swisspower.ch/ provides only HTML pages without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable specifications.
  evidence:
  - status: 404
    url: https://dev.swisspower.ch/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Swisspower is a strategic alliance of 20 Swiss municipal utilities and regional energy providers, working together to promote energy competence across Switzerland. It focuses on renewable energy, grid stability, and coordinated planning, offering joint projects, research, and public communication to advance sustainable power supply for the nation.
image: https://swisspower.ch/content/images/content/_1200x630_crop_center-center_82_none/Swisspower_Eniwa_220825_223.jpg?mtime=1681392151
layout: provider
modified: '2026-11-16'
name: Swisspower
nav: Providers
network: true
overview: 'Swisspower is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Utilities, Switzerland, Alliance, and Renewables.


  Swisspower''s developer surface includes documentation and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 13.2
      score: 11.3
      weight: 0.15
    base: 7.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.47
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swisspower Domain Security
  slug: swisspower-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Swisspower Vulnerability Disclosure
  slug: swisspower-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: swisspower
tags:
- Energy
- Utilities
- Switzerland
- Alliance
- Renewables
website: https://swisspower.ch/
---
