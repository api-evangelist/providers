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
  band: agent-ready
  dimensions:
    agent_card: near-conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 1
  name: Swarmio Agentic Access
  operation_count: 62
  slug: ioswarm-io-agentic-access
  summary_line: 62 operations · 35 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://ioswarm.io
  baseurl_source: declared
  description: The Auth API from Swarmio — 1 operation(s) for auth.
  name: Swarmio Auth API
  slug: ioswarm-io-auth-api
- baseURL: https://ioswarm.io
  baseurl_source: declared
  description: The Billing API from Swarmio — 1 operation(s) for billing.
  name: Swarmio Billing API
  slug: ioswarm-io-billing-api
- baseURL: https://ioswarm.io
  baseurl_source: declared
  description: The Feeds API from Swarmio — 12 operation(s) for feeds.
  name: Swarmio Feeds API
  slug: ioswarm-io-feeds-api
- baseURL: https://ioswarm.io
  baseurl_source: declared
  description: The Llms.txt API from Swarmio — 1 operation(s) for llms.txt.
  name: Swarmio Llms.txt API
  slug: ioswarm-io-llms-txt-api
- baseURL: https://ioswarm.io
  baseurl_source: declared
  description: The Market API from Swarmio — 1 operation(s) for market.
  name: Swarmio Market API
  slug: ioswarm-io-market-api
- baseURL: https://ioswarm.io
  baseurl_source: declared
  description: The News API from Swarmio — 1 operation(s) for news.
  name: Swarmio News API
  slug: ioswarm-io-news-api
- baseURL: https://ioswarm.io
  baseurl_source: declared
  description: The Pulse API from Swarmio — 1 operation(s) for pulse.
  name: Swarmio Pulse API
  slug: ioswarm-io-pulse-api
- baseURL: https://ioswarm.io
  baseurl_source: declared
  description: The Search API from Swarmio — 2 operation(s) for search.
  name: Swarmio Search API
  slug: ioswarm-io-search-api
- baseURL: https://ioswarm.io
  baseurl_source: declared
  description: The Video API from Swarmio — 2 operation(s) for video.
  name: Swarmio Video API
  slug: ioswarm-io-video-api
- baseURL: https://ioswarm.io
  baseurl_source: declared
  description: The X402 API from Swarmio — 23 operation(s) for x402.
  name: Swarmio X402 API
  slug: ioswarm-io-x402-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/ioswarm-io/capabilities/ioswarm-io-capability-edges.yml
  title: Swarmio Business Capability Map
  type: CapabilityMap
  url: capabilities/ioswarm-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ioswarm-io/agentic-access/ioswarm-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ioswarm-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ioswarm-io/rules/ioswarm-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ioswarm-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ioswarm-io/json-ld/ioswarm-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ioswarm-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ioswarm-io/vocabulary/ioswarm-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ioswarm-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ioswarm-io/data-model/ioswarm-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ioswarm-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/ioswarm-io/errors/ioswarm-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ioswarm-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ioswarm-io/conformance/ioswarm-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ioswarm-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ioswarm-io/llms/ioswarm-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ioswarm-io-llms.txt
- group: other
  href: https://artifacts.apis.io/ioswarm-io/a2a/ioswarm-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ioswarm-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/ioswarm-io/mcp/ioswarm-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ioswarm-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ioswarm-io/mcp/ioswarm-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ioswarm-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/ioswarm-io/hosts/ioswarm-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ioswarm-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ioswarm-io/vendors/ioswarm-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ioswarm-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ioswarm.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ioswarm.io/privacy
- group: auth
  href: https://artifacts.apis.io/ioswarm-io/authentication/ioswarm-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ioswarm-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ioswarm-io/security/ioswarm-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ioswarm-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ioswarm.io/
created: '2026-11-12'
description: Swarmio (ioswarm.io) offers a hosted AI agent harness that performs deep research, news briefs, finance analysis, product comparisons, trip planning, training plans, astrology, design mockups, and security audits. Users can submit queries via web, REST, MCP, or A2A, receive cited reports with sources, and pay per run using credit cards or USDC on Base. The platform provides a no‑code solution for agents to leverage AI without building infrastructure.
image: https://ioswarm.io/assets/og.png
json_schemas:
- name: AuthConfig
  property_count: 3
  slug: ioswarm-io-auth-config
- name: CryptoTerms
  property_count: 9
  slug: ioswarm-io-crypto-terms
- name: Pulse
  property_count: 8
  slug: ioswarm-io-pulse
jsonld:
- class_count: 15
  name: Ioswarm Io Context
  property_count: 56
  slug: ioswarm-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at ioswarm.io.
  name: Swarmio MCP Server
  slug: ioswarm-io-mcp-yml
modified: '2026-11-12'
name: Swarmio
nav: Providers
network: true
overview: 'Swarmio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Auth API, Billing API, Feeds API, and 7 more. Tagged areas include Deep Research, News Briefs, Finance, Product Comparisons, and Trip Planning.


  The Swarmio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Swarmio''s developer surface includes authentication and 18 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Swarmio API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 8
  slug: ioswarm-io-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.59
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ioswarm-io/ioswarm-io-2026-12-08T221156.png
security:
- kind: authentication
  name: Swarmio Authentication
  slug: ioswarm-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Swarmio Domain Security
  slug: ioswarm-io-domain-security
  summary_line: TLSv1.3
slug: ioswarm-io
tags:
- Deep Research
- News Briefs
- Finance
- Product Comparisons
- Trip Planning
- Design Studio
- Hosted Harness
website: https://ioswarm.io/
---
