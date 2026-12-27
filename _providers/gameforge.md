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
api_count: 1
apis:
- description: Read-only public game-data feeds for OGame, served per game server. Returns highscore rankings, player and alliance rosters, universe/planet layouts, localization tables, and server metadata as XML (a
  name: OGame Public API
  slug: ogame-public-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://gameforge.com/blog/
- group: company
  title: ''
  type: Website
  url: https://gameforge.com/en-US/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://corporate.gameforge.com/
- group: operate
  title: ''
  type: Support
  url: https://support.gameforge.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agbserver.gameforge.com/enGB-Switch-GF-Portal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agbserver.gameforge.com/enGB-Privacy-GF-Portal.html
- group: start
  title: ''
  type: SignUp
  url: https://gameforge.com/en-US/
- group: agent
  href: https://artifacts.apis.io/gameforge/well-known/gameforge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gameforge-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gameforge/well-known/gameforge-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gameforge-security.txt
- group: agent
  href: https://artifacts.apis.io/gameforge/llms/gameforge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gameforge-llms.txt
- group: auth
  href: https://artifacts.apis.io/gameforge/security/gameforge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gameforge-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gameforge/security/gameforge-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gameforge-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://security.gameforge.com/en
created: '2026-07-17'
description: Gameforge AG is a German publisher of free-to-play online and browser games, headquartered in Karlsruhe, Germany. Its catalog includes long-running titles such as OGame, Ikariam, Metin2, AION, NosTale, and other strategy and MMO games played across dozens of localized game servers. Gameforge's flagship title OGame exposes a public read-only game-data API that returns highscores, player and alliance rosters, universe/planet layouts, and per-server metadata as XML feeds (with an opt-in JSON representation), plus a separate access-controlled API that approved third-party tool developers can request for combat and report data. Gameforge also runs a coordinated vulnerability disclosure program through Bugcrowd. This profile was surfaced as a portfolio company of Accel and enriched by the API Evangelist pipeline.
image: https://gameforge.com/.resources/portal/images/logos/gameforge-logo.svg
layout: provider
modified: '2026-10-06'
name: Gameforge
nav: Providers
network: true
overview: 'Gameforge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Gaming, Games, and Online Games.


  Gameforge''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.92
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gameforge/gameforge-2026-07-25T215416.png
security:
- kind: domain-security
  name: Gameforge Domain Security
  slug: gameforge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gameforge Vulnerability Disclosure
  slug: gameforge-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: gameforge
tags:
- Company
- Consumer
- Gaming
- Games
- Online Games
- Browser Games
- Free-to-Play
- Publishers
- Entertainment
website: https://gameforge.com/en-US/
---
