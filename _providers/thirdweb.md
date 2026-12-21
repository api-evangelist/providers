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
  band: agent-aware
  dimensions:
    agent_card: false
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
    error_semantics: false
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: thirdweb Agentic Access
  operation_count: 42
  slug: thirdweb-agentic-access
  summary_line: 42 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Wallet authentication flows.
  name: thirdweb Authentication API
  slug: thirdweb-authentication-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Smart contract read, write, and deployment.
  name: thirdweb Contracts API
  slug: thirdweb-contracts-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Backend transaction execution with server wallets.
  name: thirdweb Engine API
  slug: thirdweb-engine-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Indexed on-chain events, transactions, tokens, and NFTs.
  name: thirdweb Insight API
  slug: thirdweb-insight-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: AI blockchain interface.
  name: thirdweb Nebula API
  slug: thirdweb-nebula-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Bridge, swap, convert, onramp, and x402 payments.
  name: thirdweb Payments API
  slug: thirdweb-payments-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Token creation, listing, and ownership.
  name: thirdweb Tokens API
  slug: thirdweb-tokens-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Transaction submission and status.
  name: thirdweb Transactions API
  slug: thirdweb-transactions-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: User and server wallet management, signing, and transfers.
  name: thirdweb Wallets API
  slug: thirdweb-wallets-api
artifact_total: 26
collections:
- collection_type: open
  name: thirdweb Authentication API
  slug: open-thirdweb-authentication-api
- collection_type: open
  name: thirdweb Authentication Contracts API
  slug: open-thirdweb-contracts-api
- collection_type: open
  name: thirdweb Authentication Engine API
  slug: open-thirdweb-engine-api
- collection_type: open
  name: thirdweb Authentication Insight API
  slug: open-thirdweb-insight-api
- collection_type: open
  name: thirdweb Authentication Nebula API
  slug: open-thirdweb-nebula-api
- collection_type: open
  name: thirdweb Authentication Payments API
  slug: open-thirdweb-payments-api
- collection_type: open
  name: thirdweb Authentication Tokens API
  slug: open-thirdweb-tokens-api
- collection_type: open
  name: thirdweb Authentication Transactions API
  slug: open-thirdweb-transactions-api
- collection_type: open
  name: thirdweb Authentication Wallets API
  slug: open-thirdweb-wallets-api
- collection_type: open
  name: thirdweb API
  slug: open-thirdweb
common:
- group: agent
  href: https://artifacts.apis.io/thirdweb/agentic-access/thirdweb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thirdweb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/thirdweb/security/thirdweb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thirdweb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thirdweb/authentication/thirdweb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thirdweb-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.thirdweb.com/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thirdweb-dev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/third-web
- group: company
  title: ''
  type: Website
  url: https://thirdweb.com
- group: docs
  title: ''
  type: Documentation
  url: https://portal.thirdweb.com
- group: commercial
  href: https://artifacts.apis.io/thirdweb/plans/thirdweb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thirdweb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thirdweb/rate-limits/thirdweb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thirdweb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thirdweb/finops/thirdweb-finops.yml
  title: ''
  type: FinOps
  url: finops/thirdweb-finops.yml
created: '2026-06-20'
description: thirdweb is a full-stack web3 development platform. Its HTTP APIs unify wallet management, transaction execution, smart contract read/write, token and NFT operations, fiat-to-crypto payments and bridging, indexed on-chain data, and an AI blockchain interface across thousands of EVM chains and Solana, authenticated with a client ID or secret key.
finops:
- has_sources: true
  method: generated
  name: thirdweb Finops
  primary_unit: ''
  service_category: Web3 and Blockchain Infrastructure
  slug: thirdweb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thirdweb.png
layout: provider
modified: '2026-06-20'
name: thirdweb
nav: Providers
network: true
overview: 'thirdweb publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authentication API, Contracts API, Engine API, and 6 more. Tagged areas include Web3, Blockchain, Wallets, Smart Contracts, and Payments.


  The thirdweb catalog on APIs.io includes 1 Spectral governance ruleset.


  thirdweb''s developer surface includes authentication, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: thirdweb Plans Pricing
  plan_count: 5
  slug: thirdweb-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 6
  name: thirdweb Rate Limits
  slug: thirdweb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: thirdweb API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 2
  slug: thirdweb-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 19.5
      score: 9.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.2
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 48.4
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 26.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thirdweb/thirdweb-2026-06-20T195307.png
security:
- kind: authentication
  name: thirdweb Authentication
  slug: thirdweb-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: thirdweb Domain Security
  slug: thirdweb-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: thirdweb
tags:
- Web3
- Blockchain
- Wallets
- Smart Contracts
- Payments
- Indexer
- Ethereum
website: https://thirdweb.com
---
