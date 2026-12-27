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
api_count: 5
apis:
- description: Read-only JSON endpoints for the RuneScape (RS3) Grand Exchange item database - item detail (price, trend, 30/90/180-day movement), category listings, and daily price-history graphs. Unauthenticated G
  name: RuneScape Grand Exchange API
  slug: runescape-grand-exchange-api
- description: Read-only JSON endpoints for the Old School RuneScape (OSRS) Grand Exchange item database - item detail, category listings, and price-history graphs. Unauthenticated GET.
  name: Old School RuneScape Grand Exchange API
  slug: old-school-runescape-grand-exchange-api
- description: Player skill and activity rankings for RuneScape (RS3). The index_lite endpoint returns rank, level, and experience per skill as CSV; unauthenticated GET keyed by player display name.
  name: RuneScape Hiscores API
  slug: runescape-hiscores-api
- description: Player skill and activity rankings for Old School RuneScape (OSRS). The index_lite endpoint returns rank, level, and experience per skill as CSV; unauthenticated GET keyed by player display name.
  name: Old School RuneScape Hiscores API
  slug: old-school-runescape-hiscores-api
- description: Public player-profile service for RuneScape (RS3), exposing summary statistics, skill levels, quest progress, and recent activity for accounts that have opted their profile public. Returns JSON; unaut
  name: RuneMetrics Profile API
  slug: runemetrics-profile-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.jagex.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://secure.runescape.com/m=itemdb_rs/
- group: docs
  title: ''
  type: Documentation
  url: https://runescape.wiki/w/Application_programming_interface
- group: company
  title: ''
  type: Blog
  url: https://www.jagex.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.jagex.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.jagex.com/docs/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.jagex.com/docs/policies/privacy
- group: auth
  href: https://artifacts.apis.io/jagex/well-known/jagex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jagex-security.txt
- group: agent
  href: https://artifacts.apis.io/jagex/well-known/jagex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jagex-well-known.yml
- group: auth
  href: https://artifacts.apis.io/jagex/security/jagex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jagex-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.jagex.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/jagex/security/jagex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jagex-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/jagex/llms/jagex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jagex-llms.txt
- group: other
  href: https://artifacts.apis.io/jagex/privacy/jagex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jagex-privacy-policy.yml
created: '2026-07-17'
description: 'Jagex is a British video game developer and publisher headquartered in Cambridge, England, best known as the studio behind RuneScape and Old School RuneScape - persistent, community-shaped online worlds that have run for over two decades. Beyond the games, Jagex operates a set of public, read-only RuneScape web-data APIs: the Grand Exchange item price and catalogue endpoints (for both RuneScape and Old School RuneScape), the RuneScape and Old School RuneScape Hiscores, and the RuneMetrics player-profile service. These unauthenticated JSON and CSV endpoints power a large third-party ecosystem of price trackers, fan sites, clan tools, and community applications. Jagex was surfaced as a portfolio company of Insight Partners.'
image: https://framerusercontent.com/images/9PUahve9ur24noPS9vqowNzFwU.jpg
layout: provider
modified: '2026-07-19'
name: Jagex
nav: Providers
network: true
overview: 'Jagex is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Games, RuneScape, and MMORPG.


  Jagex''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 15.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 78.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jagex/jagex-2026-07-25T223038.png
security:
- kind: domain-security
  name: Jagex Domain Security
  slug: jagex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jagex Vulnerability Disclosure
  slug: jagex-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jagex
tags:
- Company
- Gaming
- Games
- RuneScape
- MMORPG
- Video Games
- Game Data
- Grand Exchange
- Hiscores
- Player Data
website: https://www.jagex.com/
---
