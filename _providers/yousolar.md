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
  href: https://artifacts.apis.io/yousolar/hosts/yousolar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yousolar-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://yousolar.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://yousolar.com/team/
- group: company
  title: ''
  type: Blog
  url: https://yousolar.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yousolar
- group: auth
  href: https://artifacts.apis.io/yousolar/security/yousolar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yousolar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yousolar.com/
coverage:
  checked: '2026-12-25'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts found; developer pages return 404.
  evidence:
  - status: 404
    url: https://yousolar.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: YouSolar sells the PowerBloc®, a solar nanogrid system that provides clean, reliable electricity for homes and can scale to power businesses or apartment buildings. The modular system integrates solar panels, storage, and optional generator or utility sources, offering independent operation with remote monitoring via the DIYA interface.
image: https://yousolar.com/wp-content/uploads/2022/07/2022_07_13-PowerBloc-Close-Up-Leitner.Arnold.jpg
layout: provider
modified: '2026-12-25'
name: YouSolar
nav: Providers
network: true
overview: 'YouSolar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Solar, Energy Storage, Nanogrid, Home Power, and Business Power.


  YouSolar''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 6.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.42
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: YouSolar Domain Security
  slug: yousolar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yousolar
tags:
- Solar
- Energy Storage
- Nanogrid
- Home Power
- Business Power
website: https://yousolar.com/
---
