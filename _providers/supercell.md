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
api_count: 3
apis:
- description: Read-only access to Clash of Clans game data — clan search, global and local leaderboards, clan and player profiles, leagues, war logs, capital raid seasons and the Gold Pass season. Authenticated wit
  name: Clash of Clans API
  slug: clash-of-clans-api
- description: Read-only access to Clash Royale game data — clan search, player and clan profiles, cards, tournaments, challenges, global tournaments and locations/leaderboards. Authenticated with a JWT bearer API t
  name: Clash Royale API
  slug: clash-royale-api
- description: 'Read-only access to Brawl Stars game data — player and club profiles, club members, rankings/leaderboards, brawlers, gadgets/star-powers and rotating events. Authenticated with a JWT bearer API token '
  name: Brawl Stars API
  slug: brawl-stars-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://supercell.com/en/news/
- group: auth
  href: https://artifacts.apis.io/supercell/security/supercell-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/supercell-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://supercell.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/supercell/security/supercell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supercell-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/supercell/authentication/supercell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supercell-authentication.yml
- group: agent
  href: https://artifacts.apis.io/supercell/well-known/supercell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supercell-well-known.yml
- group: agent
  href: https://artifacts.apis.io/supercell/llms/supercell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supercell-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.supercell.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.clashofclans.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supercell.com/en/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supercell.com/en/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://support.supercell.com/
- group: auth
  title: ''
  type: SecurityTxt
  url: https://supercell.com/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/supercell/terms/supercell-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/supercell-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/supercell/privacy/supercell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supercell-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/supercell/eligibility/supercell-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/supercell-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/supercell/ai-preferences/supercell-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/supercell-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/supercell/data-license/supercell-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/supercell-data-license.yml
created: '2026-07-17'
description: Supercell is the Finnish mobile game developer behind Clash of Clans, Clash Royale, Brawl Stars, Hay Day, Boom Beach and Squad Busters. Supercell operates three official public game APIs — the Clash of Clans API, the Clash Royale API and the Brawl Stars API — that expose read-only game data including clan search, global and local leaderboards, player and clan profiles, leagues, cards, brawlers, rankings and live events. Access is authenticated with a JWT bearer API token created in each game's developer portal and locked to a set of whitelisted IP addresses. Added to the API Evangelist network from a VC-portfolio lead and enriched with verified developer-surface artifacts.
image: https://cdn.supercell.com/gameapi/website/og_coc_share_img.jpg
layout: provider
modified: '2026-10-06'
name: Supercell
nav: Providers
network: true
overview: 'Supercell is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Gaming, Mobile Games, and Video Games.


  Supercell''s developer surface includes engineering blog, authentication, support, and 15 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 18.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.41
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 89.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 20.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supercell/supercell-2026-09-02T161217.png
security:
- kind: authentication
  name: Supercell Authentication
  slug: supercell-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Supercell Domain Security
  slug: supercell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Supercell Vulnerability Disclosure
  slug: supercell-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: supercell
tags:
- Company
- Consumer
- Gaming
- Mobile Games
- Video Games
- Game Data
- Developer API
- Leaderboards
- Esports
website: https://www.supercell.com
---
