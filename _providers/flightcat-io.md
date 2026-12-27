---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: open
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server (registry name io.flightcat/flightcat, serverInfo flightcat-flight-search 1.1.0) that searches live public airfare by flexible dates and broad destinations, returning
  name: Flightcat MCP Server
  slug: flightcat-mcp-server
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/flightcat-io/conventions/flightcat-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flightcat-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flightcat-io/authentication/flightcat-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flightcat-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/flightcat-io/mcp/flightcat-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flightcat-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/flightcat-io/hosts/flightcat-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flightcat-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/flightcat-io/integrations/flightcat-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/flightcat-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flightcat-io/vendors/flightcat-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flightcat-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flightcat-io/security/flightcat-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightcat-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flightcat.io/
- group: company
  title: ''
  type: About
  url: https://flightcat.io/about
- group: operate
  title: ''
  type: Support
  url: https://flightcat.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flightcat.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flightcat.io/privacy
- group: other
  title: ''
  type: ChatGPTApp
  url: https://chatgpt.com/plugins/plugin_asdk_app_6a792f0087f88191b0c51be32b4b37f1
created: '2026-12-25'
description: Flightcat is an AI-powered flight search service at flightcat.io for travellers with flexible plans. Users describe a trip in natural language (broad destinations, flexible dates, trip duration) and Flightcat turns it into real flight searches to surface cheap flexible fares from anywhere to everywhere. It is also offered as a ChatGPT app integration. The service is operated by Flightcat.io, doing business as Flightcat, and was surfaced to the API Evangelist network through the MCP registry.
examples:
- key_count: 3
  name: Flightcat Mcp Tools List
  slug: flightcat-io-mcp-tools-list
image: https://flightcat.io/opengraph-image.png
json_schemas:
- name: search_flights input
  property_count: 9
  slug: flightcat-io-search-flights-input
layout: provider
mcp_servers:
- description: Official remote streamable-HTTP MCP server from Flightcat (registry name io.flightcat/flightcat) that searches live public airfare by flexible dates and broad destinations, returning up to 10 itinerar
  name: Flightcat MCP Server
  slug: flightcat-mcp-server
modified: '2026-12-25'
name: Flightcat
nav: Providers
network: true
overview: 'Flightcat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Flights, Flight Search, and Artificial Intelligence.


  Flightcat''s developer surface includes authentication, support, and 11 more developer resources.'
plans:
- name: Flightcat Plans Pricing
  plan_count: 0
  slug: flightcat-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Flightcat Rate Limits
  slug: flightcat-io-rate-limits
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.42
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.4
    catalog_earned_first_party: 0.0
    catalog_gap: 72.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 16.3
    developer_ergonomics: 16.3
    discoverability: 68.3
    operational_transparency: 0.0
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
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Flightcat Authentication
  slug: flightcat-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Flightcat Domain Security
  slug: flightcat-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flightcat-io
tags:
- Company
- Travel
- Flights
- Flight Search
- Artificial Intelligence
- ChatGPT Apps
- MCP
website: https://flightcat.io/
---
