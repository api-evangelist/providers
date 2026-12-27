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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: gRPC/Protobuf API of the Mythical Platform (Saga SDK) for issuing, transferring, and burning game items and currencies, managing item/currency types and minting, creating marketplace listings and offe
  name: Mythical Saga Platform API
  slug: mythical-saga-platform-api
artifact_total: 5
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/MythicalGames/saga-sdk-proto/issues
- group: company
  title: ''
  type: Website
  url: https://mythicalgames.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/MythicalGames
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MythicalGames
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/MythicalGames/saga-sdk-proto
- group: other
  href: https://artifacts.apis.io/mythical-games/grpc/saga/
  title: ''
  type: Protobuf
  url: grpc/saga/
- group: build
  href: https://artifacts.apis.io/mythical-games/packages/mythical-games-packages.yml
  title: ''
  type: Packages
  url: packages/mythical-games-packages.yml
- group: build
  href: https://artifacts.apis.io/mythical-games/packages/mythical-games-packages.yml
  title: ''
  type: SDKs
  url: packages/mythical-games-packages.yml
- group: agent
  href: https://artifacts.apis.io/mythical-games/mcp/mythical-games-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mythical-games-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mythical-games/authentication/mythical-games-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mythical-games-authentication.yml
- group: design
  href: https://artifacts.apis.io/mythical-games/errors/mythical-games-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mythical-games-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mythical-games/conventions/mythical-games-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mythical-games-conventions.yml
- group: design
  href: https://artifacts.apis.io/mythical-games/data-model/mythical-games-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mythical-games-data-model.yml
- group: design
  href: https://artifacts.apis.io/mythical-games/conformance/mythical-games-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mythical-games-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mythical-games/security/mythical-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mythical-games-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mythical-games/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mythical-games/llms/mythical-games-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mythical-games-llms.txt
- group: design
  href: https://artifacts.apis.io/mythical-games/lifecycle/mythical-games-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mythical-games-lifecycle.yml
- group: other
  title: ''
  type: Marketplace
  url: https://mythical.market/
- group: company
  title: ''
  type: Blog
  url: https://mythicalgames.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mythicalgames.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mythicalgames.com/privacy
- group: other
  title: ''
  type: Blockchain
  url: https://mythos.foundation
- group: commercial
  href: https://artifacts.apis.io/mythical-games/terms/mythical-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mythical-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mythical-games/privacy/mythical-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mythical-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mythical-games/eligibility/mythical-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mythical-games-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mythical-games/ai-preferences/mythical-games-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mythical-games-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mythical-games/data-license/mythical-games-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mythical-games-data-license.yml
created: '2026-07-17'
description: 'Mythical Games is a Web3 game-technology studio and platform company (an a16z portfolio company) that builds games with player-owned digital items and a secondary marketplace economy. Its business has two sides: consumer game titles (FIFA Rivals, Pudgy Party, Blankos) and the Mythical Platform, a B2B toolkit that lets any game add a secondary economy of tradeable items and currencies. The platform is exposed to integrating studios primarily through gRPC/Protobuf SDKs — the Saga SDK and the earlier IVI SDK — published for Java, C++, and Python, rather than a public REST/OpenAPI surface. The Saga gRPC API covers items, item types, currencies, currency types, listings, offers, player wallets, reservations, an NFT bridge, and metadata, with cursor-based queries and a server-streaming status channel for confirming asynchronous writes. Assets settle on the Mythos chain, a Polkadot/Substrate gaming parachain (MYTH token) whose node software is open source.'
image: https://mythicalgames.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Mythical Games
nav: Providers
network: true
overview: 'Mythical Games is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Web3, Blockchain, and Digital Assets.


  Mythical Games'' developer surface includes authentication, engineering blog, and 26 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 28.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.04
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 30.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 29.0
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mythical-games/mythical-games-2026-08-07T184545.png
security:
- kind: authentication
  name: Mythical Games Authentication
  slug: mythical-games-authentication
  summary_line: sdk-credential · 1 scheme
- kind: domain-security
  name: Mythical Games Domain Security
  slug: mythical-games-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Issue and transfer a game item (Saga)
  slug: mythical-games-issue-and-transfer-item
  url: https://artifacts.apis.io/mythical-games/skills/mythical-games-issue-and-transfer-item.md
- name: List an item and complete a sale (Saga marketplace)
  slug: mythical-games-list-and-sell
  url: https://artifacts.apis.io/mythical-games/skills/mythical-games-list-and-sell.md
slug: mythical-games
tags:
- Company
- Gaming
- Web3
- Blockchain
- Digital Assets
- NFT
- Marketplace
- gRPC
- SDK
- Game Platform
website: https://mythicalgames.com/
---
