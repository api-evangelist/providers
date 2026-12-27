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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal for Venues Abroad providing access to venue data.
  name: Venues Abroad API
  slug: venues-abroad-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/venuesabroad-com/llms/venuesabroad-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/venuesabroad-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/venuesabroad-com/mcp/venuesabroad-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/venuesabroad-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/venuesabroad-com/hosts/venuesabroad-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/venuesabroad-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/venuesabroad-com/vendors/venuesabroad-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/venuesabroad-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.venuesabroad.com/
- group: auth
  href: https://artifacts.apis.io/venuesabroad-com/security/venuesabroad-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venuesabroad-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://venuesabroad.com/
- group: other
  title: ''
  type: Imprint
  url: https://venuesabroad.com/imprint
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://venuesabroad.com/privacy
coverage:
  checked: '2026-11-28'
  detail: The developer portal at https://dev.venuesabroad.com/ provides documentation but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts are available.
  evidence:
  - status: 200
    url: https://dev.venuesabroad.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Venues Abroad is a directory of wedding venues and planners across Portugal, providing detailed listings, photos, capacity, and exclusive‑use information. The site is operated by Wilde Horndt LLC and includes data on over 300 venues, with transparent privacy practices and no tracking cookies.
image: https://venuesabroad.com/media/places/portugal-e0cd5979-og-en-v1.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at venuesabroad.com.
  name: Venues Abroad MCP Server
  slug: venuesabroad-com-mcp-yml
modified: '2026-11-27'
name: Venues Abroad
nav: Providers
network: true
overview: 'Venues Abroad is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Directory, Wedding, Portugal, Venues, and Data.


  Venues Abroad''s developer surface includes documentation and 8 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.69
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Venues Abroad Domain Security
  slug: venuesabroad-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: venuesabroad-com
tags:
- Directory
- Wedding
- Portugal
- Venues
- Data
website: https://venuesabroad.com/
---
