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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Swapper Agentic Access
  operation_count: 21
  slug: xmrtousdc-xyz-agentic-access
  summary_line: 21 operations · 10 acting
api_count: 1
apis:
- baseURL: https://xmrtousdc.xyz/api/v1
  baseurl_source: declared
  description: The agent API from Swapper — 16 operation(s) for agent.
  name: Swapper Agent API
  slug: xmrtousdc-xyz-agent-api
- baseURL: https://xmrtousdc.xyz/api/v1
  baseurl_source: declared
  description: The discovery API from Swapper — 3 operation(s) for discovery.
  name: Swapper Discovery API
  slug: xmrtousdc-xyz-discovery-api
- baseURL: https://xmrtousdc.xyz/api/v1
  baseurl_source: declared
  description: The swap API from Swapper — 1 operation(s) for swap.
  name: Swapper Swap API
  slug: xmrtousdc-xyz-swap-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/xmrtousdc-xyz/capabilities/xmrtousdc-xyz-capability-edges.yml
  title: Swapper Business Capability Map
  type: CapabilityMap
  url: capabilities/xmrtousdc-xyz-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/xmrtousdc-xyz/vendors/xmrtousdc-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xmrtousdc-xyz-vendors.yml
- group: agent
  href: https://artifacts.apis.io/xmrtousdc-xyz/agentic-access/xmrtousdc-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xmrtousdc-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/xmrtousdc-xyz/rules/xmrtousdc-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/xmrtousdc-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/xmrtousdc-xyz/json-ld/xmrtousdc-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xmrtousdc-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/xmrtousdc-xyz/vocabulary/xmrtousdc-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xmrtousdc-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xmrtousdc-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xmrtousdc-xyz/data-model/xmrtousdc-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xmrtousdc-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/xmrtousdc-xyz/conventions/xmrtousdc-xyz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xmrtousdc-xyz-conventions.yml
- group: design
  href: https://artifacts.apis.io/xmrtousdc-xyz/conventions/xmrtousdc-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xmrtousdc-xyz-conventions.yml
- group: design
  href: https://artifacts.apis.io/xmrtousdc-xyz/errors/xmrtousdc-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xmrtousdc-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xmrtousdc-xyz/conformance/xmrtousdc-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xmrtousdc-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xmrtousdc-xyz/llms/xmrtousdc-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xmrtousdc-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/xmrtousdc-xyz/a2a/xmrtousdc-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/xmrtousdc-xyz-a2a.yml
- group: build
  href: https://artifacts.apis.io/xmrtousdc-xyz/mcp/xmrtousdc-xyz-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/xmrtousdc-xyz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/xmrtousdc-xyz/mcp/xmrtousdc-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xmrtousdc-xyz-mcp.yml
- group: auth
  href: https://artifacts.apis.io/xmrtousdc-xyz/well-known/xmrtousdc-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xmrtousdc-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/xmrtousdc-xyz/well-known/xmrtousdc-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xmrtousdc-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/xmrtousdc-xyz/hosts/xmrtousdc-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xmrtousdc-xyz-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xmrtousdc.xyz/terms
- group: auth
  title: ''
  type: Security
  url: https://xmrtousdc.xyz/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xmrtousdc.xyz/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xmrtousdc.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://xmrtousdc.xyz/api/v1/agent/quickstart
- group: auth
  href: https://artifacts.apis.io/xmrtousdc-xyz/security/xmrtousdc-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xmrtousdc-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xmrtousdc-xyz/security/xmrtousdc-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xmrtousdc-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xmrtousdc.xyz/
created: '2026-11-28'
description: Swapper is a decentralized swap service that enables users and AI agents to exchange Monero (XMR) for USDC on the Arbitrum One network without requiring accounts, KYC, or wallet connections. It provides a public MCP endpoint and an Agent API, detailed in an OpenAPI spec, allowing automated quoting, order creation, and tracking. The service emphasizes privacy, with no user accounts, and offers support via email. It also publishes legal documents such as privacy policy, terms of service, and security information.
json_schemas:
- name: AgentQuoteRequest
  property_count: 8
  slug: xmrtousdc-xyz-agent-quote-request
- name: AgentSwapRequest
  property_count: 7
  slug: xmrtousdc-xyz-agent-swap-request
- name: Capabilities
  property_count: 20
  slug: xmrtousdc-xyz-capabilities
- name: CreateResponse
  property_count: 8
  slug: xmrtousdc-xyz-create-response
- name: QuoteResponse
  property_count: 4
  slug: xmrtousdc-xyz-quote-response
- name: StatusResponse
  property_count: 7
  slug: xmrtousdc-xyz-status-response
jsonld:
- class_count: 39
  name: Xmrtousdc Xyz Context
  property_count: 138
  slug: xmrtousdc-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at xmrtousdc.xyz.
  name: Swapper MCP Server
  slug: xmrtousdc-xyz-mcp-yml
modified: '2026-11-28'
name: Swapper
nav: Providers
network: true
overview: 'Swapper publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agent API, Discovery API, and Swap API. Tagged areas include Swap, Cryptocurrency, DeFi, and Agents.


  The Swapper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Swapper''s developer surface includes documentation, API reference, and 25 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Swapper API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 8
  slug: xmrtousdc-xyz-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.49
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 65.8
    developer_ergonomics: 18.0
    discoverability: 73.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Swapper Domain Security
  slug: xmrtousdc-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Swapper Vulnerability Disclosure
  slug: xmrtousdc-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: xmrtousdc-xyz-swap-flow
  slug: xmrtousdc-xyz-swap-flow
  url: https://artifacts.apis.io/xmrtousdc-xyz/skills/xmrtousdc-xyz-swap-flow.md
slug: xmrtousdc-xyz
tags:
- Swap
- Cryptocurrency
- DeFi
- Agents
website: https://xmrtousdc.xyz/
---
