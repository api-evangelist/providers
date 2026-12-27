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
    agent_skills: verified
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
  score: 3.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The off-chain Gondi GraphQL API (api.gondi.xyz/graphql) is the order/offer book and indexing layer behind the Gondi NFT lending protocol. It exposes 76 queries and 48 mutations across 325 types: Sign-'
  name: Gondi GraphQL API
  slug: gondi-graphql
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://www.gondi.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gondi.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://gondixyz.github.io/gondi-js/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gondi.xyz/learn/how-to-make-a-loan-offer
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gondixyz
- group: company
  title: ''
  type: Blog
  url: https://www.gondi.xyz/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/gondi
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.gondi.xyz/gondi-v3/protocol-fees
- group: start
  title: ''
  type: SignUp
  url: https://www.gondi.xyz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gondi.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gondi.xyz/privacy
- group: docs
  href: https://artifacts.apis.io/gondi/graphql/gondi-graphql.md
  title: ''
  type: GraphQL
  url: graphql/gondi-graphql.md
- group: build
  href: https://artifacts.apis.io/gondi/packages/gondi-packages.yml
  title: ''
  type: Packages
  url: packages/gondi-packages.yml
- group: build
  href: https://artifacts.apis.io/gondi/packages/gondi-packages.yml
  title: ''
  type: SDKs
  url: packages/gondi-packages.yml
- group: agent
  href: https://artifacts.apis.io/gondi/llms/gondi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gondi-llms.txt
- group: agent
  href: https://artifacts.apis.io/gondi/mcp/gondi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gondi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gondi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/gondi/authentication/gondi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gondi-authentication.yml
- group: design
  href: https://artifacts.apis.io/gondi/conventions/gondi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gondi-conventions.yml
- group: design
  href: https://artifacts.apis.io/gondi/conformance/gondi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gondi-conformance.yml
- group: design
  href: https://artifacts.apis.io/gondi/lifecycle/gondi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gondi-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/gondi/changelog/gondi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gondi-changelog.yml
- group: design
  href: https://artifacts.apis.io/gondi/data-model/gondi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gondi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gondi/security/gondi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gondi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gondi/security/gondi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gondi-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gondi.xyz/vulnerability-disclosure
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gondixyz/mcp
created: '2026-07-17'
description: 'Gondi is a decentralized, non-custodial, peer-to-peer protocol for trading and financing NFTs, deployed on Ethereum mainnet and HypeEVM. NFT owners borrow WETH, HYPE, or USDC against ERC-721 / ERC-1155 collateral with pro-rata interest, no oracles, and no forced liquidations, while lenders compete to refinance loans to better terms (full, tranche, and trim-the-top refinancing). Beyond the on-chain smart contracts, Gondi operates an off-chain GraphQL API at api.gondi.xyz that powers the dApp and the official gondi-js (TypeScript) and Python SDKs: it is the order/offer book and indexer for generating, signing, saving, listing, hiding, and renegotiating loan offers, browsing collections, NFTs, listings, orders, and loans, and managing users, linked wallets, notifications, and API keys. Authentication is Sign-In With Ethereum (EIP-4361) plus programmatic API keys. Gondi is backed by Pantera Capital.'
graphqls:
- description: Gondi is a decentralized, non-custodial, peer-to-peer protocol for trading and financing NFTs,
  name: Gondi GraphQL API
  slug: gondi-graphql
image: https://cdn.gondi.xyz/site/og/og-image-gondi-v4.png
layout: provider
modified: '2026-07-19'
name: Gondi
nav: Providers
network: true
overview: 'Gondi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, NFT, DeFi, and Lending.


  Gondi''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 20 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 23.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.07
  coverage:
    artifact_dirs: 18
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
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 25.1
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gondi/gondi-2026-07-25T220037.png
security:
- kind: authentication
  name: Gondi Authentication
  slug: gondi-authentication
  summary_line: siwe/apiKey · 2 schemes
- kind: domain-security
  name: Gondi Domain Security
  slug: gondi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gondi Vulnerability Disclosure
  slug: gondi-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: Authenticate to Gondi with Sign-In With Ethereum
  slug: gondi-authenticate
  url: https://artifacts.apis.io/gondi/skills/gondi-authenticate.md
- name: Make a loan offer on Gondi
  slug: gondi-make-loan-offer
  url: https://artifacts.apis.io/gondi/skills/gondi-make-loan-offer.md
- name: Refinance / renegotiate a Gondi loan
  slug: gondi-refinance-loan
  url: https://artifacts.apis.io/gondi/skills/gondi-refinance-loan.md
slug: gondi
tags:
- Company
- Cryptocurrency
- NFT
- DeFi
- Lending
- NFT Finance
- GraphQL
- Web3
website: https://www.gondi.xyz/
---
