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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/protego/well-known/protego-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/protego-well-known.yml
- group: other
  href: https://artifacts.apis.io/protego/hosts/protego-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/protego-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.protego.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.protego.com/privacy-statement
- group: start
  title: ''
  type: Login
  url: https://www.protego.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.protego.com/company/blog
- group: auth
  href: https://artifacts.apis.io/protego/security/protego-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protego-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.protego.com/
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on any discovered host.
  evidence:
  - status: 404
    url: https://www.protego.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Protego, founded in 1954, is a global technology leader providing flame arresters, pressure relief valves, tank equipment and safety solutions for explosion protection across oil & gas, chemical, pharmaceutical and renewable energy industries. With over 750 employees worldwide, the company offers research, development, engineering services, training and comprehensive support tools to ensure safety and environmental compliance for industrial processes.
layout: provider
modified: '2026-12-20'
name: Protego
nav: Providers
network: true
overview: 'Protego is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Safety, Industrial, Energy, and Manufacturing.


  Protego''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 10.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Protego Domain Security
  slug: protego-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: protego
tags:
- Company
- Safety
- Industrial
- Energy
- Manufacturing
website: https://www.protego.com/
---
