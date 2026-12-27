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
  score: 12.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/freerateupdate-com/llms/freerateupdate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freerateupdate-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/freerateupdate-com/mcp/freerateupdate-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freerateupdate-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/freerateupdate-com/well-known/freerateupdate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freerateupdate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/freerateupdate-com/hosts/freerateupdate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freerateupdate-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/freerateupdate-com/vendors/freerateupdate-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freerateupdate-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freerateupdate.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freerateupdate.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FreeRateUpdate
- group: auth
  href: https://artifacts.apis.io/freerateupdate-com/security/freerateupdate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freerateupdate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freerateupdate.com/
- group: company
  title: ''
  type: Blog
  url: https://www.freerateupdate.com/news/
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing API hosts and documentation pages.
  evidence:
  - status: 405
    url: https://fru-api.freerateupdate.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FreeRateUpdate publishes the lowest mortgage, home equity, and home loan rates and APRs verified from lenders and brokers in its network. Individual terms and eligibility vary. Users can compare rates for home loans and home equity, accessing up-to-date financial data across the United States.
image: https://www.freerateupdate.com/application/views/www/public/assets/img/social-media-link-preview/freerateupdate_1200x630.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at fru-api.freerateupdate.com.
  name: FreeRateUpdate MCP Server
  slug: freerateupdate-com-mcp-yml
modified: '2026-11-08'
name: FreeRateUpdate
nav: Providers
network: true
overview: 'FreeRateUpdate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Mortgage, Home Equity, Loans, and Rates.


  FreeRateUpdate''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 10.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freerateupdate-com/freerateupdate-com-2026-12-08T210807.png
security:
- kind: domain-security
  name: FreeRateUpdate Domain Security
  slug: freerateupdate-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freerateupdate-com
tags:
- Finance
- Mortgage
- Home Equity
- Loans
- Rates
- Company
website: https://freerateupdate.com/
---
