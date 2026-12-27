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
- group: agent
  href: https://artifacts.apis.io/netlexa715/llms/netlexa715-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netlexa715-llms.txt
- group: other
  href: https://artifacts.apis.io/netlexa715/hosts/netlexa715-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netlexa715-hosts.yml
- group: other
  href: https://artifacts.apis.io/netlexa715/vendors/netlexa715-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netlexa715-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://netlex.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://netlex.io/en/security
- group: other
  title: ''
  type: Leadership
  url: https://netlex.io/en/product/management
- group: company
  title: ''
  type: Blog
  url: https://netlex.io/blog
- group: auth
  href: https://artifacts.apis.io/netlexa715/security/netlexa715-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/netlexa715-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/netlexa715/security/netlexa715-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netlexa715-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netlex.io
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found at https://api.netlex.io/openapi.json (no response)
  evidence:
  - status: 0
    url: https://api.netlex.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: NetLex provides a leading contract lifecycle management (CLM) platform that helps large enterprises automate contract creation, negotiation, execution, and ongoing management. The solution integrates AI‑driven agents to review clauses, enforce governance, and connect with ERP, CRM, and chat tools. Operating primarily in Brazil, NetLex serves over 400 customers across 15 countries, supporting multiple languages and offering secure electronic signatures, workflow automation, and analytics to reduce contract cycle time and risk.
layout: provider
modified: '2026-12-16'
name: NetLex
nav: Providers
network: true
overview: 'NetLex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech and Finance.


  NetLex''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NetLex Domain Security
  slug: netlexa715-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: NetLex Trust Center
  slug: netlexa715-trust-center
  summary_line: trust center published
slug: netlexa715
tags:
- Legal Tech
- Finance
website: https://netlex.io
---
