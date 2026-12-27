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
api_count: 1
apis:
- description: ReadyGamer is a joint venture between Sovrun and Virtuals that enables AI-powered, autonomous decision-making for in-game NPCs through the GAME framework. The HTTP API accepts POST chat requests per g
  name: ReadyGamer API
  slug: readygamer-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.sovrun.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sovrun.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sovrun.org/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sovrun.org/build-with-sovrun/readygamer/readygamer-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sovrun.org/build-with-sovrun/chain-tactics/getting-started-guides
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.sovrun.org/build-with-sovrun/chain-tactics/chain-tactics-development-roadmap
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@sovrun
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/Sovrun
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sovrun
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sovrun.org/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sovrun.org/privacy-policy
- group: other
  title: ''
  type: Whitepaper
  url: https://litepaper.sovrun.org
- group: auth
  href: https://artifacts.apis.io/breederdao/authentication/breederdao-authentication.yml
  title: ''
  type: Authentication
  url: authentication/breederdao-authentication.yml
- group: agent
  href: https://artifacts.apis.io/breederdao/llms/breederdao-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/breederdao-llms.txt
- group: auth
  href: https://artifacts.apis.io/breederdao/security/breederdao-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breederdao-domain-security.yml
- group: other
  href: https://artifacts.apis.io/breederdao/privacy/breederdao-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/breederdao-privacy-policy.yml
created: '2026-07-17'
description: BreederDAO (rebranded as Sovrun) is a Web3 gaming infrastructure company that began as a factory for high-volume, in-game NFT assets — breeding and crafting digital items for blockchain games and gaming guilds — and has since evolved into a platform for fully on-chain games and Autonomous Worlds. Its developer surface today centers on the Sovrun SDK (traditional game-dev tooling stitched to on-chain game and Autonomous World generators), the Chain Tactics moddable game, the $SOVRN token running on EVM chains (Ethereum, Base, and a Hyperliquid-based Sovrun L2), and the ReadyGamer API — a joint venture with Virtuals that exposes an HTTP endpoint for AI-agent NPC chat inside games such as Roblox. Backed by a16z.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/breederdao.png
layout: provider
modified: '2026-07-18'
name: BreederDAO
nav: Providers
network: true
overview: 'BreederDAO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Blockchain, Gaming, and NFT.


  BreederDAO''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.99
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 24.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/breederdao/breederdao-2026-07-25T203744.png
security:
- kind: authentication
  name: BreederDAO Authentication
  slug: breederdao-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BreederDAO Domain Security
  slug: breederdao-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: breederdao
tags:
- Company
- Web3
- Blockchain
- Gaming
- NFT
- Autonomous Worlds
- AI Agents
- Developer Tools
website: https://www.sovrun.org/
---
