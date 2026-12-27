---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Axelar Agentic Access
  operation_count: 9
  slug: axelar-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- description: Retrieves information about the Axelar network and the AXL token. Provides access to metrics such as circulating supply, total supply, inflation, total value locked (TVL) across 80+ chains and 30+ ass
  name: Axelarscan API
  slug: axelarscan
- description: Exposes metrics for validators operating on the Axelar network, including heartbeat status, uptime percentages, proposed block counts, voting participation, and quadratic voting scores. Useful for del
  name: Axelar Validator API
  slug: validator
- description: Provides insights into cross-chain token transfers executed through the Axelar network. Returns transfer status, source and destination chain details, asset denomination, amounts, confirmation counts,
  name: Axelar Token Transfer API
  slug: token-transfer
- description: Returns information about General Message Passing (GMP) calls routed through the Axelar network. Provides transaction status, source and destination chain data, contract call payloads, gas payment sta
  name: Axelar GMP API
  slug: gmp
- description: JavaScript/TypeScript SDK wrapping common cross-chain operations on the Axelar network. Key classes include AxelarAssetTransfer (generates deposit addresses for token transfers), AxelarQueryAPI (fee e
  name: AxelarJS SDK
  slug: axelarjs-sdk
- baseURL: https://api.axelarscan.io/api
  baseurl_source: declared
  description: The Chains API from Axelar — 3 operation(s) for chains.
  name: Axelar Chains API
  slug: axelar-chains-api
- baseURL: https://api.axelarscan.io/api
  baseurl_source: declared
  description: The Contracts API from Axelar — 3 operation(s) for contracts.
  name: Axelar Contracts API
  slug: axelar-contracts-api
- baseURL: https://api.axelarscan.io/api
  baseurl_source: declared
  description: The Health API from Axelar — 1 operation(s) for health.
  name: Axelar Health API
  slug: axelar-health-api
- baseURL: https://api.axelarscan.io/api
  baseurl_source: declared
  description: The Payloads API from Axelar — 2 operation(s) for payloads.
  name: Axelar Payloads API
  slug: axelar-payloads-api
artifact_total: 23
collections:
- collection_type: open
  name: Amplifier GMP Chains API
  slug: open-axelar-chains-api
- collection_type: open
  name: Amplifier GMP Chains Contracts API
  slug: open-axelar-contracts-api
- collection_type: open
  name: Amplifier GMP Chains Health API
  slug: open-axelar-health-api
- collection_type: open
  name: Amplifier GMP Chains Payloads API
  slug: open-axelar-payloads-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/axelarnetwork/axelarjs-sdk/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/axelarnetwork/axelarjs-sdk/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/axelarnetwork/axelarjs-sdk/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/axelar/agentic-access/axelar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/axelar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/axelar/security/axelar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axelar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axelar.network/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.axelar.dev/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/axelarnetwork
- group: other
  title: ''
  type: Explorer
  url: https://axelarscan.io/
- group: docs
  title: ''
  type: APIDocumentation
  url: https://docs.axelarscan.io/
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/aRZ3Ra6f7D
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/axelar
- group: company
  title: ''
  type: Blog
  url: https://axelar.network/blog
- group: commercial
  href: https://artifacts.apis.io/axelar/plans/axelar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axelar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/axelar/rate-limits/axelar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/axelar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/axelar/finops/axelar-finops.yml
  title: ''
  type: FinOps
  url: finops/axelar-finops.yml
created: '2026-06-13'
description: Axelar is a decentralized cross-chain communication network that enables secure interoperability across 80+ blockchains including EVM chains, Cosmos, Solana, Sui, Stellar, and XRPL. The network provides General Message Passing (GMP) for arbitrary cross-chain contract calls, the Interchain Token Service (ITS) for deploying and bridging tokens across chains, and the Axelarscan API suite for querying network state, validator metrics, token transfer status, and GMP transaction data. Developer tooling includes the AxelarJS SDK, the Mobius Development Stack (MDS), and Axelar Virtual Machine (AVM).
examples:
- key_count: 3
  name: Broadcast Contract Request
  slug: broadcast-contract-request
- key_count: 3
  name: Get Tasks Response
  slug: get-tasks-response
- key_count: 3
  name: Publish Events Request
  slug: publish-events-request
finops:
- has_sources: true
  method: generated
  name: Axelar Finops
  primary_unit: ''
  service_category: Blockchain Infrastructure
  slug: axelar-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/axelar.png
json_schemas:
- name: Amplifier GMP API Schemas
  property_count: 0
  slug: amplifier-gmp-api
layout: provider
modified: '2026-06-13'
name: Axelar
nav: Providers
network: true
overview: 'Axelar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Chains API, Contracts API, Health API, and 6 more. Tagged areas include Blockchain, Cross-Chain, Interoperability, Web3, and General Message Passing.


  The Axelar catalog on APIs.io includes 1 Spectral governance ruleset.


  Axelar''s developer surface includes documentation, GitHub presence, engineering blog, and 13 more developer resources.'
plans:
- name: Axelar Plans Pricing
  plan_count: 2
  slug: axelar-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Axelar Rate Limits
  slug: axelar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Axelar — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: axelar-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    - against: base
      contribution: -0.16
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 39.7
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 24.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/axelar/axelar-2026-06-20T172905.png
security:
- kind: domain-security
  name: Axelar Domain Security
  slug: axelar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: axelar
tags:
- Blockchain
- Cross-Chain
- Interoperability
- Web3
- General Message Passing
- Token Bridge
- Cosmos
- EVM
website: https://axelar.network/
---
