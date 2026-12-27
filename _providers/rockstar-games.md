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
- description: Public OpenID Connect / OAuth 2.0 identity provider operated by Rockstar Games at signin.rockstargames.com. Backs authentication for the Rockstar Games website, Rockstar Games Launcher, Social Club, R
  name: Rockstar Games Sign-In (OpenID Connect)
  slug: signin-oidc
- description: Rockstar's online authentication and player-services backbone originally launched in 2008 to back GTA IV and later every major Rockstar title. Provides player accounts, friends, Crews, multiplayer mat
  name: Rockstar Games Social Club
  slug: social-club
- description: Rockstar's first-party PC storefront and game launcher, distributing Grand Theft Auto V, Red Dead Redemption 2, L.A. Noire, Bully, Max Payne 3, the GTA and Midnight Club catalog, and Rockstar-publishe
  name: Rockstar Games Launcher
  slug: launcher
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/rockstar-games/security/rockstar-games-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rockstar-games-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rockstar-games/security/rockstar-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rockstar-games-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rockstargames.com
- group: company
  title: ''
  type: Newswire
  url: https://www.rockstargames.com/newswire
- group: operate
  title: ''
  type: Support
  url: https://support.rockstargames.com/
- group: auth
  title: ''
  type: Authentication
  url: https://signin.rockstargames.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.take2games.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rockstar-games
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rockstar-games
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rockstargames.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rockstargames.com/privacy
- group: other
  title: ''
  type: ProductPage
  url: https://www.rockstargames.com/gta-online
- group: other
  title: ''
  type: ProductPage
  url: https://www.rockstargames.com/reddeadonline
- group: other
  title: ''
  type: ProductPage
  url: https://www.rockstargames.com/VI
- group: commercial
  href: https://artifacts.apis.io/rockstar-games/terms/rockstar-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rockstar-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rockstar-games/privacy/rockstar-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rockstar-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rockstar-games/eligibility/rockstar-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rockstar-games-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rockstar-games/ai-preferences/rockstar-games-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rockstar-games-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rockstar-games/data-license/rockstar-games-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rockstar-games-data-license.yml
created: '2026-05-23'
description: 'Rockstar Games is an American video game publisher headquartered in New York City and a wholly-owned subsidiary of Take-Two Interactive Software (NASDAQ: TTWO). Best known for the Grand Theft Auto and Red Dead Redemption franchises, Rockstar operates online services for GTA Online and Red Dead Online, the Rockstar Games Launcher PC client, and the legacy Rockstar Games Social Club identity / authentication platform. Rockstar does not publish a public developer portal; its HTTP API surface is internal and consumed only by first-party clients (game executables, the Rockstar Games Launcher, and Rockstar''s mobile companion apps). The most visible public-facing API is its OpenID Connect / OAuth 2.0 identity provider at signin.rockstargames.com, which exposes standard /connect/authorize, /connect/Token, /connect/introspect, and /.well-known/jwks endpoints. Grand Theft Auto VI is scheduled to launch on November 19, 2026 for PlayStation 5 and Xbox Series X/S and will include a "significant
  online mode" succeeding GTA Online.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rockstar-games.png
layout: provider
modified: '2026-07-25'
name: Rockstar Games
nav: Providers
network: true
overview: 'Rockstar Games is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Entertainment, Video Games, Grand Theft Auto, and Red Dead Redemption.


  Rockstar Games'' developer surface includes support, authentication, and 17 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 17.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.38
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.4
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
screenshot: https://apis.io/screenshots/rockstar-games/rockstar-games-2026-06-20T193200.png
security:
- kind: domain-security
  name: Rockstar Games Domain Security
  slug: rockstar-games-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rockstar Games Vulnerability Disclosure
  slug: rockstar-games-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: rockstar-games
tags:
- Gaming
- Entertainment
- Video Games
- Grand Theft Auto
- Red Dead Redemption
- Identity
- OAuth
- Authentication
website: https://www.rockstargames.com
---
