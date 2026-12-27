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
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Open GROW discovery, deterministic Arabic/English resolution, provider-aligned accountless non-effect invocation across Legal, Workforce, Business and Government services.
  name: SAASH Agent Connector
  slug: saash-agent-connector
- baseURL: https://saash-gateway.vercel.app
  baseurl_source: declared
  description: The Connector API from SAASH — 2 operation(s) for connector.
  name: SAASH Connector API
  slug: saash-gateway-connector-api
- baseURL: https://saash-gateway.vercel.app
  baseurl_source: declared
  conformant_ops: 0
  description: The Discovery API from SAASH — 1 operation(s) for discovery.
  name: SAASH Discovery API
  slug: saash-gateway-discovery-api
- baseURL: https://saash-gateway.vercel.app
  baseurl_source: declared
  description: The Grow API from SAASH — 3 operation(s) for grow.
  name: SAASH Grow API
  slug: saash-gateway-grow-api
- baseURL: https://saash-gateway.vercel.app
  baseurl_source: declared
  description: The Invoke API from SAASH — 1 operation(s) for invoke.
  name: SAASH Invoke API
  slug: saash-gateway-invoke-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/saash-gateway/capabilities/saash-gateway-capability-edges.yml
  title: SAASH Business Capability Map
  type: CapabilityMap
  url: capabilities/saash-gateway-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/saash-gateway/hosts/saash-gateway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saash-gateway-hosts.yml
- group: other
  href: https://artifacts.apis.io/saash-gateway/vendors/saash-gateway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saash-gateway-vendors.yml
- group: auth
  href: https://artifacts.apis.io/saash-gateway/security/saash-gateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saash-gateway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saash-gateway.vercel.app
- group: docs
  title: ''
  type: APIReference
  url: https://saash-gateway.vercel.app/openapi.json
- group: other
  title: ''
  type: APIsJSON
  url: https://saash-gateway.vercel.app/.well-known/apis.json
- group: other
  title: ''
  type: APICatalog
  url: https://saash-gateway.vercel.app/.well-known/api-catalog
- group: other
  title: ''
  type: AgentCard
  url: https://saash-gateway.vercel.app/.well-known/agent-card.json
- group: agent
  title: ''
  type: MCPServer
  url: https://saash-gateway.vercel.app/api/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://saash-gateway.vercel.app/llms.txt
created: '2026-10-28'
description: SAASH provides a bilingual Saudi government, business, legal, and workforce service discovery platform. It offers a unified gateway for agents to access Saudi governmental services, business registration, legal compliance, and workforce management in both Arabic and English. The platform aggregates various official Saudi APIs, presenting them through a single interface while emphasizing privacy and non-execution of government functions.
layout: provider
mcp_servers:
- description: MCP Streamable HTTP endpoint
  name: SAASH MCP Server
  slug: mcp
modified: '2026-10-28'
name: SAASH
nav: Providers
network: true
overview: 'SAASH publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Connector API, Discovery API, Grow API, and 2 more. Tagged areas include Company.


  SAASH''s developer surface includes API reference and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 20.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.25
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 45.2
    developer_ergonomics: 7.0
    discoverability: 78.6
    operational_transparency: 0.0
  previous_composite: 18.2
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/saash-gateway/saash-gateway-2026-11-03T142622.png
security:
- kind: domain-security
  name: SAASH Domain Security
  slug: saash-gateway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saash-gateway
tags:
- Company
website: https://saash-gateway.vercel.app
---
