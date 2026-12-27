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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Zornado Agentic Access
  operation_count: 24
  slug: zornado-cash-agentic-access
  summary_line: 24 operations · 8 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server (cash.zornado/swap) for checking routes, quoting, creating and tracking swap orders, verifying quotes and validating addresses, with no API key or account.
  name: Zornado Swap MCP Server
  slug: zornado-mcp
- baseURL: https://zornado.cash
  baseurl_source: declared
  description: The Direct API from Zornado, for direct.
  name: Zornado Direct API
  slug: zornado-cash-direct-api
- baseURL: https://zornado.cash
  baseurl_source: declared
  description: The Policy API from Zornado, for policy.
  name: Zornado Policy API
  slug: zornado-cash-policy-api
- baseURL: https://zornado.cash
  baseurl_source: declared
  description: The Quotes API from Zornado, for quotes.
  name: Zornado Quotes API
  slug: zornado-cash-quotes-api
- baseURL: https://zornado.cash
  baseurl_source: declared
  description: The Rates.xml API from Zornado, for rates.xml.
  name: Zornado Rates.xml API
  slug: zornado-cash-rates-xml-api
- baseURL: https://zornado.cash
  baseurl_source: declared
  description: The Route API from Zornado, for route.
  name: Zornado Route API
  slug: zornado-cash-route-api
- baseURL: https://zornado.cash
  baseurl_source: declared
  description: The .well Known API from Zornado, for .well known.
  name: Zornado .well Known API
  slug: zornado-cash-well-known-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/zornado-cash/agentic-access/zornado-cash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zornado-cash-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/zornado-cash/rate-limits/zornado-cash-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zornado-cash-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zornado-cash/plans/zornado-cash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zornado-cash-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zornado-cash/rules/zornado-cash-rules.yml
  title: ''
  type: Spectral
  url: rules/zornado-cash-rules.yml
- group: design
  href: https://artifacts.apis.io/zornado-cash/json-ld/zornado-cash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zornado-cash-context.jsonld
- group: design
  href: https://artifacts.apis.io/zornado-cash/vocabulary/zornado-cash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zornado-cash-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zornado-cash/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zornado-cash/data-model/zornado-cash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zornado-cash-data-model.yml
- group: build
  href: https://artifacts.apis.io/zornado-cash/cli/zornado-cash-cli.yml
  title: ''
  type: CLI
  url: cli/zornado-cash-cli.yml
- group: design
  href: https://artifacts.apis.io/zornado-cash/conventions/zornado-cash-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zornado-cash-conventions.yml
- group: design
  href: https://artifacts.apis.io/zornado-cash/conventions/zornado-cash-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zornado-cash-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://zornado.cash/privacy
- group: design
  href: https://artifacts.apis.io/zornado-cash/lifecycle/zornado-cash-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zornado-cash-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zornado-cash/errors/zornado-cash-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zornado-cash-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zornado-cash/errors/zornado-cash-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zornado-cash-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zornado-cash/conformance/zornado-cash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zornado-cash-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zornado-cash/llms/zornado-cash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zornado-cash-llms.txt
- group: other
  href: https://artifacts.apis.io/zornado-cash/a2a/zornado-cash-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zornado-cash-a2a.yml
- group: build
  href: https://artifacts.apis.io/zornado-cash/mcp/zornado-cash-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/zornado-cash-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zornado-cash/mcp/zornado-cash-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zornado-cash-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zornado-cash/well-known/zornado-cash-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zornado-cash-security.txt
- group: agent
  href: https://artifacts.apis.io/zornado-cash/well-known/zornado-cash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zornado-cash-well-known.yml
- group: other
  href: https://artifacts.apis.io/zornado-cash/hosts/zornado-cash-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zornado-cash-hosts.yml
- group: build
  href: https://artifacts.apis.io/zornado-cash/integrations/zornado-cash-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zornado-cash-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/zornado-cash/packages/zornado-cash-packages.yml
  title: ''
  type: SDKs
  url: packages/zornado-cash-packages.yml
- group: build
  href: https://artifacts.apis.io/zornado-cash/packages/zornado-cash-packages.yml
  title: ''
  type: Packages
  url: packages/zornado-cash-packages.yml
- group: company
  title: ''
  type: Website
  url: https://zornado.cash/
- group: auth
  href: https://artifacts.apis.io/zornado-cash/authentication/zornado-cash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zornado-cash-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zornado-cash/security/zornado-cash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zornado-cash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zornado-cash/security/zornado-cash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zornado-cash-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://zornado.cash/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zornado.cash/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zornado.cash/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://zornado.cash/llms.txt
- group: other
  title: ''
  type: X
  url: https://x.com/ZornadoCash
- group: other
  title: ''
  type: APICatalog
  url: https://zornado.cash/.well-known/api-catalog
created: '2026-12-24'
description: Zornado (Zornado Swap) is an accountless crypto-to-crypto swap service at zornado.cash that routes cross-chain swaps across BTC, ETH, SOL, TRX, XMR, USDC, USDT, shielded Zcash (Orchard) and Hyperliquid UZEC, holding deposits only until payout or refund. It publishes an OpenAPI 3.1 REST API for route status, estimates, Ed25519-signed quotes, idempotent order acceptance, order tracking, signed receipts and a referral program, plus a remote MCP server, an A2A agent card, an agent skill, llms.txt and a Tor CLI. Not available in the United States, the EEA or the UK.
image: https://zornado.cash/assets/zornado-og-split-v2.png
json_schemas:
- name: CompensationQuote
  property_count: 14
  slug: zornado-cash-compensation-quote
- name: ExternalAtomicMarket
  property_count: 13
  slug: zornado-cash-external-atomic-market
- name: Nkip01Manifest
  property_count: 8
  slug: zornado-cash-nkip01-manifest
- name: Nkip01Receipt
  property_count: 17
  slug: zornado-cash-nkip01-receipt
- name: ProviderQuote
  property_count: 9
  slug: zornado-cash-provider-quote
- name: RouteQuote
  property_count: 17
  slug: zornado-cash-route-quote
jsonld:
- class_count: 25
  name: Zornado Cash Context
  property_count: 111
  slug: zornado-cash-context
layout: provider
mcp_servers:
- description: Remote MCP server at zornado.cash over streamable HTTP; 6 tools listed.
  name: Zornado Swap MCP server
  slug: cash-zornado-swap
modified: '2026-12-24'
name: Zornado
nav: Providers
network: true
overview: 'Zornado publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Direct API, Policy API, Quotes API, and 4 more. Tagged areas include Company, Cryptocurrency, Swap, Monero, and Zcash.


  The Zornado catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zornado''s developer surface includes CLI, authentication, documentation, pricing, and 32 more developer resources.'
plans:
- name: Zornado Plans Pricing
  plan_count: 2
  slug: zornado-cash-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Zornado Rate Limits
  slug: zornado-cash-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Zornado API Rules
  rule_count: 45
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 6
  slug: zornado-cash-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.31
  coverage:
    artifact_dirs: 27
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Zornado Authentication
  slug: zornado-cash-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Zornado Domain Security
  slug: zornado-cash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zornado Vulnerability Disclosure
  slug: zornado-cash-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: zornado-swap
  slug: zornado-cash-zornado-swap
  url: https://artifacts.apis.io/zornado-cash/skills/zornado-cash-zornado-swap.md
slug: zornado-cash
tags:
- Company
- Cryptocurrency
- Swap
- Monero
- Zcash
- Privacy
- MCP
- Agents
website: https://zornado.cash/
---
