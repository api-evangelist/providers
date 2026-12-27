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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.mainnet.valora.xyz
  baseurl_source: declared
  conformant_ops: 1
  description: Divvi Hooks API (positions and shortcuts), served under /hooks-api
  name: Valora Hooks API
  slug: valora-hooks-api
- baseURL: https://api.mainnet.valora.xyz
  baseurl_source: declared
  description: Swap quotes
  name: Valora Swaps API
  slug: valora-swaps-api
- baseURL: https://api.mainnet.valora.xyz
  baseurl_source: declared
  conformant_ops: 0
  description: Token metadata and prices
  name: Valora Tokens API
  slug: valora-tokens-api
- baseURL: https://api.mainnet.valora.xyz
  baseurl_source: declared
  description: Transaction simulation
  name: Valora Transactions API
  slug: valora-transactions-api
- baseURL: https://api.mainnet.valora.xyz
  baseurl_source: declared
  description: NFTs held by an address
  name: Valora Nfts API
  slug: valora-nfts-api
artifact_total: 15
collections:
- collection_type: open
  name: Valora hooks API
  slug: open-valora-hooks-api
- collection_type: open
  name: Valora hooks nfts API
  slug: open-valora-nfts-api
- collection_type: open
  name: Valora hooks swaps API
  slug: open-valora-swaps-api
- collection_type: open
  name: Valora hooks tokens API
  slug: open-valora-tokens-api
- collection_type: open
  name: Valora hooks transactions API
  slug: open-valora-transactions-api
common:
- group: auth
  href: https://artifacts.apis.io/valora/security/valora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valora.xyz
- group: company
  title: ''
  type: Blog
  url: https://valora.xyz/blog
- group: operate
  title: ''
  type: Support
  url: https://support.valoraapp.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valora.xyz/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://valora.xyz/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/valora-xyz
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/valora-xyz/wallet/tree/main/docs
- group: build
  href: https://artifacts.apis.io/valora/packages/valora-packages.yml
  title: ''
  type: Packages
  url: packages/valora-packages.yml
- group: build
  href: https://artifacts.apis.io/valora/packages/valora-packages.yml
  title: ''
  type: SDKs
  url: packages/valora-packages.yml
- group: agent
  href: https://artifacts.apis.io/valora/mcp/valora-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/valora-mcp.yml
- group: agent
  href: https://artifacts.apis.io/valora/llms/valora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valora-llms.txt
- group: other
  href: https://artifacts.apis.io/valora/overlays/valora-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/valora-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/valora/conformance/valora-conformance.yml
  title: ''
  type: Conformance
  url: conformance/valora-conformance.yml
- group: design
  href: https://artifacts.apis.io/valora/errors/valora-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/valora-problem-types.yml
- group: design
  href: https://artifacts.apis.io/valora/lifecycle/valora-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/valora-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/valora/sandbox/valora-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/valora-sandbox.yml
- group: design
  href: https://artifacts.apis.io/valora/conventions/valora-conventions.yml
  title: ''
  type: Conventions
  url: conventions/valora-conventions.yml
- group: operate
  href: https://artifacts.apis.io/valora/changelog/valora-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/valora-changelog.yml
- group: design
  href: https://artifacts.apis.io/valora/data-model/valora-data-model.yml
  title: ''
  type: DataModel
  url: data-model/valora-data-model.yml
- group: auth
  href: https://artifacts.apis.io/valora/authentication/valora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/valora-authentication.yml
- group: agent
  href: https://artifacts.apis.io/valora/skills/valora-price-defi-positions.md
  title: Price a wallet's DeFi positions with Valora
  type: AgentSkill
  url: skills/valora-price-defi-positions.md
- group: agent
  href: https://artifacts.apis.io/valora/skills/valora-discover-and-trigger-shortcuts.md
  title: Discover and trigger Valora shortcuts
  type: AgentSkill
  url: skills/valora-discover-and-trigger-shortcuts.md
- group: commercial
  href: https://artifacts.apis.io/valora/terms/valora-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/valora-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/valora/privacy/valora-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/valora-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/valora/eligibility/valora-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/valora-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/valora/data-license/valora-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/valora-data-license.yml
created: '2026-07-17'
description: Valora is an open-source, self-custodial mobile crypto wallet focused on making digital assets and peer-to-peer payments simple and accessible from a phone. Born in the Celo ecosystem and now multichain (Celo, Ethereum, Arbitrum, Optimism, Base, Polygon), it pairs the wallet app with a public API for token prices, swap quotes, NFTs, and transaction simulation, plus the Divvi Hooks platform that lets developers extend the app with position-pricing and shortcut hooks. Valora Inc is backed by a16z and Polychain.
image: https://avatars.githubusercontent.com/u/85907816?v=4
layout: provider
modified: '2026-07-21'
name: Valora
nav: Providers
network: true
overview: 'Valora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Hooks API, Swaps API, Tokens API, and 2 more. Tagged areas include Company, Cryptocurrency, Wallets, Payments, and DeFi.


  The Valora catalog on APIs.io includes 1 Spectral governance ruleset.


  Valora''s developer surface includes engineering blog, support, documentation, sandbox, changelog, authentication, and 21 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Valora API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: valora-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.5
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 13.9
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 28.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/valora/valora-2026-09-02T165333.png
security:
- kind: authentication
  name: Valora Authentication
  slug: valora-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Valora Domain Security
  slug: valora-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 2
skills:
- name: Discover and trigger Valora shortcuts
  slug: valora-discover-and-trigger-shortcuts
  url: https://artifacts.apis.io/valora/skills/valora-discover-and-trigger-shortcuts.md
- name: Price a wallet's DeFi positions with Valora
  slug: valora-price-defi-positions
  url: https://artifacts.apis.io/valora/skills/valora-price-defi-positions.md
slug: valora
tags:
- Company
- Cryptocurrency
- Wallets
- Payments
- DeFi
- Blockchain
- Celo
- Mobile
website: https://valora.xyz
---
