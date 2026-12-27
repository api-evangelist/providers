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
  - sandbox
  - '{''url'': ''https://www.usecocreate.io/'', ''status'': 301, ''note'': ''declared website redirects to https://www.cocreate.ink/ — a different registrable domain (usecocreate.io -> cocreate.ink), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API for token-driven communities on Polygon: users and hosted wallets; ERC-20 / ERC-721 / ERC-1155 and Soulbound token contract deployment, minting, patching, and transfers (sync + async with sta'
  name: Co:Create API
  slug: cocreate-api
artifact_total: 3
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.usecocreate.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usecocreate.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.usecocreate.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usecocreate.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://medium.com/use-co-create
- group: company
  title: ''
  type: Website
  url: https://www.usecocreate.io/
- group: auth
  href: https://artifacts.apis.io/co-create/authentication/co-create-authentication.yml
  title: ''
  type: Authentication
  url: authentication/co-create-authentication.yml
- group: start
  href: https://artifacts.apis.io/co-create/sandbox/co-create-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/co-create-sandbox.yml
- group: design
  href: https://artifacts.apis.io/co-create/conventions/co-create-conventions.yml
  title: ''
  type: Conventions
  url: conventions/co-create-conventions.yml
- group: design
  href: https://artifacts.apis.io/co-create/conformance/co-create-conformance.yml
  title: ''
  type: Conformance
  url: conformance/co-create-conformance.yml
- group: design
  href: https://artifacts.apis.io/co-create/lifecycle/co-create-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/co-create-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/co-create/security/co-create-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/co-create-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/co-create/llms/co-create-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/co-create-llms.txt
created: '2026-07-17'
description: Co:Create (operated by Gesso Labs, Inc.) was an a16z crypto-backed web3 platform that gave brands and developers a REST API to build and run token-driven loyalty, rewards, and community programs on the Polygon blockchain. Its API-first toolkit let teams create and manage users and hosted wallets, deploy and manage ERC-20, ERC-721, ERC-1155, and Soulbound token contracts, mint and transfer tokens (with synchronous and asynchronous variants plus status polling), run reward Campaigns with built-in business logic, issue Referrals, and offer Redemptions, Auctions, and Prize Draws. It also provided NFT media/metadata hosting, fiat and crypto checkout (via a Crossmint integration), a Co:Create SDK, and Shopify/Salesforce integrations. The public developer surface (docs.usecocreate.io, api.cocrt.xyz) is now offline; this profile is reconstructed from the provider's own published documentation (archived) and preserved for the network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/co-create.png
layout: provider
modified: '2026-07-18'
name: Co:Create
nav: Providers
network: true
overview: 'Co:Create is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Loyalty, Rewards, and NFT.


  Co:Create''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, sandbox, and 7 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 17.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 17.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/co-create/co-create-2026-07-25T205812.png
security:
- kind: authentication
  name: Co:Create Authentication
  slug: co-create-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Co:Create Domain Security
  slug: co-create-domain-security
  summary_line: TLSv1.3 · DMARC
slug: co-create
tags:
- Company
- Web3
- Loyalty
- Rewards
- NFT
- Blockchain
- Polygon
- Tokens
- Community
- Cryptocurrency
- Loyalty & Incentives
website: https://www.usecocreate.io/
---
