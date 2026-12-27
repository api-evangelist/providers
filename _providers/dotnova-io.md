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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/dotnova-io/well-known/dotnova-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dotnova-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/dotnova-io/hosts/dotnova-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dotnova-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/dotnova-io/vendors/dotnova-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dotnova-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.dotnova.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DotNova
- group: docs
  title: ''
  type: Documentation
  url: https://app.dotnova.io/docs/mcp
- group: auth
  href: https://artifacts.apis.io/dotnova-io/security/dotnova-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dotnova-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dotnova.io/
coverage:
  checked: '2026-11-06'
  detail: Provider only offers MCP JSON-RPC which requires POST and no OpenAPI/AsyncAPI/GraphQL spec is published.
  evidence:
  - status: 405
    url: https://api.dotnova.io/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Desenvolvemos soluções de software de ponta que impulsionam a evolução e a eficiência do seu negócio. Dotnova provides cutting‑edge software solutions to drive evolution and efficiency for businesses.
layout: provider
modified: '2026-11-05'
name: Dotnova
nav: Providers
network: true
overview: 'Dotnova is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Web Development, Mobile App, Cloud Solutions, Blockchain, and Artificial Intelligence.


  Dotnova''s developer surface includes documentation and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 9.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 4.8
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dotnova Domain Security
  slug: dotnova-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dotnova-io
tags:
- Web Development
- Mobile App
- Cloud Solutions
- Blockchain
- Artificial Intelligence
- IoT
- Software Development
website: https://dotnova.io/
---
