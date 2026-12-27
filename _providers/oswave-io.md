---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Wave OS Agentic Access
  operation_count: 2
  slug: oswave-io-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: 'A per-user remote MCP server (streamable HTTP) for calling Wave bots: discover bots in the bots.theta store, inspect a bot''s listing, rules and price, and ask it a question with answers that cite hash'
  name: Wave Bots MCP
  slug: wave-bots-mcp
- description: 'Keyless JSON endpoints on Wave Web for reading the BrainVault index: index and vault status, a bot''s manifest by .theta name, a bot''s pack of listing plus cards, a single card with its on-chain hash c'
  name: Wave Read-only Public Endpoints
  slug: wave-public-endpoints
- baseURL: https://web.oswave.io/functions
  baseurl_source: declared
  description: The AgentApi API from Wave OS, for agentapi.
  name: Wave OS Agent API
  slug: oswave-io-agentapi-api
artifact_total: 12
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://web.oswave.io/functions/agentMcp
- group: agent
  href: https://artifacts.apis.io/oswave-io/agentic-access/oswave-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oswave-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/oswave-io/rate-limits/oswave-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oswave-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oswave-io/plans/oswave-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oswave-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oswave-io/rules/oswave-io-rules.yml
  title: ''
  type: Spectral
  url: rules/oswave-io-rules.yml
- group: design
  href: https://artifacts.apis.io/oswave-io/json-ld/oswave-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oswave-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/oswave-io/vocabulary/oswave-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oswave-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oswave-io/data-model/oswave-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oswave-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/oswave-io/conventions/oswave-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/oswave-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/oswave-io/conventions/oswave-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oswave-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/oswave-io/lifecycle/oswave-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oswave-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oswave-io/errors/oswave-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oswave-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oswave-io/conformance/oswave-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oswave-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/oswave-io/overlays/oswave-io-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/oswave-io-agent-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/oswave-io/llms/oswave-io-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oswave-io-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/oswave-io/llms/oswave-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oswave-io-llms.txt
- group: other
  href: https://artifacts.apis.io/oswave-io/a2a/oswave-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/oswave-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/oswave-io/mcp/oswave-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/oswave-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/oswave-io/well-known/oswave-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oswave-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/oswave-io/hosts/oswave-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oswave-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/oswave-io/integrations/oswave-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/oswave-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oswave-io/vendors/oswave-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oswave-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/oswave-io/packages/oswave-io-packages.yml
  title: ''
  type: SDKs
  url: packages/oswave-io-packages.yml
- group: build
  href: https://artifacts.apis.io/oswave-io/packages/oswave-io-packages.yml
  title: ''
  type: Packages
  url: packages/oswave-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/oswave-io/authentication/oswave-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oswave-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oswave-io/security/oswave-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oswave-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oswave.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://web.oswave.io/agents
- group: docs
  title: ''
  type: Documentation
  url: https://oswave.io/wave-wiki
- group: company
  title: ''
  type: Blog
  url: https://oswave.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xBuildyTeam
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oswave.io/wallet/privacy
- group: start
  title: ''
  type: Login
  url: https://app.oswave.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://web.oswave.io/agents#terms
- group: commercial
  title: ''
  type: Pricing
  url: https://web.oswave.io/functions/agentApi?tool=price_list
- group: company
  title: ''
  type: About
  url: https://oswave.io/about
created: '2026-12-25'
description: Wave OS is a Theta-blockchain platform, built by the xBuildy team, for AI bots and memory cards that people own. Cards holding a bot's knowledge, rules, design and store listing are minted to BrainVault v3 on Theta and hash-checked before use, bots and people get .theta names, and the bots.theta store lists bots anyone can verify on chain. Wave runs as Wave Web (web.oswave.io, a read-only search engine for BrainVault, listed in the MCP Registry as io.oswave.web/wave), the full Wave OS app (app.oswave.io), the Wave Wallet Mint browser extension and Hermes Agent plugins. For agents it publishes a free, keyless read-only Agent API as both an MCP server and a REST endpoint with an OpenAPI 3.1 contract, paid AI compute on Theta EdgeCloud bought with prepaid Wave credits, and a per-user Wave Bots MCP server.
image: https://media.base44.com/images/public/6a614e319c8dc25599d866a5/3da3da1ed_logo.png/v1/fill/w_1200,h_630/3da3da1ed_logo.png
jsonld:
- class_count: 1
  name: Oswave Io Context
  property_count: 3
  slug: oswave-io-context
layout: provider
mcp_servers:
- description: ''
  name: Wave OS MCP Server
  slug: agentmcp
- description: ''
  name: Wave Bots MCP (per-user bearer)
  slug: wave-bots-mcp-per-user-bearer
modified: '2026-12-25'
name: Wave OS
nav: Providers
network: true
overview: 'Wave OS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Agent API, and 2 more. Tagged areas include Company, AI Agents, Blockchain, MCP, and Theta.


  The Wave OS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wave OS''s developer surface includes authentication, documentation, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Wave OS Plans Pricing
  plan_count: 4
  slug: oswave-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 15
  name: Wave OS Rate Limits
  slug: oswave-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Wave OS API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: oswave-io-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.46
  coverage:
    artifact_dirs: 25
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 55.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wave OS Authentication
  slug: oswave-io-authentication
  summary_line: none/http · 3 schemes
- kind: domain-security
  name: Wave OS Domain Security
  slug: oswave-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oswave-io
tags:
- Company
- AI Agents
- Blockchain
- MCP
- Theta
- AI Memory
- Bots
- Web3
website: https://oswave.io/
---
