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
    agent_card: conformant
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/semgeo-cl/llms/semgeo-cl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/semgeo-cl-llms.txt
- group: other
  href: https://artifacts.apis.io/semgeo-cl/a2a/semgeo-cl-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/semgeo-cl-a2a.yml
- group: other
  href: https://artifacts.apis.io/semgeo-cl/hosts/semgeo-cl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/semgeo-cl-hosts.yml
- group: other
  href: https://artifacts.apis.io/semgeo-cl/vendors/semgeo-cl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/semgeo-cl-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/marcoret74
- group: auth
  href: https://artifacts.apis.io/semgeo-cl/security/semgeo-cl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semgeo-cl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://semgeo.cl/
- group: operate
  title: ''
  type: Contact
  url: https://semgeo.cl/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://auto.semgeo.cl/mcp
  - status: 200
    url: https://semgeo.cl/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Semantic Geometry Software & AI SpA is a Chile‑based company developing deterministic AI using a continuous‑space semantic cube. Their platform anchors AI statements to verifiable coordinates in a graph, offering zero‑token verification, offline operation, and transparent grounding. The technology is built in C++23 and serves applications in Spanish, English, and multiple other languages, targeting research and enterprise use cases.
image: https://semgeo.cl/og-image.png
layout: provider
modified: '2026-11-24'
name: Semantic Geometry Software & AI SpA
nav: Providers
network: true
overview: Semantic Geometry Software & AI SpA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Semantic, and Chile.
random_paper: 12
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.31
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Semantic Geometry Software & AI SpA Domain Security
  slug: semgeo-cl-domain-security
  summary_line: TLSv1.3 · HSTS
slug: semgeo-cl
tags:
- Company
- Artificial Intelligence
- Semantic
- Chile
website: https://semgeo.cl/
---
