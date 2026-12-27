---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: CIDE Network Agentic Access
  operation_count: 5
  slug: cidenetwork-com-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 1
apis:
- baseURL: https://cidenetwork.com
  baseurl_source: declared
  description: 'Testnet-only business, contracts and developer API from CIDE Network: create testnet digital invoices, create testnet sandbox API keys, run a testnet connection check, run read-only smart contract dry'
  name: CIDE Business & Ecosystem API
  slug: cide-business-ecosystem-api
- description: 'Public, read-only JSON endpoint reporting the CIDE X DEX protocol gateway state on the CIDE mainnet (chain id cide-mainnet-v1): service version, mainnet height, supported pools and bridge lock state. '
  name: CIDE X DEX Protocol Status
  slug: cide-x-dex-protocol-status
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/cidenetwork-com/agentic-access/cidenetwork-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cidenetwork-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cidenetwork-com/plans/cidenetwork-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cidenetwork-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cidenetwork-com/rules/cidenetwork-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cidenetwork-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cidenetwork-com/conformance/cidenetwork-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cidenetwork-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cidenetwork-com/llms/cidenetwork-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cidenetwork-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cidenetwork-com/hosts/cidenetwork-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cidenetwork-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cidenetwork-com/vendors/cidenetwork-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cidenetwork-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cidenetwork-com/security/cidenetwork-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cidenetwork-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cidenetwork.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cidenetwork.com/en/developers/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cidenetwork.com/en/developers/
- group: operate
  title: ''
  type: Support
  url: https://cidenetwork.com/en/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://cidenetwork.com/en/status/
- group: auth
  title: ''
  type: Security
  url: https://cidenetwork.com/en/security/
- group: company
  title: ''
  type: Newsroom
  url: https://cidenetwork.com/en/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://cidenetwork.com/en/fees/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cidenetwork.com/en/legal/#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cidenetwork.com/en/legal/#privacy
created: '2026-12-18'
description: CIDE Network is a blockchain ecosystem built around its own layer-1 chain (cide-mainnet-v1), the CIDE X decentralized exchange, a self-custody wallet and the CIDE AI assistant, alongside business, smart-contract, token and NFT tooling. Its developer hub publishes an OpenAPI 3.0.3 definition for the CIDE Business & Ecosystem API, which describes TESTNET functions only (testnet invoices, sandbox API keys, connection checks, read-only contract dry-run simulation and NFT media preview), and a public read-only JSON status endpoint for the CIDE X DEX protocol on cide-mainnet-v1.
layout: provider
modified: '2026-12-18'
name: CIDE Network
nav: Providers
network: true
overview: 'CIDE Network publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including CIDE Business & Ecosystem API, and 1 more. Tagged areas include Blockchain, Layer 1, Decentralized Exchange, Crypto Wallet, and Web3.


  The CIDE Network catalog on APIs.io includes 1 Spectral governance ruleset.


  CIDE Network''s developer surface includes documentation, support, pricing, and 15 more developer resources.'
plans:
- name: CIDE Network Plans Pricing
  plan_count: 6
  slug: cidenetwork-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: CIDE Network Rate Limits
  slug: cidenetwork-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: CIDE Network API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: cidenetwork-com-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 20.6
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.48
  coverage:
    artifact_dirs: 14
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 35.6
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: CIDE Network Domain Security
  slug: cidenetwork-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cidenetwork-com
tags:
- Blockchain
- Layer 1
- Decentralized Exchange
- Crypto Wallet
- Web3
- Smart Contracts
- Testnet
website: https://cidenetwork.com/
---
