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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://lootex.io/blog
- group: company
  title: ''
  type: Website
  url: https://lootex.io
- group: docs
  title: ''
  type: Documentation
  url: https://lootex.gitbook.io/docs
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/8319383/TVK5bfvB
- group: company
  title: ''
  type: Blog
  url: https://blog.lootex.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lootex-io
- group: operate
  title: ''
  type: Support
  url: mailto:partnership@lootex.io
- group: auth
  href: https://artifacts.apis.io/lootex/authentication/lootex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lootex-authentication.yml
- group: design
  href: https://artifacts.apis.io/lootex/lifecycle/lootex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lootex-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lootex/lifecycle/lootex-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lootex-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/lootex/security/lootex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lootex-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lootex/llms/lootex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lootex-llms.txt
created: '2026-07-17'
description: Lootex is a Web3 infrastructure and AI application development company with eight years in the blockchain space, backed by 500 Global. It built a multi-chain NFT marketplace (Seaport protocol with aggregator support), the Lootex Studio minting tool, the Biru social platform, and Lootex Plus (an API and SDK offering to mint, trade, and integrate NFTs into apps and games). Its core marketplace infrastructure — a NestJS backend and Next.js frontend with blockchain event indexing and Web3 wallet authentication — is published as open source under Apache-2.0. Lootex is now sunsetting its consumer products (marketplace, Studio, and Biru wind down on 2026-04-04; assets stay in users' own non-custodial wallets) and pivoting to full-stack AI/Web3 development partnerships and open-source contributions.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lootex.png
layout: provider
modified: '2026-10-06'
name: Lootex
nav: Providers
network: true
overview: 'Lootex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, NFT, Marketplace, Web3, and Blockchain.


  Lootex''s developer surface includes engineering blog, documentation, support, authentication, and 8 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lootex/lootex-2026-07-25T225532.png
security:
- kind: authentication
  name: Lootex Authentication
  slug: lootex-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Lootex Domain Security
  slug: lootex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lootex
tags:
- Company
- NFT
- Marketplace
- Web3
- Blockchain
- Digital Assets
- Minting
website: https://lootex.io
---
