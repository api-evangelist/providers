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
api_count: 0
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Lithium-Finance/lithium-smart-contracts/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Lithium-Finance/lithium-smart-contracts/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://lith.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://lith.finance/docs-sub/index
- group: start
  title: ''
  type: GettingStarted
  url: https://lith.finance/docs-sub/overview/how-it-works
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lithium-Finance
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Lithium-Finance/lithium-smart-contracts
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/lithiumfinanceofficial
- group: operate
  title: ''
  type: Community
  url: https://lith.finance/forum-sub/index
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/lithiumfinance
- group: other
  title: ''
  type: Telegram
  url: https://t.me/lithiumfinanceofficial
- group: other
  title: ''
  type: Governance
  url: https://snapshot.org/#/lithfinance.eth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lith-finance.notion.site/Lithium-Finance-Terms-of-Service-c77aa2f729f74045b7871c4326c63e68
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lith-finance.notion.site/Lithium-Finance-Privacy-Policy-57cc4ab92c4c4eca83fc794c3f66e491
- group: auth
  title: ''
  type: Security
  url: https://lith.finance/docs-sub/guides/bug-bounty
- group: auth
  href: https://artifacts.apis.io/lith/security/lith-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lith-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lith/security/lith-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lith-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lith/well-known/lith-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lith-well-known.yml
- group: design
  href: https://artifacts.apis.io/lith/conformance/lith-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lith-conformance.yml
- group: design
  href: https://artifacts.apis.io/lith/lifecycle/lith-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lith-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/lith/packages/lith-packages.yml
  title: ''
  type: Packages
  url: packages/lith-packages.yml
- group: agent
  href: https://artifacts.apis.io/lith/llms/lith-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lith-llms.txt
created: '2026-07-17'
description: 'Lithium Finance is a decentralized asset-pricing protocol that combines machine learning with collective intelligence to value illiquid assets, with an initial focus on NFTs. Quantitative models analyze historical trading data to produce a base valuation and to flag cases where machine learning struggles — such as rare NFTs with little trading history — and the protocol then incentivizes a community of Price Experts to submit pricing estimates through on-chain Pricing Quests. Two ecosystem roles drive the network: Price Seekers (data consumers such as projects, lenders, issuers and analysts) fund prize pools to post asset-pricing enquiries, and Price Experts (brokers, traders and market participants) answer them for bounties. The economy runs on the LITH token plus non-transferable Reputation Points, and the protocol is governed by the Lithium DAO via Snapshot. The public surface is a set of Solidity Enquiry Pool, Reputation and LITH token contracts rather than a hosted web
  API.'
image: https://lith.finance/static/images/lithium-finance-socials-banner.png
layout: provider
modified: '2026-07-19'
name: Lithium Finance
nav: Providers
network: true
overview: 'Lithium Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Oracle, and NFT.


  Lithium Finance''s developer surface includes documentation, getting-started guide, support, and 19 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: base
      contribution: -1.47
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 14.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 14.3
  open_source:
    applies: true
    score: 0.0
  previous_composite: 13.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lith/lith-2026-07-25T225332.png
security:
- kind: domain-security
  name: Lithium Finance Domain Security
  slug: lith-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Lithium Finance Vulnerability Disclosure
  slug: lith-vulnerability-disclosure
  summary_line: Hackerone
slug: lith
tags:
- Company
- Cryptocurrency
- DeFi
- Oracle
- NFT
- Asset Valuation
- Smart Contracts
- Machine Learning
- DAO
- Blockchain
website: https://lith.finance/
---
