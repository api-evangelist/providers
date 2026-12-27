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
- group: agent
  href: https://artifacts.apis.io/nielslangereis-com/llms/nielslangereis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nielslangereis-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nielslangereis-com/hosts/nielslangereis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nielslangereis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nielslangereis-com/vendors/nielslangereis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nielslangereis-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nielslangereis-com/security/nielslangereis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nielslangereis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nielslangereis.com/
- group: company
  title: ''
  type: Blog
  url: https://nielslangereis.com/articles/
- group: company
  title: ''
  type: About
  url: https://nielslangereis.com/
coverage:
  checked: '2026-11-19'
  detail: The provider offers consulting services and has no public API surface.
  evidence:
  - status: 200
    url: https://nielslangereis.com/
  reason: not-a-software-company
  state: none
created: '2026-11-19'
description: Niels Langereis Advisory provides strategic operational consulting, positioning, proposition and go‑to‑market services for scale‑ups and mid‑market companies. Founded by former CEOs and CMOs, the firm leverages deep experience in P&L leadership, product growth, and market entry to help clients accelerate growth and achieve sustainable success.
layout: provider
modified: '2026-11-19'
name: Niels Langereis Advisory
nav: Providers
network: true
overview: 'Niels Langereis Advisory is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Strategy, Growth, and Marketing.


  Niels Langereis Advisory''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Niels Langereis Advisory Domain Security
  slug: nielslangereis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nielslangereis-com
tags:
- Company
- Consulting
- Strategy
- Growth
- Marketing
website: https://nielslangereis.com/
---
