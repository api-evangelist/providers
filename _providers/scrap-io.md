---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    markdown_negotiation: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Scrap.io provides a service that scrapes Google Maps, Apple Maps and Bing Maps to extract business data via an API.
  name: Scrap.io API
  slug: scrapio-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/scrap-io/plans/scrap-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrap-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/scrap-io/authentication/scrap-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrap-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/scrap-io/llms/scrap-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrap-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/scrap-io/mcp/scrap-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scrap-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/scrap-io/well-known/scrap-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrap-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrap-io/hosts/scrap-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scrap-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/scrap-io/vendors/scrap-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scrap-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrap.io/terms
- group: operate
  title: ''
  type: Support
  url: https://help.scrap.io/en
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scrap.io/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrap.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://scrap.io/pricing
- group: start
  title: ''
  type: Login
  url: https://scrap.io/app/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/julienarcin
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scrap.io/
- group: auth
  href: https://artifacts.apis.io/scrap-io/security/scrap-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrap-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrap.io/
coverage:
  detail: Documentation is publicly available but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://docs.scrap.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Scrap.io provides a service that scrapes Google Maps, Apple Maps and Bing Maps to extract business data such as emails, phone numbers and other contact information across 195 countries. Users can try a free 7‑day trial and integrate the data via the API for lead generation and market research.
image: https://d12hjhidykbav5.cloudfront.net/b2404c0b-294f-43a6-8624-c4eec8cd2a82/images/logo-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at help.scrap.io.
  name: Scrap.io MCP Server
  slug: scrap-io-mcp-yml
modified: '2026-12-24'
name: Scrap.io
nav: Providers
network: true
overview: 'Scrap.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Lead Generation, Data Extraction, Maps-Scraping, and Business Intelligence.


  Scrap.io''s developer surface includes authentication, support, pricing, documentation, and 13 more developer resources.'
plans:
- name: Scrap.io Plans Pricing
  plan_count: 9
  slug: scrap-io-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 25.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Scrap.io Authentication
  slug: scrap-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Scrap.io Domain Security
  slug: scrap-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scrap-io
tags:
- Lead Generation
- Data Extraction
- Maps-Scraping
- Business Intelligence
website: https://scrap.io/
---
