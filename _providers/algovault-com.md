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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: AlgoVault Docs — API Reference, Knowledge Tools, Integrations & FAQ
  name: AlgoVault MCP API
  slug: algovault-mcp-api
- baseURL: https://api.algovault.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'AlgoVault API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: AlgoVault API
  slug: algovault-com-api
artifact_total: 16
common:
- group: commercial
  href: https://artifacts.apis.io/algovault-com/plans/algovault-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/algovault-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/algovault-com/rules/algovault-com-rules.yml
  title: ''
  type: Spectral
  url: rules/algovault-com-rules.yml
- group: design
  href: https://artifacts.apis.io/algovault-com/json-ld/algovault-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/algovault-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/algovault-com/vocabulary/algovault-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/algovault-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/algovault-com/data-model/algovault-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/algovault-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/algovault-com/security/algovault-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/algovault-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/algovault-com/authentication/algovault-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/algovault-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/algovault-com/errors/algovault-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/algovault-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/algovault-com/conformance/algovault-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/algovault-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/algovault-com/llms/algovault-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algovault-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/algovault-com/mcp/algovault-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/algovault-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/algovault-com/well-known/algovault-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/algovault-com-security.txt
- group: agent
  href: https://artifacts.apis.io/algovault-com/well-known/algovault-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/algovault-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/algovault-com/hosts/algovault-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algovault-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/algovault-com/vendors/algovault-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/algovault-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://algovault.com/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://algovault.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://api.algovault.com/signup?plan=starter
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://algovault.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.algovault.com/
- group: auth
  href: https://artifacts.apis.io/algovault-com/security/algovault-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/algovault-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/algovault-com/security/algovault-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algovault-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://algovault.com/
- group: docs
  title: ''
  type: Documentation
  url: https://algovault.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://algovault.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://algovault.com/#quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://algovault.com/#pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AlgoVaultLabs
- group: commercial
  href: https://artifacts.apis.io/algovault-com/terms/algovault-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/algovault-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/algovault-com/privacy/algovault-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/algovault-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/algovault-com/eligibility/algovault-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/algovault-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/algovault-com/ai-preferences/algovault-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/algovault-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/algovault-com/data-license/algovault-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/algovault-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/algovaultlabs/algovault-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/algovaultlabs/dsh-algovault
coverage:
  checked: '2026-11-01'
  detail: Documentation is publicly readable but provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://algovault.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AlgoVault provides a brain‑layer for AI trading agents, delivering composite trade verdicts across 15 leading crypto and traditional exchanges. Its Model Context Protocol server returns direction, confidence and market regime in a single MCP call, with a free tier offering 200 calls per month.
image: https://algovault.com/logo.png
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: algovault-com-post-mcp-request
- name: PostX402GetMarketRegimeRequest
  property_count: 3
  slug: algovault-com-post-x402-get-market-regime-request
- name: PostX402GetMarketRegimeResponse
  property_count: 8
  slug: algovault-com-post-x402-get-market-regime-response
- name: PostX402GetTradeCallRequest
  property_count: 5
  slug: algovault-com-post-x402-get-trade-call-request
- name: PostX402GetTradeCallResponse
  property_count: 13
  slug: algovault-com-post-x402-get-trade-call-response
- name: PostX402ScanFundingArbResponse
  property_count: 4
  slug: algovault-com-post-x402-scan-funding-arb-response
jsonld:
- class_count: 13
  name: Algovault Com Context
  property_count: 39
  slug: algovault-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.algovault.com.
  name: AlgoVault MCP Server
  slug: algovault-com-mcp-yml
modified: '2026-11-01'
name: AlgoVault
nav: Providers
network: true
overview: 'AlgoVault is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trading, Finance, MCP, and Cryptocurrency.


  The AlgoVault catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AlgoVault''s developer surface includes authentication, signup flow, engineering blog, documentation, API reference, getting-started guide, pricing, and 28 more developer resources.'
plans:
- name: AlgoVault Plans Pricing
  plan_count: 4
  slug: algovault-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: AlgoVault Rate Limits
  slug: algovault-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: AlgoVault API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 1
  slug: algovault-com-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.6
      facet: regulatory
      mean: 20.6
      score: 31.3
      weight: 0.15
    base: 43.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.0
  coverage:
    artifact_dirs: 36
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 26.2
    developer_ergonomics: 42.3
    discoverability: 85.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/algovault-com/algovault-com-2026-12-08T191935.png
security:
- kind: authentication
  name: AlgoVault Authentication
  slug: algovault-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AlgoVault Domain Security
  slug: algovault-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: AlgoVault Vulnerability Disclosure
  slug: algovault-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: algovault-com
tags:
- Artificial Intelligence
- Trading
- Finance
- MCP
- Cryptocurrency
website: https://algovault.com/
---
