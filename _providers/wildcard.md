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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/wildcard/security/wildcard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wildcard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wildcardgame.com
- group: company
  title: ''
  type: Blog
  url: https://www.wildcardgame.com/news
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/QZRgv9M2UZ
- group: start
  title: ''
  type: SignUp
  url: https://www.wildcardgame.com/playtesting
created: '2026-07-17'
description: 'Wildcard is a PvP collectible-card-based MOBA (multiplayer online battle arena) developed by Playful Studios and currently in Early Access on Steam. Players pick Champions, assemble decks of Summon creature cards, and compete in real-time strategic arena battles where deck-building matters as much as mechanical skill. The game ships collectible cosmetics (Wildpass, Flair, Wildfile) with a web3 angle — the Wildpass is a Polygon NFT collection tradeable on Magic Eden — and is backed as a portfolio company of the crypto venture firm Paradigm. Its backend gaming services are built on Beamable and Unreal Engine. No first-party public developer API, SDK, or documentation portal is published; this profile is a company/lead record in the API Evangelist network. Sector: gaming.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wildcard.png
layout: provider
modified: '2026-07-21'
name: Wildcard
nav: Providers
network: true
overview: 'Wildcard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, MOBA, Card Game, and Web3.


  Wildcard''s developer surface includes engineering blog, support, signup flow, and 2 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.24
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wildcard/wildcard-2026-09-02T170808.png
security:
- kind: domain-security
  name: Wildcard Domain Security
  slug: wildcard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wildcard
tags:
- Company
- Gaming
- MOBA
- Card Game
- Web3
- NFT
- Polygon
- Playful Studios
website: https://www.wildcardgame.com
---
