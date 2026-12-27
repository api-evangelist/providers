---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP, JSON-RPC at /api/mcp, server name eternaldream v1.0.0) advertised in the company's /.well-known/ai-catalog.json. Its six tools search license-ver
  name: Eternal Dream MCP Server
  slug: mcp-server
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/eternaldream-io/plans/eternaldream-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eternaldream-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eternaldream-io/conventions/eternaldream-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/eternaldream-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/eternaldream-io/conventions/eternaldream-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eternaldream-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/eternaldream-io/authentication/eternaldream-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eternaldream-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eternaldream-io/scopes/eternaldream-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eternaldream-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/eternaldream-io/conformance/eternaldream-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eternaldream-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eternaldream-io/llms/eternaldream-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eternaldream-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/eternaldream-io/mcp/eternaldream-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eternaldream-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eternaldream-io/well-known/eternaldream-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eternaldream-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/eternaldream-io/hosts/eternaldream-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eternaldream-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/eternaldream-io/integrations/eternaldream-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/eternaldream-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eternaldream-io/vendors/eternaldream-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/eternaldream-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eternaldream-io/security/eternaldream-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eternaldream-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eternaldream.io/
- group: company
  title: ''
  type: About
  url: https://eternaldream.io/about
- group: start
  title: ''
  type: GettingStarted
  url: https://eternaldream.io/get-started
- group: company
  title: ''
  type: Blog
  url: https://eternaldream.io/blog
- group: company
  title: ''
  type: Newsroom
  url: https://eternaldream.io/press
- group: operate
  title: ''
  type: Support
  url: https://eternaldream.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eternaldream.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eternaldream.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://eternaldream.io/llms.txt
- group: other
  title: ''
  type: X
  url: https://x.com/deathtech_
created: '2026-12-25'
description: 'Eternal Dream (legal name Eternal Dream Inc) is an online funeral service marketplace for the United States, founded by Nikola Spadijer. Families use it to find license-verified funeral homes, compare services and itemized FTC Funeral Rule pricing side by side, and arrange or pre-plan burial, cremation and green burial online with 24/7 support. Eternal Dream is a marketplace rather than a funeral home: services are provided by independent, state-licensed funeral homes. Its AI catalog advertises an Eternal Dream MCP Server for searching providers, reading price lists and requesting consultations.'
examples:
- key_count: 3
  name: Eternal Dream Mcp Initialize Response
  slug: eternaldream-io-mcp-initialize-response
- key_count: 3
  name: Eternal Dream Mcp Tools List Response
  slug: eternaldream-io-mcp-tools-list-response
image: https://eternaldream.io/Transparent_logo_circle.png
json_schemas:
- name: eternaldream_explain_options
  property_count: 2
  slug: eternaldream-io-explain-options-input
- name: eternaldream_get_price_list
  property_count: 2
  slug: eternaldream-io-get-price-list-input
- name: eternaldream_get_provider
  property_count: 1
  slug: eternaldream-io-get-provider-input
- name: eternaldream_get_request_status
  property_count: 1
  slug: eternaldream-io-get-request-status-input
- name: eternaldream_request_consultation
  property_count: 9
  slug: eternaldream-io-request-consultation-input
- name: eternaldream_search_providers
  property_count: 7
  slug: eternaldream-io-search-providers-input
layout: provider
mcp_servers:
- description: Official remote MCP server advertised by Eternal Dream in its /.well-known/ai-catalog.json (entry urn:air:eternaldream.io:mcp:server, type application/mcp-server-card+json, version 1.0.0). Its six too
  name: Eternal Dream MCP Server
  slug: eternal-dream-mcp-server
modified: '2026-12-25'
name: Eternal Dream
nav: Providers
network: true
overview: 'Eternal Dream is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Funeral Services, Marketplace, Death Care, and Funeral Planning.


  Eternal Dream''s developer surface includes authentication, getting-started guide, engineering blog, support, and 19 more developer resources.'
plans:
- name: Eternal Dream Plans Pricing
  plan_count: 1
  slug: eternaldream-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Eternal Dream Rate Limits
  slug: eternaldream-io-rate-limits
scopes:
- name: Eternal Dream Scopes
  scope_count: 2
  slug: eternaldream-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 28.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.48
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.0
    catalog_earned_first_party: 8.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 22.1
    developer_ergonomics: 30.2
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Eternal Dream Authentication
  slug: eternaldream-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Eternal Dream Domain Security
  slug: eternaldream-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eternaldream-io
tags:
- Company
- Funeral Services
- Marketplace
- Death Care
- Funeral Planning
- Cremation
- MCP
website: https://eternaldream.io/
---
