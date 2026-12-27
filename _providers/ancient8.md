---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Public Ethereum JSON-RPC interface for the Ancient8 Mainnet (chain ID 888888888, currency ETH), available over HTTPS and WebSocket. Standard Ethereum method set for reading chain state and submitting '
  name: Ancient8 Mainnet JSON-RPC
  slug: ancient8-mainnet-json-rpc
- description: Public Ethereum JSON-RPC interface for the Ancient8 Celestia testnet (chain ID 28122024, currency ETH), available over HTTPS and WebSocket for development and integration testing.
  name: Ancient8 Testnet JSON-RPC (Celestia)
  slug: ancient8-testnet-json-rpc-celestia
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://ancient8.gg/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ancient8.gg/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ancient8.gg/building-on-ancient8/deploying-smart-contracts
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ancient8-gg
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.ancient8.gg/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.ancient8.gg/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/ancient8/llms/ancient8-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ancient8-llms.txt
- group: design
  href: https://artifacts.apis.io/ancient8/conformance/ancient8-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ancient8-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ancient8/security/ancient8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ancient8-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ancient8/terms/ancient8-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ancient8-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ancient8/privacy/ancient8-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ancient8-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ancient8/eligibility/ancient8-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ancient8-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ancient8/data-license/ancient8-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ancient8-data-license.yml
created: '2026-07-17'
description: Ancient8 is a gaming-focused Ethereum Layer 2 blockchain built on the Optimism OP Stack with Celestia for data availability, designed to power Web3 gaming experiences at scale. The network is EVM-equivalent, so developers deploy Solidity smart contracts and dApps using standard tooling (Hardhat, Remix, thirdweb) against a public Ethereum JSON-RPC interface. Ancient8 Mainnet uses chain ID 888888888 with ETH as its gas currency, complemented by a Celestia-backed testnet, native and third-party bridges (Meson, Relay), block explorers (Routescan, Blockscout/A8Scan), a faucet, staking, and a vault. The programmable surface exposed to integrators is the JSON-RPC endpoint over HTTPS and WebSocket. Backed by Pantera Capital and surfaced into the API Evangelist network from its venture portfolio.
image: https://ancient8.gg/images/thumbnail.jpg
layout: provider
modified: '2026-07-17'
name: Ancient8
nav: Providers
network: true
overview: 'Ancient8 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Ethereum, and Layer 2.


  Ancient8''s developer surface includes documentation, getting-started guide, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 18.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 18.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ancient8/ancient8-2026-07-25T200216.png
security:
- kind: domain-security
  name: Ancient8 Domain Security
  slug: ancient8-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ancient8
tags:
- Company
- Cryptocurrency
- Blockchain
- Ethereum
- Layer 2
- Web3 Gaming
- OP Stack
- JSON-RPC
website: https://ancient8.gg/
---
