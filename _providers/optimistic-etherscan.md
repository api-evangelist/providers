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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Optimism Etherscan Agentic Access
  operation_count: 1
  slug: optimistic-etherscan-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api-optimistic.etherscan.io/api
  baseurl_source: declared
  description: Address balances, transaction lists, and token holdings on OP Mainnet
  name: Optimism Etherscan Accounts API
  slug: optimistic-etherscan-accounts-api
artifact_total: 17
collections:
- collection_type: open
  name: Optimism Etherscan Accounts API
  slug: open-optimistic-etherscan-accounts-api
- collection_type: open
  name: Optimism Etherscan Accounts Blocks API
  slug: open-optimistic-etherscan-blocks-api
- collection_type: open
  name: Optimism Etherscan Accounts Contracts API
  slug: open-optimistic-etherscan-contracts-api
- collection_type: open
  name: Optimism Etherscan Accounts Geth Proxy API
  slug: open-optimistic-etherscan-geth-proxy-api
- collection_type: open
  name: Optimism Etherscan Accounts Stats API
  slug: open-optimistic-etherscan-stats-api
- collection_type: open
  name: Optimism Etherscan Accounts Tokens API
  slug: open-optimistic-etherscan-tokens-api
- collection_type: open
  name: Optimism Etherscan Accounts Transactions API
  slug: open-optimistic-etherscan-transactions-api
common:
- group: commercial
  href: https://artifacts.apis.io/optimistic-etherscan/plans/optimistic-etherscan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/optimistic-etherscan-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/optimistic-etherscan/finops/optimistic-etherscan-finops.yml
  title: ''
  type: FinOps
  url: finops/optimistic-etherscan-finops.yml
- group: company
  title: ''
  type: Website
  url: https://optimistic.etherscan.io/
- group: agent
  href: https://artifacts.apis.io/optimistic-etherscan/agentic-access/optimistic-etherscan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/optimistic-etherscan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/optimistic-etherscan/security/optimistic-etherscan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/optimistic-etherscan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/optimistic-etherscan/security/optimistic-etherscan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optimistic-etherscan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/optimistic-etherscan/authentication/optimistic-etherscan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/optimistic-etherscan-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://optimistic.etherscan.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.optimism.etherscan.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://etherscan.io/apis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://etherscan.io/apiterms
- group: start
  title: ''
  type: Signup
  url: https://optimistic.etherscan.io/myapikey
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.optimism.etherscan.io/support/rate-limits
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.etherscan.io/llms.txt
- group: start
  title: ''
  type: Sandbox
  url: https://docs.optimism.etherscan.io/optimism-sepolia-etherscan
created: '2026-06-13'
description: Optimism Etherscan is the official blockchain explorer and API platform for the Optimism L2 network (OP Mainnet, chain ID 10). It provides REST APIs for querying Optimism transactions, token events, smart contract source code, account balances, block data, and OP Mainnet statistics. API subscriptions have migrated to Etherscan API V2, enabling a single API key to access Optimism alongside 60+ EVM chains. The free tier covers select chains with 3 calls/second and 100,000 calls/day; paid plans start at $49/month for full multichain access.
finops:
- has_sources: false
  method: generated
  name: Optimism Etherscan Finops
  primary_unit: request
  service_category: API
  slug: optimistic-etherscan-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/optimistic-etherscan.png
jsonld:
- class_count: 0
  name: Optimistic Etherscan Context
  property_count: 39
  slug: optimistic-etherscan-context
layout: provider
modified: '2026-06-13'
name: Optimism Etherscan
nav: Providers
network: true
overview: 'Optimism Etherscan publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Accounts API. Tagged areas include Blockchain, Optimism, Layer 2, Ethereum, and EVM.


  The Optimism Etherscan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Optimism Etherscan''s developer surface includes authentication, developer portal, documentation, pricing, signup flow, sandbox, and 9 more developer resources.'
plans:
- name: Optimism Etherscan Plans Pricing
  plan_count: 7
  slug: optimistic-etherscan-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 13
  name: Optimism Etherscan Rate Limits
  slug: optimistic-etherscan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Optimism Etherscan API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: optimistic-etherscan-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 41.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.39
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 27.3
    contract_quality: 61.3
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
screenshot: https://apis.io/screenshots/optimistic-etherscan/optimistic-etherscan-2026-08-17T124250.png
security:
- kind: authentication
  name: Optimism Etherscan Authentication
  slug: optimistic-etherscan-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Optimism Etherscan Domain Security
  slug: optimistic-etherscan-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Optimism Etherscan Vulnerability Disclosure
  slug: optimistic-etherscan-vulnerability-disclosure
  summary_line: no policy recorded
slug: optimistic-etherscan
tags:
- Blockchain
- Optimism
- Layer 2
- Ethereum
- EVM
- Web3
- Cryptocurrency
website: https://optimistic.etherscan.io/
---
