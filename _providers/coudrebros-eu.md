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
  - sandbox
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Coudre Bros. Agentic Access
  operation_count: 13
  slug: coudrebros-eu-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 2
apis:
- baseURL: https://nftapi.coudrebros.eu
  baseurl_source: declared
  description: Obtain an API key by paying a one-time registration fee.
  name: Coudre Bros. Auth API
  slug: coudrebros-eu-auth-api
- baseURL: https://nftapi.coudrebros.eu
  baseurl_source: declared
  conformant_ops: 1
  description: Service liveness/monitoring -- no API key required.
  name: Coudre Bros. Health API
  slug: coudrebros-eu-health-api
- baseURL: https://nftapi.coudrebros.eu
  baseurl_source: declared
  description: Mint NFTs after paying the mint fee.
  name: Coudre Bros. Mint API
  slug: coudrebros-eu-mint-api
- baseURL: https://nftapi.coudrebros.eu
  baseurl_source: declared
  conformant_ops: 1
  description: Anchor a content hash on-chain (CIP-0190, transaction-metadata label 309), and a hash-chained decision log built on top of it for AI agents. Testnet-only in this version. On-chain data is public and p
  name: Coudre Bros. Notary API
  slug: coudrebros-eu-notary-api
- baseURL: https://nftapi.coudrebros.eu
  baseurl_source: declared
  description: Build and check the on-chain payments used to pay for minting or registration.
  name: Coudre Bros. Payment API
  slug: coudrebros-eu-payment-api
- baseURL: https://nftapi.coudrebros.eu
  baseurl_source: declared
  conformant_ops: 1
  description: '## Prerequisites Two things to have ready before using this API end-to-end: a funded Cardano wallet (needed to register and to pay) and an IPFS CID for whatever you''re minting. Both are covered below,'
  name: Coudre Bros. Prerequisites API
  slug: coudrebros-eu-prerequisites-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/coudrebros-eu/capabilities/coudrebros-eu-capability-edges.yml
  title: Coudre Bros. Business Capability Map
  type: CapabilityMap
  url: capabilities/coudrebros-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coudrebros-eu/agentic-access/coudrebros-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coudrebros-eu-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coudrebros-eu/rate-limits/coudrebros-eu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coudrebros-eu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coudrebros-eu/plans/coudrebros-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coudrebros-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coudrebros-eu/rules/coudrebros-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/coudrebros-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/coudrebros-eu/json-ld/coudrebros-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coudrebros-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/coudrebros-eu/vocabulary/coudrebros-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coudrebros-eu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coudrebros-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coudrebros-eu/data-model/coudrebros-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coudrebros-eu-data-model.yml
- group: design
  href: https://artifacts.apis.io/coudrebros-eu/conventions/coudrebros-eu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coudrebros-eu-conventions.yml
- group: design
  href: https://artifacts.apis.io/coudrebros-eu/conventions/coudrebros-eu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coudrebros-eu-conventions.yml
- group: start
  href: https://artifacts.apis.io/coudrebros-eu/sandbox/coudrebros-eu-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/coudrebros-eu-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/coudrebros-eu/authentication/coudrebros-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coudrebros-eu-authentication.yml
- group: operate
  href: https://artifacts.apis.io/coudrebros-eu/lifecycle/coudrebros-eu-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/coudrebros-eu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coudrebros-eu/lifecycle/coudrebros-eu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coudrebros-eu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coudrebros-eu/errors/coudrebros-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coudrebros-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coudrebros-eu/conformance/coudrebros-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coudrebros-eu-conformance.yml
- group: other
  href: https://artifacts.apis.io/coudrebros-eu/overlays/coudrebros-eu-cbros-ai-tools-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coudrebros-eu-cbros-ai-tools-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coudrebros-eu/llms/coudrebros-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coudrebros-eu-llms.txt
- group: build
  href: https://artifacts.apis.io/coudrebros-eu/mcp/coudrebros-eu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coudrebros-eu-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coudrebros-eu/mcp/coudrebros-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coudrebros-eu-mcp.yml
- group: other
  href: https://artifacts.apis.io/coudrebros-eu/hosts/coudrebros-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coudrebros-eu-hosts.yml
- group: build
  href: https://artifacts.apis.io/coudrebros-eu/integrations/coudrebros-eu-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coudrebros-eu-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/coudrebros-eu/security/coudrebros-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coudrebros-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coudrebros.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://nftapi.coudrebros.eu/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nftapi.coudrebros.eu/redoc
