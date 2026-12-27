---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Solscan Agentic Access
  operation_count: 22
  slug: solscan-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- description: Free, lower-rate-limit public API exposing basic account, transaction, and token endpoints used by the Solscan UI.
  name: Solscan Public API
  slug: public-api
- description: Commercial Pro API with full account, transaction, token, NFT, DeFi, and analytics endpoints. Higher rate limits, decoded events, and historical depth. Authentication via token header.
  name: Solscan Pro API
  slug: pro-api
- baseURL: https://public-api.solscan.io
  baseurl_source: declared
  description: Solana account data
  name: Solscan Account API
  slug: solscan-account-api
- baseURL: https://public-api.solscan.io
  baseurl_source: declared
  description: Block lookups
  name: Solscan Block API
  slug: solscan-block-api
- baseURL: https://public-api.solscan.io
  baseurl_source: declared
  description: NFT collection data
  name: Solscan NFT API
  slug: solscan-nft-api
- baseURL: https://public-api.solscan.io
  baseurl_source: declared
  description: SPL token data
  name: Solscan Token API
  slug: solscan-token-api
- baseURL: https://public-api.solscan.io
  baseurl_source: declared
  description: Transaction lookups
  name: Solscan Transaction API
  slug: solscan-transaction-api
artifact_total: 20
collections:
- collection_type: open
  name: Solscan Pro Account API
  slug: open-solscan-account-api
- collection_type: open
  name: Solscan Pro Block API
  slug: open-solscan-block-api
- collection_type: open
  name: Solscan Pro NFT API
  slug: open-solscan-nft-api
- collection_type: open
  name: Solscan Pro Token API
  slug: open-solscan-token-api
- collection_type: open
  name: Solscan Pro Transaction API
  slug: open-solscan-transaction-api
common:
- group: agent
  href: https://artifacts.apis.io/solscan/agentic-access/solscan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solscan-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/solscan/rules/solscan-rules.yml
  title: ''
  type: Spectral
  url: rules/solscan-rules.yml
- group: design
  href: https://artifacts.apis.io/solscan/vocabulary/solscan-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/solscan-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/solscan/cli/solscan-cli.yml
  title: ''
  type: CLI
  url: cli/solscan-cli.yml
- group: design
  href: https://artifacts.apis.io/solscan/conventions/solscan-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solscan-conventions.yml
- group: auth
  href: https://artifacts.apis.io/solscan/authentication/solscan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solscan-authentication.yml
- group: design
  href: https://artifacts.apis.io/solscan/conformance/solscan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solscan-conformance.yml
- group: agent
  href: https://artifacts.apis.io/solscan/llms/solscan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solscan-llms.txt
- group: agent
  href: https://artifacts.apis.io/solscan/mcp/solscan-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/solscan-mcp.yml
- group: agent
  href: https://artifacts.apis.io/solscan/well-known/solscan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solscan-well-known.yml
- group: other
  href: https://artifacts.apis.io/solscan/hosts/solscan-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solscan-hosts.yml
- group: other
  href: https://artifacts.apis.io/solscan/vendors/solscan-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/solscan-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://solscan.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solscan.io/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://solscan.io/user/signin
- group: docs
  title: ''
  type: APIReference
  url: https://pro-api.solscan.io/pro-api-docs/v2.0/reference/endpoint-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://pro-api.solscan.io/pro-api-docs/v2.0/playground/v2-account-transfer
- group: company
  title: ''
  type: Website
  url: https://solscan.io
- group: auth
  href: https://artifacts.apis.io/solscan/security/solscan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solscan-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solscanofficial
- group: start
  title: ''
  type: Portal
  url: https://solscan.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.solscan.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://solscan.io/apis
- group: commercial
  href: https://artifacts.apis.io/solscan/plans/solscan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solscan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/solscan/rate-limits/solscan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solscan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/solscan/finops/solscan-finops.yml
  title: ''
  type: FinOps
  url: finops/solscan-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.solscan.io/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/solscanofficial/solscan-skills
created: '2026-05-08'
description: Solscan is a leading Solana blockchain explorer that provides both a free public API and a paid Pro API. The public API offers basic account, transaction, token, and NFT data with lower rate limits, while the Pro API delivers full‑featured, decoded on‑chain information, higher rate limits, historical depth, and advanced DeFi analytics. It serves developers building wallets, analytics dashboards, compliance tools, and other Solana‑based applications. Authentication is required for Pro endpoints via a bearer token.
finops:
- has_sources: true
  method: generated
  name: Solscan Finops
  primary_unit: ''
  service_category: Crypto Explorer
  slug: solscan-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/solscan.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.solscan.io over HTTP; 55 tools listed.
  name: Solscan MCP Server
  slug: solscan
modified: '2026-09-16'
name: Solscan
nav: Providers
network: true
overview: 'Solscan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Block API, NFT API, and 4 more. Tagged areas include Web3, Solana, Explorer, Onchain, and Tokens.


  The Solscan catalog on APIs.io includes 1 Spectral governance ruleset.


  Solscan''s developer surface includes CLI, authentication, API reference, getting-started guide, developer portal, documentation, pricing, and 21 more developer resources.'
plans:
- name: Solscan Plans Pricing
  plan_count: 5
  slug: solscan-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Solscan Rate Limits
  slug: solscan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Solscan API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: solscan-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 45.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.78
  coverage:
    artifact_dirs: 25
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 51.3
    developer_ergonomics: 64.4
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/solscan/solscan-2026-06-20T194154.png
security:
- kind: authentication
  name: Solscan Authentication
  slug: solscan-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Solscan Domain Security
  slug: solscan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: solscan
tags:
- Web3
- Solana
- Explorer
- Onchain
- Tokens
- NFT
website: https://solscan.io
---
