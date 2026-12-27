---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API for takers/aggregators: discover market makers, query indicative price levels, request signed executable RFQ quotes, and check trader rate-limit restrictions. Quotes settle on-chain via Hashf'
  name: Hashflow Taker API v3
  slug: hashflow-taker-api-v3
- description: 'REST API for market makers: publish price levels, receive RFQs, sign quotes, and manage restrictions on the Hashflow exchange.'
  name: Hashflow Market Maker API v3
  slug: hashflow-market-maker-api-v3
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.hashflow.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.hashflow.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hashflow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hashflow.com/hashflow
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hashflow.com/hashflow/taker/getting-started-api-v3
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hashflow.com/hashflow/taker/getting-started-api-v3
- group: company
  title: ''
  type: Blog
  url: https://blog.hashflow.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hashflownetwork
- group: start
  title: ''
  type: SignUp
  url: https://app.hashflow.com/
- group: operate
  title: ''
  type: Support
  url: https://hashflow.com/discord
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.hashflow.com/hashflow/hashflow/protocol-fees-and-revenue-share
- group: agent
  href: https://artifacts.apis.io/hashflow/llms/hashflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hashflow-llms.txt
- group: build
  href: https://artifacts.apis.io/hashflow/packages/hashflow-packages.yml
  title: ''
  type: Packages
  url: packages/hashflow-packages.yml
- group: build
  href: https://artifacts.apis.io/hashflow/packages/hashflow-packages.yml
  title: ''
  type: SDKs
  url: packages/hashflow-packages.yml
- group: auth
  href: https://artifacts.apis.io/hashflow/authentication/hashflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hashflow-authentication.yml
- group: design
  href: https://artifacts.apis.io/hashflow/conventions/hashflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hashflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/hashflow/errors/hashflow-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hashflow-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hashflow/data-model/hashflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hashflow-data-model.yml
- group: design
  href: https://artifacts.apis.io/hashflow/lifecycle/hashflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hashflow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hashflow/conformance/hashflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hashflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hashflow/mcp/hashflow-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hashflow-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hashflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/hashflow/security/hashflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hashflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hashflow/security/hashflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hashflow-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://immunefi.com/bounty/hashflow/
created: '2026-07-17'
description: Hashflow is a decentralized exchange (DEX) and the leading request-for-quote (RFQ) trading platform in crypto. Instead of an automated market maker (AMM) pricing curve, Hashflow brokers signed, off-chain-priced quotes from a network of professional market makers, giving traders zero-slippage, MEV-protected swaps across EVM chains and Solana, including cross-chain trades. Market makers publish price levels and respond to RFQs with EIP-712 signed quotes that settle on-chain via the HashflowRouter contract. Developers integrate through the Taker API v3 (market-makers, price-levels, rfq, and restrictions endpoints) and market-maker tooling, with first-party JavaScript and Python SDKs.
image: https://www.hashflow.com/logo.png
layout: provider
modified: '2026-10-06'
name: Hashflow
nav: Providers
network: true
overview: 'Hashflow is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Decentralized Exchange, RFQ, and Trading.


  Hashflow''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, support, pricing, and 18 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.4
      facet: regulatory
      mean: 20.6
      score: 23.3
      weight: 0.15
    base: 25.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.92
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 25.9
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hashflow/hashflow-2026-07-25T220747.png
security:
- kind: authentication
  name: Hashflow Authentication
  slug: hashflow-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Hashflow Domain Security
  slug: hashflow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hashflow Vulnerability Disclosure
  slug: hashflow-vulnerability-disclosure
  summary_line: disclosure policy published
skill_count: 1
skills:
- name: Get an RFQ quote and execute a swap on Hashflow
  slug: hashflow-quote-and-swap
  url: https://artifacts.apis.io/hashflow/skills/hashflow-quote-and-swap.md
slug: hashflow
tags:
- Company
- DeFi
- Decentralized Exchange
- RFQ
- Trading
- Cryptocurrency
- Market Making
- Cross-Chain
- Blockchain
- Web3
website: https://www.hashflow.com/
---
