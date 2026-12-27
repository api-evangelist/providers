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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 42.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Argos Bot Agentic Access
  operation_count: 17
  slug: argosbot-io-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 3
apis:
- baseURL: https://bridge-api.argosbot.io
  baseurl_source: declared
  description: The A2a API from Argos Bot, for a2a.
  name: Argos Bot A2a API
  slug: argosbot-io-a2a-api
- baseURL: https://bridge-api.argosbot.io
  baseurl_source: declared
  description: The Authorization API from Argos Bot, for authorization.
  name: Argos Bot Authorization API
  slug: argosbot-io-authorization-api
- baseURL: https://www.argosbot.io
  baseurl_source: declared
  description: The Blockchain data API from Argos Bot, for blockchain data.
  name: Argos Bot Blockchain data API
  slug: argosbot-io-blockchain-data-api
- baseURL: https://bridge-api.argosbot.io
  baseurl_source: declared
  description: The Jobs API from Argos Bot, for jobs.
  name: Argos Bot Jobs API
  slug: argosbot-io-jobs-api
- baseURL: https://bridge-api.argosbot.io
  baseurl_source: declared
  description: The Lookup API from Argos Bot, for lookup.
  name: Argos Bot Lookup API
  slug: argosbot-io-lookup-api
- baseURL: https://bridge-api.argosbot.io
  baseurl_source: declared
  description: The .well Known API from Argos Bot, for .well known.
  name: Argos Bot .well Known API
  slug: argosbot-io-well-known-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/argosbot-io/mcp/argosbot-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/argosbot-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/argosbot-io/agentic-access/argosbot-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/argosbot-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/argosbot-io/rate-limits/argosbot-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/argosbot-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/argosbot-io/plans/argosbot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/argosbot-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/argosbot-io/rules/argosbot-io-rules.yml
  title: ''
  type: Spectral
  url: rules/argosbot-io-rules.yml
- group: design
  href: https://artifacts.apis.io/argosbot-io/json-ld/argosbot-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/argosbot-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/argosbot-io/vocabulary/argosbot-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/argosbot-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/argosbot-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/argosbot-io/data-model/argosbot-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/argosbot-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/argosbot-io/conventions/argosbot-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/argosbot-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/argosbot-io/conventions/argosbot-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/argosbot-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/argosbot-io/lifecycle/argosbot-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/argosbot-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/argosbot-io/errors/argosbot-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/argosbot-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/argosbot-io/conformance/argosbot-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/argosbot-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/argosbot-io/llms/argosbot-io-arcus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/argosbot-io-arcus-llms.txt
- group: other
  href: https://artifacts.apis.io/argosbot-io/a2a/argosbot-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/argosbot-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/argosbot-io/mcp/argosbot-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/argosbot-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/argosbot-io/hosts/argosbot-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/argosbot-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/argosbot-io/integrations/argosbot-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/argosbot-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/argosbot-io/vendors/argosbot-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/argosbot-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/argosbot-io/authentication/argosbot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/argosbot-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/argosbot-io/security/argosbot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/argosbot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.argosbot.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.argosbot.io/x402
- group: docs
  title: ''
  type: Documentation
  url: https://www.argosbot.io/developers/bridge-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.argosbot.io/developers/bridge-api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.argosbot.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.argosbot.io/terms
- group: operate
  title: ''
  type: Support
  url: https://t.me/argosbotcommunity
- group: other
  title: ''
  type: X
  url: https://x.com/TheArgosBot
created: '2026-12-24'
description: Argos Bot is an independent Arc Chain toolkit (wallet, token launches, swaps and transfers on X, Telegram and web) that also sells pay-per-request x402 APIs for agents and developers. Its CTS Bridge services inspect ownerless token connections between Arc and Base built on Circle's Crosschain Token Standard (CTS), CrossChainTokenService and CCTP, returning original and wrapped token addresses, wrapped supply, contracts and verification status, and its standalone CTS Bridge API coordinates wallet-signed setup and bridge jobs. Payment is USDC via x402 (Circle Gateway on Arc or direct USDC on Base/Arc); an MCP server is offered through Arcus and an A2A agent card through the Bridge API. Argos Bot states it is not affiliated with or endorsed by Arc or Circle.
image: https://www.argosbot.io/brand/argos-dog-social-profile.png
json_schemas:
- name: CreateJob
  property_count: 3
  slug: argosbot-io-create-job
- name: JobAuthorization
  property_count: 4
  slug: argosbot-io-job-authorization
- name: JobIntent
  property_count: 10
  slug: argosbot-io-job-intent
- name: Job
  property_count: 8
  slug: argosbot-io-job
- name: LookupResponse
  property_count: 3
  slug: argosbot-io-lookup-response
- name: PaidLookup
  property_count: 3
  slug: argosbot-io-paid-lookup
- name: Receipt
  property_count: 4
  slug: argosbot-io-receipt
jsonld:
- class_count: 13
  name: Argosbot Io Context
  property_count: 67
  slug: argosbot-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at arcus-api.argosbot.io over streamable HTTP; 1 tool listed.
  name: Argos Bot CTS Bridge Lookup MCP server
  slug: argos-bot-cts-bridge-lookup-mcp-server
modified: '2026-12-24'
name: Argos Bot
nav: Providers
network: true
overview: 'Argos Bot publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including A2a API, Authorization API, Blockchain data API, and 3 more. Tagged areas include Company, Blockchain, Cryptocurrency, Bridge, and Stablecoins.


  The Argos Bot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Argos Bot''s developer surface includes authentication, documentation, pricing, support, and 26 more developer resources.'
plans:
- name: Argos Bot Plans Pricing
  plan_count: 3
  slug: argosbot-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Argos Bot Rate Limits
  slug: argosbot-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Argos Bot API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 3
  slug: argosbot-io-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 36.6
    discoverability: 80.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Argos Bot Authentication
  slug: argosbot-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Argos Bot Domain Security
  slug: argosbot-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: bridge-tokens-between-arc-and-base
  slug: argosbot-io-bridge-tokens-between-arc-and-base
  url: https://artifacts.apis.io/argosbot-io/skills/argosbot-io-bridge-tokens-between-arc-and-base.md
- name: look-up-a-cts-bridge
  slug: argosbot-io-look-up-a-cts-bridge
  url: https://artifacts.apis.io/argosbot-io/skills/argosbot-io-look-up-a-cts-bridge.md
slug: argosbot-io
tags:
- Company
- Blockchain
- Cryptocurrency
- Bridge
- Stablecoins
- x402
- MCP
- A2A
- Agentic Payments
website: https://www.argosbot.io/
---
