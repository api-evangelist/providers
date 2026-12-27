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
  href: https://artifacts.apis.io/de-novo-foodlabs/hosts/de-novo-foodlabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/de-novo-foodlabs-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.denovofoodlabs.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/denovofoodlabs
- group: auth
  href: https://artifacts.apis.io/de-novo-foodlabs/security/de-novo-foodlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/de-novo-foodlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.denovofoodlabs.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.denovofoodlabs.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-11-30'
description: De Novo Foodlabs is a precision‑fermentation biotech that produces bovine lactoferrin using engineered microbes. By designing the biology to match customer specifications, they deliver high‑purity, iron‑saturated lactoferrin at lower cost, addressing supply constraints in the dairy industry. The company offers a platform for custom protein production, targeting food, supplement, and pharmaceutical markets.
layout: provider
modified: '2026-11-30'
name: De Novo Foodlabs
nav: Providers
network: true
overview: 'De Novo Foodlabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Fermentation, Food Tech, Protein Engineering, and Bovine Lactoferrin.


  De Novo Foodlabs'' developer surface includes documentation and 4 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.89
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
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: De Novo Foodlabs Domain Security
  slug: de-novo-foodlabs-domain-security
  summary_line: no transport/DNS hardening detected
slug: de-novo-foodlabs
tags:
- Biotechnology
- Fermentation
- Food Tech
- Protein Engineering
- Bovine Lactoferrin
website: https://www.denovofoodlabs.com/
---
