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
  href: https://artifacts.apis.io/parallel-universe/security/parallel-universe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parallel-universe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parallel.life/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.echelon.io/
- group: company
  title: ''
  type: Blog
  url: https://parallel.life/blog
- group: operate
  title: ''
  type: Support
  url: https://parallel.life/faq
- group: docs
  title: ''
  type: GameManual
  url: https://parallel.life/game-manual
- group: start
  title: ''
  type: SignUp
  url: https://parallel.life/signup
- group: start
  title: ''
  type: Login
  url: https://parallel.life/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parallel.life/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parallel.life/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ParallelTCG
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/paralleltcg
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ParallelTCG
- group: commercial
  href: https://artifacts.apis.io/parallel-universe/terms/parallel-universe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parallel-universe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parallel-universe/privacy/parallel-universe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parallel-universe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parallel-universe/eligibility/parallel-universe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/parallel-universe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/parallel-universe/ai-preferences/parallel-universe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/parallel-universe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/parallel-universe/data-license/parallel-universe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parallel-universe-data-license.yml
created: '2026-07-17'
description: Parallel Universe Inc. (Parallel Studios) is the Toronto-based game studio behind Parallel, a free-to-play sci-fi trading card game, and the broader Parallel Universe franchise that includes Colony, an AI agent simulation game, and Sanctuary, a third-person extraction shooter. The studio anchors the Echelon Prime web3 gaming ecosystem, where players truly own their cards and in-game items as blockchain assets and the PRIME token powers governance and rewards. Backed by a16z (Andreessen Horowitz) and Paradigm, Parallel is a consumer game franchise distributed via the web, Epic Games, Steam, the Apple App Store, and Google Play. It publishes no public developer / REST API surface today; this profile captures the studio's public web, community, and legal properties as harvested by the API Evangelist enrichment pipeline.
image: https://storage.googleapis.com/prod-assets-parallel-life/images/art/misc/heroes-of-parallel.png
layout: provider
modified: '2026-07-20'
name: Parallel Universe
nav: Providers
network: true
overview: 'Parallel Universe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Web3, Trading Card Game, and Blockchain.


  Parallel Universe''s developer surface includes documentation, engineering blog, support, signup flow, YouTube channel, and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parallel-universe/parallel-universe-2026-08-07T191423.png
security:
- kind: domain-security
  name: Parallel Universe Domain Security
  slug: parallel-universe-domain-security
  summary_line: TLSv1.3
slug: parallel-universe
tags:
- Company
- Gaming
- Web3
- Trading Card Game
- Blockchain
- NFT
- Entertainment
- Consumer
website: https://parallel.life/
---
