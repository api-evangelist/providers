---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bridge Crypto Agentic Access
  operation_count: 3
  slug: bridgecrypto-io-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: 'Remote Model Context Protocol server over Streamable HTTP for AI agents that control their own wallet: wallet-signature sign-in, quotes, address validation, deposit preparation, transaction-hash submi'
  name: Bridge Crypto MCP Server
  slug: bridge-crypto-mcp-server
- baseURL: https://bridgecrypto.io
  baseurl_source: declared
  description: No authentication required. Read-only.
  name: Bridge Crypto Public API
  slug: bridgecrypto-io-public-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/bridgecrypto-io/agentic-access/bridgecrypto-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bridgecrypto-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/bridgecrypto-io/plans/bridgecrypto-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bridgecrypto-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bridgecrypto-io/rules/bridgecrypto-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bridgecrypto-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bridgecrypto-io/json-ld/bridgecrypto-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bridgecrypto-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bridgecrypto-io/vocabulary/bridgecrypto-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bridgecrypto-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bridgecrypto-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bridgecrypto-io/data-model/bridgecrypto-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bridgecrypto-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/bridgecrypto-io/conventions/bridgecrypto-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bridgecrypto-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/bridgecrypto-io/conventions/bridgecrypto-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bridgecrypto-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bridgecrypto-io/security/bridgecrypto-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bridgecrypto-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bridgecrypto-io/authentication/bridgecrypto-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bridgecrypto-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/bridgecrypto-io/lifecycle/bridgecrypto-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bridgecrypto-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bridgecrypto-io/errors/bridgecrypto-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bridgecrypto-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bridgecrypto-io/conformance/bridgecrypto-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bridgecrypto-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bridgecrypto-io/llms/bridgecrypto-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bridgecrypto-io-llms.txt
- group: build
  href: https://artifacts.apis.io/bridgecrypto-io/mcp/bridgecrypto-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bridgecrypto-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bridgecrypto-io/mcp/bridgecrypto-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bridgecrypto-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bridgecrypto-io/well-known/bridgecrypto-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bridgecrypto-io-security.txt
- group: agent
  href: https://artifacts.apis.io/bridgecrypto-io/well-known/bridgecrypto-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bridgecrypto-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bridgecrypto-io/hosts/bridgecrypto-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bridgecrypto-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bridgecrypto-io/security/bridgecrypto-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bridgecrypto-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bridgecrypto-io/security/bridgecrypto-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bridgecrypto-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bridgecrypto.io/
- group: docs
  title: ''
  type: Documentation
  url: https://bridgecrypto.io/ai-agents/
- group: start
  title: ''
  type: GettingStarted
  url: https://bridgecrypto.io/how-it-works/
- group: operate
  title: ''
  type: FAQ
  url: https://bridgecrypto.io/faq/
- group: operate
  title: ''
  type: Support
  url: https://bridgecrypto.io/contact/
- group: company
  title: ''
  type: Blog
  url: https://bridgecrypto.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://bridgecrypto.io/blog/feed.xml
- group: company
  title: ''
  type: Newsroom
  url: https://bridgecrypto.io/press/
- group: commercial
  title: ''
  type: Pricing
  url: https://bridgecrypto.io/tools/fee-calculator/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bridgecrypto.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bridgecrypto.io/terms/
- group: company
  title: ''
  type: About
  url: https://bridgecrypto.io/about/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bridgecrypto.io/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://bridgecrypto.io/privacy/
created: '2026-12-24'
description: Bridge Crypto is a custodial stablecoin conversion service that converts between USDC and USDT at a 1:1 rate across Ethereum, Base, Arbitrum, Polygon, Plasma, Arc, Solana and Tron, charging a fixed fee in the destination token. Users sign a source transfer from their own wallet; the platform verifies it on-chain and pays out from its payout wallet. It publishes a read-only public quote API with an OpenAPI description, an llms.txt, and a remote MCP server that lets AI agents holding their own wallet sign in, prepare deposits, submit transaction hashes and track orders.
image: https://bridgecrypto.io/icon-512.png
json_schemas:
- name: Config
  property_count: 5
  slug: bridgecrypto-io-config
- name: QuoteResponse
  property_count: 2
  slug: bridgecrypto-io-quote-response
jsonld:
- class_count: 6
  name: Bridgecrypto Io Context
  property_count: 49
  slug: bridgecrypto-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at bridgecrypto.io over streamable HTTP; 11 tools listed.
  name: Bridge Crypto MCP server
  slug: bridge-crypto
modified: '2026-12-24'
name: Bridge Crypto
nav: Providers
network: true
overview: 'Bridge Crypto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API, and 1 more. Tagged areas include Company, Cryptocurrency, Stablecoins, Bridge, and USDC.


  The Bridge Crypto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bridge Crypto''s developer surface includes authentication, documentation, getting-started guide, FAQ, support, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Bridge Crypto Plans Pricing
  plan_count: 2
  slug: bridgecrypto-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Bridge Crypto Rate Limits
  slug: bridgecrypto-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Bridge Crypto API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: bridgecrypto-io-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 19.5
      score: 35.1
      weight: 0.15
    base: 47.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.64
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 41.3
    discoverability: 86.7
    operational_transparency: 9.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Bridge Crypto Authentication
  slug: bridgecrypto-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Bridge Crypto Domain Security
  slug: bridgecrypto-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bridge Crypto Vulnerability Disclosure
  slug: bridgecrypto-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: quote-stablecoin-route
  slug: bridgecrypto-io-quote-stablecoin-route
  url: https://artifacts.apis.io/bridgecrypto-io/skills/bridgecrypto-io-quote-stablecoin-route.md
slug: bridgecrypto-io
tags:
- Company
- Cryptocurrency
- Stablecoins
- Bridge
- USDC
- USDT
- Blockchain
- MCP
- Payments
website: https://bridgecrypto.io/
---
