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
    per_operation_cost_declared: full
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: loopholetape-com Agentic Access
  operation_count: 40
  slug: loopholetape-com-agentic-access
  summary_line: 40 operations
api_count: 1
apis:
- baseURL: https://api.loopholetape.com
  baseurl_source: declared
  conformant_ops: 0
  description: machine-readable descriptions of this service
  name: loopholetape-com Discovery API
  phrasing_intents:
  - id: index__get
    intent: List the API's routes and pricing
    question: Which endpoints does the loophole tape API offer, and how much do they cost?
  - id: well_known_x402__well_known_x402_get
    intent: Get the x402 payment manifest
    question: Where can I read the x402 manifest that lists paid resources and their payment terms?
  - id: labels_v1_labels_get
    intent: Explain the labels in the answers
    question: What do the rug flags, risk labels and confidence scores in the answers mean?
  phrasing_ops: 3
  slug: loopholetape-com-discovery-api
- baseURL: https://api.loopholetape.com
  baseurl_source: declared
  conformant_ops: 0
  description: no payment
  name: loopholetape-com Free API
  phrasing_intents:
  - id: calibration_v1_calibration_get
    intent: Get the validation tables behind calibrated probabilities
    question: What do the calibrated probabilities in compact checks rely on?
  - id: health_health_get
    intent: Check feed health and lag behind the chain
    question: How far behind the chain is the feed right now?
  - id: market_regime_v1_market_regime_get
    intent: Get the pump.fun market regime meter
    question: What is the launch rate and rug share on pump.fun?
  - id: sample_launches_v1_sample_launches_get
    intent: Get a sample of recent pump.fun launches
    question: What are some of the newest pump.fun memecoins?
  - id: sample_rugs_v1_sample_rugs_get
    intent: Get a sample of recent rug flags
    question: Which coins have been flagged for rug risk recently?
  - id: sample_mint_v1_sample_mint_get
    intent: Get a full risk card for an older mint
    question: What does a full risk card look like for a mint over 300 seconds old?
  - id: datasets_index_v1_datasets_get
    intent: List bulk dataset days
    question: Which days have bulk dataset files available?
  - id: track_record_view_v1_track_record_get
    intent: Get the radar's daily scorecard
    question: How did the radar's calls score against outcomes each day?
  phrasing_ops: 14
  slug: loopholetape-com-free-api
- baseURL: https://api.loopholetape.com
  baseurl_source: declared
  description: x402-paid resources (USDC on Solana mainnet or Base)
  name: loopholetape-com Paid API
  phrasing_intents:
  - id: dataset
    intent: Download a day's pump.fun launches as a file
    question: Can I backtest rug or graduation models on pump.fun memecoins with a full day's launches?
  - id: keys
    intent: Buy a prepaid API key with $2.00 credit
    question: How do I pay for many rug checks without signing an x402 payment on every call?
  - id: keys_trial
    intent: Buy a $0.10 trial key
    question: Can I try the prepaid-key path with a small budget before buying the $2.00 key?
  - id: mint
    intent: Get a full safety card for one Solana token
    question: What are the calibrated rug odds and graduation odds for a pump.fun memecoin?
  - id: mint_holders
    intent: Get holder concentration for a pump.fun mint
    question: Who holds a pump.fun memecoin and how concentrated is ownership?
  - id: mint_flow
    intent: List every buy and sell of a pump.fun mint
    question: Who bought and sold a pump.fun memecoin, trade by trade?
  - id: outcome_batch
    intent: Get outcome labels for many pump.fun mints
    question: Can I grade a list of my own rug or graduation calls in one payment?
  - id: outcome
    intent: Get rug and graduation outcome labels for one mint
    question: Did a pump.fun mint rugged or truly graduate by the public rule?
  phrasing_ops: 23
  slug: loopholetape-com-paid-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/loopholetape-com/capabilities/loopholetape-com-capability-edges.yml
  title: loopholetape-com Business Capability Map
  type: CapabilityMap
  url: capabilities/loopholetape-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/loopholetape-com/overlays/loopholetape-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/loopholetape-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/loopholetape-com/agentic-access/loopholetape-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loopholetape-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/loopholetape-com/rate-limits/loopholetape-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loopholetape-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/loopholetape-com/rules/loopholetape-com-rules.yml
  title: ''
  type: Spectral
  url: rules/loopholetape-com-rules.yml
