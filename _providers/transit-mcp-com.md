---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Transit MCP Agentic Access
  operation_count: 12
  slug: transit-mcp-com-agentic-access
  summary_line: 12 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://transit-mcp.com
  baseurl_source: declared
  description: 'Feedback: Report problems or ask for new data.'
  name: Transit MCP Feedback API
  slug: transit-mcp-com-feedback-api
- baseURL: https://transit-mcp.com
  baseurl_source: declared
  description: 'Maps: Addresses, coordinates and places nearby.'
  name: Transit MCP Maps API
  slug: transit-mcp-com-maps-api
- baseURL: https://transit-mcp.com
  baseurl_source: declared
  description: 'Public transport: Stops, next departures and service alerts for buses, trams, subways and trains.'
  name: Transit MCP Transit API
  slug: transit-mcp-com-transit-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/transit-mcp-com/agentic-access/transit-mcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transit-mcp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/transit-mcp-com/plans/transit-mcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transit-mcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/transit-mcp-com/rules/transit-mcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/transit-mcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/transit-mcp-com/json-ld/transit-mcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transit-mcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/transit-mcp-com/vocabulary/transit-mcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transit-mcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/transit-mcp-com/data-model/transit-mcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transit-mcp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/transit-mcp-com/security/transit-mcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/transit-mcp-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/transit-mcp-com/errors/transit-mcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transit-mcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transit-mcp-com/conformance/transit-mcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transit-mcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transit-mcp-com/llms/transit-mcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transit-mcp-com-llms.txt
- group: build
  href: https://artifacts.apis.io/transit-mcp-com/mcp/transit-mcp-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/transit-mcp-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/transit-mcp-com/mcp/transit-mcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/transit-mcp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/transit-mcp-com/well-known/transit-mcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transit-mcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/transit-mcp-com/well-known/transit-mcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transit-mcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/transit-mcp-com/well-known/transit-mcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transit-mcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/transit-mcp-com/hosts/transit-mcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transit-mcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/transit-mcp-com/vendors/transit-mcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transit-mcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transit-mcp.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://transit-mcp.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transit-mcp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://transit-mcp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://transit-mcp.com/login
- group: company
  title: ''
  type: Blog
  url: https://transit-mcp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://transit-mcp.com/connect
- group: auth
  href: https://artifacts.apis.io/transit-mcp-com/authentication/transit-mcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transit-mcp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/transit-mcp-com/security/transit-mcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/transit-mcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transit-mcp-com/security/transit-mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transit-mcp-com-domain-security.yml
- group: company
  href: https://transit-mcp.com/
  title: ''
  type: Website
  url: https://transit-mcp.com/?ref=apisio
- group: docs
  title: ''
  type: Documentation
  url: https://transit-mcp.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://transit-mcp.com/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://transit-mcp.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://transit-mcp.com/openapi.json
created: '2026-12-16'
description: Transit MCP provides a public transport API and MCP server for AI agents, offering data on stops, next departures with real‑time delays, service alerts, and geographic coordinates for any address. The service covers multiple cities and regions where transport agencies publish free timetable feeds, delivering up to 1,000 free calls per month with optional paid credits. It supports integration with AI assistants like Claude, ChatGPT, and custom applications via a unified REST or MCP interface.
image: https://transit-mcp.com/icon.png
jsonld:
- class_count: 1
  name: Transit Mcp Com Context
  property_count: 6
  slug: transit-mcp-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at transit-mcp.com.
  name: Transit MCP MCP Server
  slug: transit-mcp-com-mcp-yml
modified: '2026-12-16'
name: Transit MCP
nav: Providers
network: true
overview: 'Transit MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Feedback API, Maps API, and Transit API. Tagged areas include Company, Public Transport, AI Integration, and Real-Time Data.


  The Transit MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Transit MCP''s developer surface includes pricing, engineering blog, getting-started guide, authentication, documentation, API reference, and 26 more developer resources.'
plans:
- name: Transit MCP Plans Pricing
  plan_count: 4
  slug: transit-mcp-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Transit MCP API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: transit-mcp-com-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.84
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 41.9
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Transit MCP Authentication
  slug: transit-mcp-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Transit MCP Domain Security
  slug: transit-mcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Transit MCP Vulnerability Disclosure
  slug: transit-mcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: transit-mcp-com
tags:
- Company
- Public Transport
- AI Integration
- Real-Time Data
website: https://transit-mcp.com/
---
