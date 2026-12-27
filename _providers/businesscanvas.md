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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/businesscanvas/llms/businesscanvas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/businesscanvas-llms.txt
- group: other
  href: https://artifacts.apis.io/businesscanvas/hosts/businesscanvas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/businesscanvas-hosts.yml
- group: other
  href: https://artifacts.apis.io/businesscanvas/vendors/businesscanvas-vendors.yml
  title: ''
  type: Vendors
  url: vendors/businesscanvas-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.businesscanvas.io/blog
- group: auth
  href: https://artifacts.apis.io/businesscanvas/security/businesscanvas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/businesscanvas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.businesscanvas.io
coverage:
  checked: '2026-10-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered on any host.
  evidence:
  - status: 0
    url: https://api.businesscanvas.io/openapi.json
  - status: 400
    url: https://www.businesscanvas.io/openio
  - status: 301
    url: https://businesscanvas.io/openapi.json
  - status: 200
    url: https://dashboard.businesscanvas.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Business Canvas is a business development and client acquisition advisory firm helping established B2B service businesses strengthen market positioning, attract better-fit clients, and develop more effective acquisition approaches around buyer behavior. It offers a 4‑Pillar Accelerator Program and strategic consulting to improve revenue growth and client quality for service firms.
image: https://static.wixstatic.com/media/dc890e_ecf89fdff77a40ee925d54e9b7db08be%7Emv2.png/v1/fit/w_2500,h_1330,al_c/dc890e_ecf89fdff77a40ee925d54e9b7db08be%7Emv2.png
layout: provider
modified: '2026-10-06'
name: Businesscanvas
nav: Providers
network: true
overview: 'Businesscanvas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Consulting, Client Acquisition, and Business Development.


  Businesscanvas'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.07
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/businesscanvas/businesscanvas-2026-11-03T122811.png
security:
- kind: domain-security
  name: Businesscanvas Domain Security
  slug: businesscanvas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: businesscanvas
tags:
- Company
- B2B
- Consulting
- Client Acquisition
- Business Development
website: https://www.businesscanvas.io
---