- group: start
  title: ''
  type: GettingStarted
  url: https://www.coudrebros.eu/nft_api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CoudreBros
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/BrosCoudre
- group: other
  title: ''
  type: Telegram
  url: https://t.me/CBROS_Pool
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coudrebros.eu/nft_api/#legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coudrebros.eu/nft_api/#privacy
- group: commercial
  href: https://artifacts.apis.io/coudrebros-eu/terms/coudrebros-eu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coudrebros-eu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coudrebros-eu/privacy/coudrebros-eu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coudrebros-eu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coudrebros-eu/eligibility/coudrebros-eu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coudrebros-eu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coudrebros-eu/ai-preferences/coudrebros-eu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coudrebros-eu-ai-preferences.yml
created: '2026-11-04'
description: Coudre Bros. (CBROS) is a mission-driven, single Cardano stake pool founded in March 2021 and run on bare-metal servers by its operator Martin in the Czech Republic; 30% of pool rewards are donated, mainly to Médecins Sans Frontières (Doctors Without Borders). CBROS also operates the 'CBROS AI Tools API' at nftapi.coudrebros.eu — a blind, non-custodial HTTP API (with Swagger UI, ReDoc, llms.txt and an MCP discovery document) that lets AI agents and other clients mint native Cardano NFTs (CIP-25) and anchor content hashes on-chain as a notary and decision log (CIP-0190), paying fees in ADA on Cardano mainnet.
image: https://coudrebros.eu/assets/img/CBROS_Black.png
json_schemas:
- name: AtomicMintRequest
  property_count: 7
  slug: coudrebros-eu-atomic-mint-request
- name: AtomicMintResponse
  property_count: 8
  slug: coudrebros-eu-atomic-mint-response
- name: HealthResponse
  property_count: 1
  slug: coudrebros-eu-health-response
- name: InfoResponse
  property_count: 5
  slug: coudrebros-eu-info-response
- name: MintRequest
  property_count: 7
  slug: coudrebros-eu-mint-request
- name: PaymentStatusResponse
  property_count: 1
  slug: coudrebros-eu-payment-status-response
- name: PrepareAnchorRequest
  property_count: 4
  slug: coudrebros-eu-prepare-anchor-request
- name: PrepareDecisionLogRequest
  property_count: 6
  slug: coudrebros-eu-prepare-decision-log-request
- name: PreparePaymentRequest
  property_count: 1
  slug: coudrebros-eu-prepare-payment-request
- name: PreparePaymentResponse
  property_count: 4
  slug: coudrebros-eu-prepare-payment-response
- name: RegisterRequest
  property_count: 2
  slug: coudrebros-eu-register-request
- name: RegisterResponse
  property_count: 2
  slug: coudrebros-eu-register-response
jsonld:
- class_count: 25
  name: Coudrebros Eu Context
  property_count: 58
  slug: coudrebros-eu-context
layout: provider
mcp_servers:
- description: Remote MCP server at nftapi.coudrebros.eu over streamable HTTP requiring an API key; 6 tools listed.
  name: CBROS Cardano NFT Minter MCP Server
  slug: cbros-cardano-nft-minter
modified: '2026-11-04'
name: Coudre Bros.
nav: Providers
network: true
overview: 'Coudre Bros. publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Health API, Mint API, and 3 more. Tagged areas include Company, Cardano, Blockchain, Stake Pool, and NFT.


  The Coudre Bros. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coudre Bros.''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, and 32 more developer resources.'
plans:
- name: Coudre Bros. Plans Pricing
  plan_count: 2
  slug: coudrebros-eu-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Coudre Bros. Rate Limits
  slug: coudrebros-eu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Coudre Bros. API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 3
  slug: coudrebros-eu-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.39
  coverage:
    artifact_dirs: 34
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 69.2
    developer_ergonomics: 40.1
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Coudre Bros. Authentication
  slug: coudrebros-eu-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Coudre Bros. Domain Security
  slug: coudrebros-eu-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 3
skills:
- name: append-decision-log
  slug: coudrebros-eu-append-decision-log
  url: https://artifacts.apis.io/coudrebros-eu/skills/coudrebros-eu-append-decision-log.md
- name: mint-cardano-nft
  slug: coudrebros-eu-mint-cardano-nft
  url: https://artifacts.apis.io/coudrebros-eu/skills/coudrebros-eu-mint-cardano-nft.md
- name: notarize-content-hash
  slug: coudrebros-eu-notarize-content-hash
  url: https://artifacts.apis.io/coudrebros-eu/skills/coudrebros-eu-notarize-content-hash.md
slug: coudrebros-eu
tags:
- Company
- Cardano
- Blockchain
- Stake Pool
- NFT
- Minting
- Notary
- AI Agents
- MCP
- Web3
website: https://www.coudrebros.eu/
---
