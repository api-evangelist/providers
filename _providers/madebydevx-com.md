---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: DevX Agentic Access
  operation_count: 11
  slug: madebydevx-com-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- description: Read-only remote MCP server (streamable HTTP, stateless JSON-RPC) exposing AgentGas helper tools for ensure-gas, quotes, capacity, wallet loyalty, credit messages, order status and how-to-buy instruct
  name: AgentGas MCP Server
  slug: agentgas-mcp
- baseURL: https://agentgas.madebydevx.com
  baseurl_source: declared
  description: The Credit API from DevX, for credit.
  name: DevX Credit API
  slug: madebydevx-com-credit-api
- baseURL: https://agentgas.madebydevx.com
  baseurl_source: declared
  description: The Ensure API from DevX, for ensure.
  name: DevX Ensure API
  slug: madebydevx-com-ensure-api
- baseURL: https://agentgas.madebydevx.com
  baseurl_source: declared
  description: The gas API from DevX, for gas.
  name: DevX Gas API
  slug: madebydevx-com-gas-api
- baseURL: https://agentgas.madebydevx.com
  baseurl_source: declared
  description: The Health API from DevX, for health.
  name: DevX Health API
  slug: madebydevx-com-health-api
- baseURL: https://agentgas.madebydevx.com
  baseurl_source: declared
  description: The Order API from DevX, for order.
  name: DevX Order API
  slug: madebydevx-com-order-api
- baseURL: https://agentgas.madebydevx.com
  baseurl_source: declared
  description: The Quote API from DevX, for quote.
  name: DevX Quote API
  slug: madebydevx-com-quote-api
- baseURL: https://agentgas.madebydevx.com
  baseurl_source: declared
  description: The Status API from DevX, for status.
  name: DevX Status API
  slug: madebydevx-com-status-api
- baseURL: https://agentgas.madebydevx.com
  baseurl_source: declared
  description: The Wallet API from DevX, for wallet.
  name: DevX Wallet API
  slug: madebydevx-com-wallet-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/madebydevx-com/agentic-access/madebydevx-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/madebydevx-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/madebydevx-com/rate-limits/madebydevx-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/madebydevx-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/madebydevx-com/plans/madebydevx-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/madebydevx-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/madebydevx-com/rules/madebydevx-com-rules.yml
  title: ''
  type: Spectral
  url: rules/madebydevx-com-rules.yml
- group: design
  href: https://artifacts.apis.io/madebydevx-com/json-ld/madebydevx-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/madebydevx-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/madebydevx-com/vocabulary/madebydevx-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/madebydevx-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/madebydevx-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/madebydevx-com/data-model/madebydevx-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/madebydevx-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/madebydevx-com/conventions/madebydevx-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/madebydevx-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/madebydevx-com/conventions/madebydevx-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/madebydevx-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/madebydevx-com/authentication/madebydevx-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/madebydevx-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/madebydevx-com/lifecycle/madebydevx-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/madebydevx-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/madebydevx-com/errors/madebydevx-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/madebydevx-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/madebydevx-com/conformance/madebydevx-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/madebydevx-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/madebydevx-com/llms/madebydevx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/madebydevx-com-llms.txt
- group: other
  href: https://artifacts.apis.io/madebydevx-com/a2a/madebydevx-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/madebydevx-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/madebydevx-com/mcp/madebydevx-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/madebydevx-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/madebydevx-com/mcp/madebydevx-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/madebydevx-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/madebydevx-com/hosts/madebydevx-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/madebydevx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/madebydevx-com/vendors/madebydevx-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/madebydevx-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://madebydevx.com/
- group: auth
  href: https://artifacts.apis.io/madebydevx-com/security/madebydevx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/madebydevx-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://agentgas.madebydevx.com/llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://madebydevx.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://madebydevx.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://madebydevx.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://agentgas.madebydevx.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MadebyDevX
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://madebydevx.com/legal/data-requests
created: '2026-12-23'
description: 'DevX (Made by DevX, madebydevx.com) is an independent digital product studio that builds browser extensions, business software and agent services, including AI Chat Folders, Kaprivo and NexTill POS. Its developer-facing product is AgentGas, a gas top-up service for AI agent wallets: an agent pays USDC with a gasless x402 payment on Base and receives native gas (ETH or POL) on Base, Arbitrum, Optimism or Polygon. AgentGas publishes an OpenAPI 3.1 contract, an llms.txt, an A2A agent card, an x402 discovery document and a read-only remote MCP server. The record was originally harvested under the AgentGas name from the A2A registry.'
image: https://madebydevx.com/og-v2.png
json_schemas:
- name: Order
  property_count: 11
  slug: madebydevx-com-order
jsonld:
- class_count: 1
  name: Madebydevx Com Context
  property_count: 11
  slug: madebydevx-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at agentgas.madebydevx.com; 7 tools listed.
  name: AgentGas MCP server
  slug: agentgas-mcp-server
modified: '2026-12-23'
name: DevX
nav: Providers
network: true
overview: 'DevX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Credit API, Ensure API, Gas API, and 6 more. Tagged areas include Company, AI Agents, Payments, x402, and Cryptocurrency.


  The DevX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DevX''s developer surface includes authentication, documentation, support, pricing, and 25 more developer resources.'
plans:
- name: DevX Plans Pricing
  plan_count: 4
  slug: madebydevx-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: DevX Rate Limits
  slug: madebydevx-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: DevX API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: madebydevx-com-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 13.2
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.97
  coverage:
    artifact_dirs: 25
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 59.1
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DevX Authentication
  slug: madebydevx-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: DevX Domain Security
  slug: madebydevx-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: madebydevx-com-ensure-and-buy-gas
  slug: madebydevx-com-ensure-and-buy-gas
  url: https://artifacts.apis.io/madebydevx-com/skills/madebydevx-com-ensure-and-buy-gas.md
- name: madebydevx-com-prepaid-credit
  slug: madebydevx-com-prepaid-credit
  url: https://artifacts.apis.io/madebydevx-com/skills/madebydevx-com-prepaid-credit.md
slug: madebydevx-com
tags:
- Company
- AI Agents
- Payments
- x402
- Cryptocurrency
- Blockchain
- Gas
- MCP
- A2A
website: https://madebydevx.com/
---
