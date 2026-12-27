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
- description: MCP (Machine Connect Protocol) API providing inventory automation endpoints.
  name: StoreInvent MCP API
  slug: storeinvent-mcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/storeinvent-cz/llms/storeinvent-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storeinvent-cz-llms.txt
- group: other
  href: https://artifacts.apis.io/storeinvent-cz/hosts/storeinvent-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/storeinvent-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/storeinvent-cz/vendors/storeinvent-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/storeinvent-cz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/storeinvent-cz/security/storeinvent-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storeinvent-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.storeinvent.cz/
- group: docs
  title: ''
  type: Documentation
  url: https://www.storeinvent.cz/mcp/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.storeinvent.cz/ochrana-osobnich-udaju/
- group: operate
  title: ''
  type: Support
  url: https://www.storeinvent.cz/kontakt/
coverage:
  checked: '2026-11-26'
  detail: Provider only offers an MCP endpoint with no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 405
    url: https://www.storeinvent.cz/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Store Invent & Partners provides tailored inventory services, including stock inventory, asset inventory, audit of inventories, and store remodeling. They offer assisted inventory, price list audits, and an AI connector (MCP) for automation. Their solutions aim to reduce costs, improve stock management, and deliver detailed reporting for retailers and businesses across the Czech Republic.
image: https://www.storeinvent.cz/og-image-sip.jpg
layout: provider
modified: '2026-11-26'
name: Store Invent & Partners
nav: Providers
network: true
overview: 'Store Invent & Partners is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Inventory, Retail, Automation, and Czech Republic.


  Store Invent & Partners'' developer surface includes documentation, support, and 6 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Store Invent & Partners Domain Security
  slug: storeinvent-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: storeinvent-cz
tags:
- Company
- Inventory
- Retail
- Automation
- Czech Republic
website: https://www.storeinvent.cz/
---
