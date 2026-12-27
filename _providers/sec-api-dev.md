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
  href: https://artifacts.apis.io/sec-api-dev/hosts/sec-api-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sec-api-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/sec-api-dev/vendors/sec-api-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sec-api-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/sec-api-dev/packages/sec-api-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/sec-api-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/sec-api-dev/packages/sec-api-dev-packages.yml
  title: ''
  type: Packages
  url: packages/sec-api-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/sec-api-dev/security/sec-api-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sec-api-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sec-api.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sec-api-dev
coverage:
  checked: '2026-12-24'
  detail: sec-api.dev now serves only an HTTP 410 notice reading "SEC API has been discontinued" stating the API, MCP server and stream are switched off, and its registry-listed MCP remote /api/mcp returns 410 {"error":{"code":"discontinued"}}.
  evidence:
  - status: 410
    url: https://sec-api.dev/
  - status: 410
    url: https://sec-api.dev/api/mcp
  - status: 410
    url: https://sec-api.dev/openapi.json
  - status: 404
    url: https://api.sec-api.dev/
  reason: defunct
  state: none
created: '2026-12-24'
description: 'SEC API (sec-api.dev) was an independent developer API and MCP server for U.S. SEC EDGAR data: filings and full-text search, XBRL financial facts, Form 4 insider trades, 13F holdings, Form D and FDA catalysts, returned with source URLs. It was not affiliated with the SEC. The service has been discontinued: its site states that the API, MCP server and stream are switched off and no new accounts can be created, and every path on sec-api.dev now returns HTTP 410.'
layout: provider
modified: '2026-12-24'
name: SEC API
nav: Providers
network: true
overview: SEC API is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, SEC EDGAR, Financial Data, and Regulatory Filings.
random_paper: 38
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SEC API Domain Security
  slug: sec-api-dev-domain-security
  summary_line: TLSv1.3
slug: sec-api-dev
tags:
- Company
- Defunct
- SEC EDGAR
- Financial Data
- Regulatory Filings
- MCP
website: https://sec-api.dev/
---
