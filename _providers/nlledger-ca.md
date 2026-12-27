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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public spending records API provided via MCP
  name: NL Ledger API
  slug: nl-ledger-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/nlledger-ca/llms/nlledger-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nlledger-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/nlledger-ca/mcp/nlledger-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nlledger-ca-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nlledger-ca/well-known/nlledger-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nlledger-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/nlledger-ca/hosts/nlledger-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nlledger-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/nlledger-ca/vendors/nlledger-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nlledger-ca-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://nlledger.ca/help/
- group: auth
  href: https://artifacts.apis.io/nlledger-ca/security/nlledger-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nlledger-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nlledger.ca/
- group: company
  title: ''
  type: About
  url: https://nlledger.ca/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nlledger.ca/terms/
coverage:
  checked: '2026-11-19'
  detail: MCP endpoint provides data but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract
  evidence:
  - status: 200
    url: https://nlledger.ca/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NL Ledger is an independent, non‑commercial project that aggregates public spending records from the Government of Newfoundland and Labrador, the House of Assembly and the Government of Canada. It gathers over 145,000 records, cleans and combines them using automated scripts, and presents the data in an accessible format for citizens to explore contracts, expenses and salaries. The site includes methods, sources and transparency about its data processing, and operates in beta with no advertising or user accounts.
image: https://nlledger.ca/share/static/0bb1cb7e3f256f60a221381ac9b46bf5170cdcdb0a0925bf51576ac66ed8aae4.png
layout: provider
mcp_servers:
- description: Remote MCP server at nlledger.ca.
  name: NL Ledger MCP Server
  slug: nlledger-ca-mcp-yml
modified: '2026-11-19'
name: NL Ledger
nav: Providers
network: true
overview: 'NL Ledger is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Transparency, Data, Public Spending, and Canada.


  NL Ledger''s developer surface includes support and 9 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.3
      score: 5.1
      weight: 0.15
    base: 9.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.08
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NL Ledger Domain Security
  slug: nlledger-ca-domain-security
  summary_line: DMARC
slug: nlledger-ca
tags:
- Government
- Transparency
- Data
- Public Spending
- Canada
website: https://nlledger.ca/
---
