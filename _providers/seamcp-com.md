---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides data endpoints for Southeast Asian e‑commerce, ride‑hailing, and market data via the SEA MCP platform.
  name: Sea MCP API
  slug: sea-mcp-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/seamcp-com/mcp/seamcp-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/seamcp-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/seamcp-com/llms/seamcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seamcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/seamcp-com/well-known/seamcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seamcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/seamcp-com/hosts/seamcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seamcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/seamcp-com/vendors/seamcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seamcp-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SeaMCP
- group: auth
  href: https://artifacts.apis.io/seamcp-com/security/seamcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seamcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seamcp.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seamcp.com/terms
- group: commercial
  href: https://artifacts.apis.io/seamcp-com/terms/seamcp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seamcp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seamcp-com/eligibility/seamcp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seamcp-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/seamcp-com/data-license/seamcp-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seamcp-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: OAuth protected resource requires authentication, preventing public access to the API.
  evidence:
  - status: 200
    url: https://seamcp.com/.well-known/oauth-protected-resource
  reason: partner-login
  state: gated
created: '2026-10-29'
description: SEA MCP (seamcp.com) provides Southeast Asia data for AI agents, aggregating publicly available information from platforms such as Shopee, Grab, and the Indonesia Stock Exchange (IDX). The service offers MCP endpoints that return structured data via simple HTTP URLs, enabling developers to integrate regional e‑commerce, ride‑hailing, and market data into AI applications without scraping. Users sign in with Google and receive a free quota of 100 tool calls per month. The platform emphasizes responsible use, with clear terms of service and usage limits. It is positioned as a data‑as‑a‑service layer for AI assistants operating in Southeast Asian markets.
layout: provider
modified: '2026-10-29'
name: seamcp-com
nav: Providers
network: true
overview: seamcp-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, Southeast Asia, Data, Artificial Intelligence, and Shopee.
plans:
- name: seamcp-com Plans Pricing
  plan_count: 0
  slug: seamcp-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: seamcp-com Rate Limits
  slug: seamcp-com-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 11.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.38
  coverage:
    artifact_dirs: 25
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 71.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seamcp-com/seamcp-com-2026-11-03T142905.png
security:
- kind: authentication
  name: seamcp-com Authentication
  slug: seamcp-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: seamcp-com Domain Security
  slug: seamcp-com-domain-security
  summary_line: TLSv1.3
slug: seamcp-com
tags:
- MCP
- Southeast Asia
- Data
- Artificial Intelligence
- Shopee
- Grab
- IDX
website: https://seamcp.com/
---
