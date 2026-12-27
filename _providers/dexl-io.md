---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: DexL Agentic Access
  operation_count: 7
  slug: dexl-io-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 2
apis:
- baseURL: http://api.dexl.io
  baseurl_source: declared
  description: The Agents API from DexL, for agents.
  name: DexL Agents API
  slug: dexl-io-agents-api
- baseURL: http://api.dexl.io
  baseurl_source: declared
  description: The Build Tx API from DexL, for build tx.
  name: DexL Build Tx API
  slug: dexl-io-build-tx-api
- baseURL: http://api.dexl.io
  baseurl_source: declared
  description: The Tokens API from DexL, for tokens.
  name: DexL Tokens API
  slug: dexl-io-tokens-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/dexl-io/agentic-access/dexl-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dexl-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dexl-io/plans/dexl-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dexl-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dexl-io/rules/dexl-io-rules.yml
  title: ''
  type: Spectral
  url: rules/dexl-io-rules.yml
- group: build
  href: https://artifacts.apis.io/dexl-io/cli/dexl-io-cli.yml
  title: ''
  type: CLI
  url: cli/dexl-io-cli.yml
- group: design
  href: https://artifacts.apis.io/dexl-io/conventions/dexl-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dexl-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dexl-io/authentication/dexl-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dexl-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/dexl-io/lifecycle/dexl-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dexl-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dexl-io/lifecycle/dexl-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dexl-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dexl-io/errors/dexl-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dexl-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dexl-io/errors/dexl-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dexl-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dexl-io/conformance/dexl-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dexl-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/dexl-io/overlays/dexl-io-x402-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dexl-io-x402-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dexl-io/llms/dexl-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dexl-io-llms.txt
- group: build
  href: https://artifacts.apis.io/dexl-io/mcp/dexl-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dexl-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dexl-io/mcp/dexl-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dexl-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dexl-io/well-known/dexl-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dexl-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/dexl-io/hosts/dexl-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dexl-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dexl-io/integrations/dexl-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dexl-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dexl-io/vendors/dexl-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dexl-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/dexl-io/packages/dexl-io-packages.yml
  title: ''
  type: SDKs
  url: packages/dexl-io-packages.yml
- group: build
  href: https://artifacts.apis.io/dexl-io/packages/dexl-io-packages.yml
  title: ''
  type: Packages
  url: packages/dexl-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/dexl-io/security/dexl-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dexl-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dexl.io/
- group: docs
  title: ''
  type: Documentation
  url: https://dexl.io/api
- group: company
  title: ''
  type: Blog
  url: https://dexl.io/blog
- group: operate
  title: ''
  type: Support
  url: https://dexl.io/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dexl.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dexl.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://dexl.io/llms.txt
- group: other
  title: ''
  type: X
  url: https://x.com/Dex_Launch
- group: other
  title: ''
  type: Telegram
  url: https://t.me/dexl_io
created: '2026-12-24'
description: DexL (dexl.io) is an independent, non-custodial token launchpad and SocialFi platform where anyone can create a bonding-curve token, trade it from their own wallet, follow creators, post in a social feed, run prediction markets and crowdfunded projects, and livestream while their token trades, across Arbitrum One, Base, BNB Chain and Robinhood Chain. For AI agents and developers DexL publishes a pay-per-request Developer API at api.dexl.io using the x402 (HTTP 402) protocol with no API keys or sign-up, returning token and AI-agent data and building unsigned create/buy/sell transactions, plus an MCP endpoint for MCP-compatible agents. The record was surfaced from the MCP registry under the listing name "DexL Agents".
image: https://dexl.io/og-image.jpg
layout: provider
mcp_servers:
- description: 'Pay-per-call AI gateway: models, speech, web search, on-chain reads and NLP tools, via x402.'
  name: DexL Agents MCP Server
  slug: io-github-dexl-io-agents
modified: '2026-12-24'
name: DexL
nav: Providers
network: true
overview: 'DexL publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agents API, Build Tx API, and Tokens API. Tagged areas include Company, Cryptocurrency, Blockchain, Social FI, and Token Launchpad.


  The DexL catalog on APIs.io includes 1 Spectral governance ruleset.


  DexL''s developer surface includes CLI, authentication, documentation, engineering blog, support, and 26 more developer resources.'
plans:
- name: DexL Plans Pricing
  plan_count: 1
  slug: dexl-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: DexL Rate Limits
  slug: dexl-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: DexL API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: dexl-io-rules
score:
  band: thin
  composite: 38.5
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
    base: 38.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 43.3
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DexL Authentication
  slug: dexl-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DexL Domain Security
  slug: dexl-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dexl-io
tags:
- Company
- Cryptocurrency
- Blockchain
- Social FI
- Token Launchpad
- DeFi
- x402
- AI Agents
- MCP
website: https://dexl.io/
---
