---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://www.smartwallet.dev'', ''status'': 308, ''note'': ''declared website redirects to https://www.base.org/ — a different registrable domain (smartwallet.dev -> base.org), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    consent_identity: signal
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Core @coinbase/onchainkit npm package providing React components and TypeScript utilities for onchain apps. Includes Wallet, Identity, Transaction, Swap, Checkout, Fund, NFT, Token, and Earn component
  name: OnchainKit React SDK
  slug: onchainkit-sdk
- description: Bootstrap CLI (`npm create onchain`) that scaffolds a new OnchainKit application pre-wired with Wagmi, Viem, TailwindCSS, and Base. Generates starter projects for web apps and Mini Apps.
  name: create-onchain CLI
  slug: create-onchain-cli
- description: Utility that generates the Mini App manifest required to publish a Frames-based Mini App to Farcaster and other Mini App hosts. Validates manifest fields and handles signing.
  name: OnchainKit MiniApp Manifest Generator
  slug: miniapp-manifest
- description: OnchainKit components and connectors that expose Coinbase Smart Wallet — an ERC-4337 smart contract wallet — for sign-in, paymaster-sponsored transactions, passkeys, and session keys.
  name: Coinbase Smart Wallet Integration
  slug: smart-wallet
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/coinbase-onchain-kit/plans/coinbase-onchain-kit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coinbase-onchain-kit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coinbase-onchain-kit/rate-limits/coinbase-onchain-kit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coinbase-onchain-kit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coinbase-onchain-kit/finops/coinbase-onchain-kit-finops.yml
  title: ''
  type: FinOps
  url: finops/coinbase-onchain-kit-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/coinbase/onchainkit/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/coinbase/onchainkit/releases
- group: auth
  href: https://artifacts.apis.io/coinbase-onchain-kit/security/coinbase-onchain-kit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinbase-onchain-kit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.base.org/builders/onchainkit
- group: docs
  title: ''
  type: Documentation
  url: https://docs.base.org/onchainkit
- group: build
  title: ''
  type: GitHub
  url: https://github.com/coinbase/onchainkit
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coinbase
- group: build
  title: ''
  type: Package
  url: https://www.npmjs.com/package/@coinbase/onchainkit
- group: company
  title: ''
  type: Twitter
  url: https://x.com/OnchainKit
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/buildonbase
- group: commercial
  title: ''
  type: License
  url: https://github.com/coinbase/onchainkit/blob/main/LICENSE.md
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.base.org/llms.txt
- group: commercial
  href: https://artifacts.apis.io/coinbase-onchain-kit/terms/coinbase-onchain-kit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coinbase-onchain-kit-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/coinbase-onchain-kit/data-license/coinbase-onchain-kit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coinbase-onchain-kit-data-license.yml
created: '2026-05-23'
description: Coinbase OnchainKit is a TypeScript React framework from Coinbase for building onchain applications on Base and other EVM networks. It bundles ready-made React components (wallets, identity, transactions, swap, checkout, fund, NFT), TypeScript utilities, and integrations with Smart Wallet, Base Account, Frames, and Mini Apps. OnchainKit is distributed as the @coinbase/onchainkit npm package along with companion CLIs (create-onchain) and a MiniApp manifest generator. It is built on top of Wagmi, Viem, and TailwindCSS and is the recommended client SDK for the Base ecosystem.
finops:
- has_sources: false
  method: generated
  name: Coinbase OnchainKit Finops
  primary_unit: ''
  service_category: API
  slug: coinbase-onchain-kit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coinbase-onchain-kit.png
layout: provider
modified: '2026-05-23'
name: Coinbase OnchainKit
nav: Providers
network: true
overview: 'Coinbase OnchainKit is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Onchain, Web3, React, SDK, and Base.


  Coinbase OnchainKit''s developer surface includes documentation, GitHub presence, and 15 more developer resources.'
plans:
- name: Coinbase OnchainKit Plans Pricing
  plan_count: 1
  slug: coinbase-onchain-kit-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Coinbase OnchainKit Rate Limits
  slug: coinbase-onchain-kit-rate-limits
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 15.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 78.6
    operational_transparency: 23.8
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coinbase-onchain-kit/coinbase-onchain-kit-2026-06-20T174729.png
security:
- kind: domain-security
  name: Coinbase OnchainKit Domain Security
  slug: coinbase-onchain-kit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: coinbase-onchain-kit
tags:
- Onchain
- Web3
- React
- SDK
- Base
- Smart Wallet
- Frames
- Mini Apps
website: https://www.base.org/builders/onchainkit
---
