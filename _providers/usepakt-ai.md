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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Pakt Agentic Access
  operation_count: 22
  slug: usepakt-ai-agentic-access
  summary_line: 22 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server exposing Pakt's operation catalogue to agents; the endpoint requires OAuth and answered an anonymous request with 401.
  name: Pakt MCP Server
  slug: pakt-mcp-server
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Api Keys API from Pakt, for api keys.
  name: Pakt Api Keys API
  slug: usepakt-ai-api-keys-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Execution Completions API from Pakt, for execution completions.
  name: Pakt Execution Completions API
  slug: usepakt-ai-execution-completions-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Execution Context API from Pakt, for execution context.
  name: Pakt Execution Context API
  slug: usepakt-ai-execution-context-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Execution Proposals API from Pakt, for execution proposals.
  name: Pakt Execution Proposals API
  slug: usepakt-ai-execution-proposals-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Gateway API from Pakt, for gateway.
  name: Pakt Gateway API
  slug: usepakt-ai-gateway-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Hyperliquid API from Pakt, for hyperliquid.
  name: Pakt Hyperliquid API
  slug: usepakt-ai-hyperliquid-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Pakt Drafts API from Pakt, for pakt drafts.
  name: Pakt Pakt Drafts API
  slug: usepakt-ai-pakt-drafts-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Pakt Templates API from Pakt, for pakt templates.
  name: Pakt Pakt Templates API
  slug: usepakt-ai-pakt-templates-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Pakts API from Pakt, for pakts.
  name: Pakt Pakts API
  slug: usepakt-ai-pakts-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Polymarket API from Pakt, for polymarket.
  name: Pakt Polymarket API
  slug: usepakt-ai-polymarket-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Portfolio API from Pakt, for portfolio.
  name: Pakt Portfolio API
  slug: usepakt-ai-portfolio-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Service Budget Allowance API from Pakt, for service budget allowance.
  name: Pakt Service Budget Allowance API
  slug: usepakt-ai-service-budget-allowance-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Service Budget Claims API from Pakt, for service budget claims.
  name: Pakt Service Budget Claims API
  slug: usepakt-ai-service-budget-claims-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Service Budget Settlements API from Pakt, for service budget settlements.
  name: Pakt Service Budget Settlements API
  slug: usepakt-ai-service-budget-settlements-api
- baseURL: https://api.usepakt.ai
  baseurl_source: declared
  description: The Yield API from Pakt, for yield.
  name: Pakt Yield API
  slug: usepakt-ai-yield-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/usepakt-ai/agentic-access/usepakt-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usepakt-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/usepakt-ai/rules/usepakt-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/usepakt-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/usepakt-ai/json-ld/usepakt-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usepakt-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/usepakt-ai/vocabulary/usepakt-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usepakt-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usepakt-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usepakt-ai/data-model/usepakt-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usepakt-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/usepakt-ai/conventions/usepakt-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/usepakt-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/usepakt-ai/conventions/usepakt-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usepakt-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/usepakt-ai/lifecycle/usepakt-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/usepakt-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/usepakt-ai/errors/usepakt-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/usepakt-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/usepakt-ai/errors/usepakt-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usepakt-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usepakt-ai/conformance/usepakt-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usepakt-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/usepakt-ai/overlays/usepakt-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/usepakt-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/usepakt-ai/llms/usepakt-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usepakt-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/usepakt-ai/mcp/usepakt-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/usepakt-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/usepakt-ai/mcp/usepakt-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usepakt-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/usepakt-ai/well-known/usepakt-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usepakt-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/usepakt-ai/hosts/usepakt-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/usepakt-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/usepakt-ai/integrations/usepakt-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/usepakt-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/usepakt-ai/vendors/usepakt-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/usepakt-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/usepakt-ai/packages/usepakt-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/usepakt-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/usepakt-ai/packages/usepakt-ai-packages.yml
  title: ''
  type: Packages
  url: packages/usepakt-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/usepakt-ai/authentication/usepakt-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usepakt-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usepakt-ai/security/usepakt-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usepakt-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usepakt.ai
- group: docs
  title: ''
  type: Documentation
  url: https://usepakt.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://usepakt.ai/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://usepakt.ai/docs/guides/quickstart
- group: company
  title: ''
  type: Blog
  url: https://usepakt.ai/learn
- group: agent
  title: ''
  type: LLMSTxt
  url: https://usepakt.ai/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/gobob
- group: other
  title: ''
  type: X
  url: https://x.com/pakt_ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usepakt.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usepakt.ai/privacy-policy
created: '2026-12-24'
description: Pakt is a non-custodial signing and verification service for AI agents that move money. Agents submit trades, payments and deposits through Pakt, which checks each transaction against limits the owner has approved before signing it; credentials are held in hardware enclaves and zero-knowledge proofs attest that a transaction is within those limits. Supported venues include Hyperliquid trading, Polymarket, USDC yield vaults via yield.xyz and x402 agent payments, with an Anchorage Digital institutional wallet pilot. Pakt exposes an HTTP API and a remote MCP server. It is built by BOB (gobob.xyz) and provided by Distributed Crafts Ltd, a company registered in England and Wales.
image: https://usepakt.ai/assets/pakt/pakt-og-v2.png
jsonld:
- class_count: 1
  name: Usepakt Ai Context
  property_count: 9
  slug: usepakt-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server operated by Pakt at https://api.usepakt.ai/mcp. It exposes the same account-scoped Pakt operations as the HTTP API (templates, drafting, market discovery, activation/disable preparat
  name: Pakt MCP Server
  slug: pakt-mcp-server
modified: '2026-12-24'
name: Pakt
nav: Providers
network: true
overview: 'Pakt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Api Keys API, Execution Completions API, Execution Context API, and 13 more. Tagged areas include Company, AI Agents, Agentic Finance, Transaction Signing, and Spending Limits.


  The Pakt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pakt''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, and 28 more developer resources.'
plans:
- name: Pakt Plans Pricing
  plan_count: 0
  slug: usepakt-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Pakt Rate Limits
  slug: usepakt-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Pakt API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 1
  slug: usepakt-ai-rules
score:
  band: developing
  composite: 42.6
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
    base: 43.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.58
  coverage:
    artifact_dirs: 26
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 64.9
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 0.0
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
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: first-party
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
  name: Pakt Authentication
  slug: usepakt-ai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Pakt Domain Security
  slug: usepakt-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: authorize-an-execution
  slug: usepakt-ai-authorize-an-execution
  url: https://artifacts.apis.io/usepakt-ai/skills/usepakt-ai-authorize-an-execution.md
- name: draft-and-activate-a-pakt
  slug: usepakt-ai-draft-and-activate-a-pakt
  url: https://artifacts.apis.io/usepakt-ai/skills/usepakt-ai-draft-and-activate-a-pakt.md
- name: pakt-agent
  slug: usepakt-ai-pakt-agent
  url: https://artifacts.apis.io/usepakt-ai/skills/usepakt-ai-pakt-agent.md
- name: verify-a-receipt
  slug: usepakt-ai-verify-a-receipt
  url: https://artifacts.apis.io/usepakt-ai/skills/usepakt-ai-verify-a-receipt.md
slug: usepakt-ai
tags:
- Company
- AI Agents
- Agentic Finance
- Transaction Signing
- Spending Limits
- Cryptocurrency
- Trading
- Payments
- MCP
website: https://usepakt.ai
---
