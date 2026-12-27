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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/importsfromchina-com/llms/importsfromchina-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/importsfromchina-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/importsfromchina-com/mcp/importsfromchina-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/importsfromchina-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/importsfromchina-com/well-known/importsfromchina-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/importsfromchina-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/importsfromchina-com/hosts/importsfromchina-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/importsfromchina-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/importsfromchina-com/vendors/importsfromchina-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/importsfromchina-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://importsfromchina.com/register-for-ifc-partner-referral-program/
- group: auth
  href: https://artifacts.apis.io/importsfromchina-com/security/importsfromchina-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/importsfromchina-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://importsfromchina.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://importsfromchina.com/mcp
  - status: 200
    url: https://importsfromchina.com/
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: Imports From China is a leading China import agent in India, offering door‑to‑door shipping, customs clearance, sea and air freight, and inspection services. Established in 2004, the company provides quotations for cargo, sourcing assistance, and end‑to‑end logistics solutions for Indian businesses seeking reliable Chinese suppliers.
layout: provider
mcp_servers:
- description: Remote MCP server at importsfromchina.com.
  name: Imports From China MCP Server
  slug: importsfromchina-com-mcp-yml
modified: '2026-11-12'
name: Imports From China
nav: Providers
network: true
overview: 'Imports From China is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Shipping, Import Export, China, and India.


  Imports From China''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 7.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.36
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
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
    - india-south-asia
  previous_composite: 6.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/importsfromchina-com/importsfromchina-com-2026-12-08T220220.png
security:
- kind: domain-security
  name: Imports From China Domain Security
  slug: importsfromchina-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: importsfromchina-com
tags:
- Logistics
- Shipping
- Import Export
- China
- India
- Freight
website: https://importsfromchina.com/
---
