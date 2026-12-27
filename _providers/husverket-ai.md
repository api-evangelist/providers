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
- description: Swedish AI‑knowledge base offering expert answers on house building, permits, pricing and plans.
  name: Husverket AI Knowledge Base
  slug: husverket-ai-knowledge-base
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/husverket-ai/llms/husverket-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/husverket-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/husverket-ai/hosts/husverket-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/husverket-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/husverket-ai/vendors/husverket-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/husverket-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/husverket-ai/security/husverket-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/husverket-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://husverket.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://husverket.ai/fragor/
- group: docs
  title: ''
  type: APIReference
  url: https://husverket.ai/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://husverket.ai/assistant.html
- group: operate
  title: ''
  type: Support
  url: https://husverket.ai/integritet/
coverage:
  checked: '2026-11-12'
  detail: Provider documentation (llms.txt) contains only plain text and no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://husverket.ai/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Husverket AB provides a Swedish AI‑knowledge base for building houses, offering 350 expert answers on attefallshus, fritidshus, pricing, plans and permits. Founded in 2010, the company supplies turnkey house models with Swedish quality control, serving Sweden, Norway and Denmark.
layout: provider
modified: '2026-11-11'
name: Husverket AB
nav: Providers
network: true
overview: 'Husverket AB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Real Estate, Artificial Intelligence, and Sweden.


  Husverket AB''s developer surface includes documentation, API reference, getting-started guide, support, and 5 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 12.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.33
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 32.6
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/husverket-ai/husverket-ai-2026-12-08T215519.png
security:
- kind: domain-security
  name: Husverket AB Domain Security
  slug: husverket-ai-domain-security
  summary_line: TLSv1.3
slug: husverket-ai
tags:
- Company
- Construction
- Real Estate
- Artificial Intelligence
- Sweden
website: https://husverket.ai/
---
