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
    agent_card: flavored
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
  score: 6.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public read‑only API providing deal and pricing data for VPN and streaming services.
  name: BillWatch API
  slug: billwatch-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://getbillwatchdog.com/privacy.html
- group: agent
  href: https://artifacts.apis.io/getbillwatchdog-com/llms/getbillwatchdog-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getbillwatchdog-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getbillwatchdog-com/a2a/getbillwatchdog-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getbillwatchdog-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/getbillwatchdog-com/mcp/getbillwatchdog-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/getbillwatchdog-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getbillwatchdog-com/mcp/getbillwatchdog-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getbillwatchdog-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/getbillwatchdog-com/well-known/getbillwatchdog-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getbillwatchdog-com-security.txt
- group: agent
  href: https://artifacts.apis.io/getbillwatchdog-com/well-known/getbillwatchdog-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getbillwatchdog-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getbillwatchdog-com/hosts/getbillwatchdog-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getbillwatchdog-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getbillwatchdog-com/vendors/getbillwatchdog-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getbillwatchdog-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getbillwatchdog-com/security/getbillwatchdog-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getbillwatchdog-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getbillwatchdog-com/security/getbillwatchdog-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getbillwatchdog-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getbillwatchdog.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getbillwatchdog.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://getbillwatchdog.com/api.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getbillwatchdog.com/privacy
coverage:
  checked: '2026-11-09'
  detail: The API documentation page provides only HTML with no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://getbillwatchdog.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Bill Watchdog provides a read‑only public API that aggregates and compares subscription pricing for VPN and streaming services. It offers endpoints to list current deals, category‑specific offers, and historical price data, enabling agents and developers to build tools that help users find cheaper plans. The service is openly accessible without authentication, targeting AI agents and developers needing up‑to‑date pricing information.
layout: provider
mcp_servers:
- description: Remote MCP server at getbillwatchdog.com.
  name: Bill Watchdog MCP Server
  slug: getbillwatchdog-com-mcp-yml
modified: '2026-11-09'
name: Bill Watchdog
nav: Providers
network: true
overview: 'Bill Watchdog is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include VPN and Streaming.


  Bill Watchdog''s developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.81
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.3
    operational_transparency: 9.5
  previous_composite: 13.8
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getbillwatchdog-com/getbillwatchdog-com-2026-12-08T211958.png
security:
- kind: domain-security
  name: Bill Watchdog Domain Security
  slug: getbillwatchdog-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Bill Watchdog Vulnerability Disclosure
  slug: getbillwatchdog-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getbillwatchdog-com
tags:
- VPN
- Streaming
website: https://getbillwatchdog.com/
---