- group: design
  href: https://artifacts.apis.io/loopholetape-com/json-ld/loopholetape-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loopholetape-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/loopholetape-com/vocabulary/loopholetape-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loopholetape-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/loopholetape-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loopholetape-com/data-model/loopholetape-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loopholetape-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://api.loopholetape.com/terms
- group: auth
  href: https://artifacts.apis.io/loopholetape-com/authentication/loopholetape-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loopholetape-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/loopholetape-com/errors/loopholetape-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loopholetape-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loopholetape-com/conformance/loopholetape-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loopholetape-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loopholetape-com/llms/loopholetape-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loopholetape-com-llms.txt
- group: other
  href: https://artifacts.apis.io/loopholetape-com/a2a/loopholetape-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/loopholetape-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/loopholetape-com/mcp/loopholetape-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/loopholetape-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/loopholetape-com/mcp/loopholetape-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/loopholetape-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/loopholetape-com/well-known/loopholetape-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/loopholetape-com-security.txt
- group: auth
  href: https://artifacts.apis.io/loopholetape-com/well-known/loopholetape-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/loopholetape-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/loopholetape-com/well-known/loopholetape-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loopholetape-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/loopholetape-com/hosts/loopholetape-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loopholetape-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/loopholetape-com/vendors/loopholetape-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loopholetape-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://api.loopholetape.com/pricing
- group: auth
  href: https://artifacts.apis.io/loopholetape-com/security/loopholetape-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loopholetape-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loopholetape-com/security/loopholetape-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loopholetape-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loopholetape.com/
- group: docs
  title: ''
  type: Documentation
  url: https://loopholetape.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://loopholetape.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.loopholetape.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://loopholetape.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loopholetape.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loopholetape.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/loopholetape
- group: commercial
  href: https://artifacts.apis.io/loopholetape-com/terms/loopholetape-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/loopholetape-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/loopholetape-com/privacy/loopholetape-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loopholetape-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/loopholetape-com/eligibility/loopholetape-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/loopholetape-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/loopholetape-com/data-license/loopholetape-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/loopholetape-com-data-license.yml
created: '2026-10-30'
description: Loopholetape provides live rug checks for new pump.fun memecoins on the Solana blockchain. It delivers calibrated rug probability, graduation odds, holder information, creator records, and token risk cards, computed in real time from independent capture of every on‑chain event. The service requires no account; payments are per request in USDC on Solana or Base via x402, with pricing from $0.001 per request. Operated by the loopholetape project, it offers transparent risk assessment for crypto traders.
image: https://loopholetape.com/favicon.ico
json_schemas:
- name: Envelope
  property_count: 7
  slug: loopholetape-com-envelope
- name: RiskEnvelope
  property_count: 7
  slug: loopholetape-com-risk-check
- name: VerdictEnvelope
  property_count: 7
  slug: loopholetape-com-verdict
jsonld:
- class_count: 6
  name: Loopholetape Com Context
  property_count: 18
  slug: loopholetape-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.loopholetape.com requiring an API key.
  name: loopholetape-com MCP Server
  slug: loopholetape-com-mcp-yml
modified: '2026-10-30'
name: loopholetape-com
nav: Providers
network: true
overview: 'loopholetape-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Discovery API, Free API, and Paid API. Tagged areas include Company, Cryptocurrency, Solana, and Risk Management.


  The loopholetape-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  loopholetape-com''s developer surface includes authentication, pricing, documentation, API reference, getting-started guide, and 32 more developer resources.'
plans:
- name: loopholetape-com Plans Pricing
  plan_count: 0
  slug: loopholetape-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: loopholetape-com Rate Limits
  slug: loopholetape-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: loopholetape-com API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 1
  slug: loopholetape-com-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 40.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.12
  coverage:
    artifact_dirs: 34
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 17.9
    discoverability: 83.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/loopholetape-com/loopholetape-com-2026-11-03T135044.png
security:
- kind: authentication
  name: loopholetape-com Authentication
  slug: loopholetape-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: loopholetape-com Domain Security
  slug: loopholetape-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: loopholetape-com Vulnerability Disclosure
  slug: loopholetape-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: token-check
  slug: loopholetape-com-token_check
  url: https://artifacts.apis.io/loopholetape-com/skills/loopholetape-com-token_check.md
slug: loopholetape-com
tags:
- Company
- Cryptocurrency
- Solana
- Risk Management
website: https://loopholetape.com/
---
