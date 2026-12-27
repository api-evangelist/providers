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
- description: Game.tv provides a developer portal for integrating tournament features, leaderboards, rewards and other esports functionalities into games.
  name: Game.tv API
  slug: gametv-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/game-tv/conformance/game-tv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/game-tv-conformance.yml
- group: other
  href: https://artifacts.apis.io/game-tv/hosts/game-tv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/game-tv-hosts.yml
- group: other
  href: https://artifacts.apis.io/game-tv/vendors/game-tv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/game-tv-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.game.tv/team
- group: auth
  href: https://artifacts.apis.io/game-tv/security/game-tv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/game-tv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.game.tv/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.game.tv/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.game.tv/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.game.tv/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.game.tv/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.game.tv/contact
- group: company
  title: ''
  type: Blog
  url: https://www.game.tv/news
coverage:
  checked: '2026-12-02'
  detail: Developer portal provides HTML docs but no OpenAPI/GraphQL/AsyncAPI spec is publicly accessible.
  evidence:
  - status: 200
    url: https://www.game.tv/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Game.tv is a platform that enables gamers and creators to build and monetize gaming content, host esports tournaments, and engage with fans. It offers tools for live streaming, tournament organization, sponsorship opportunities, and a marketplace where creators can sell digital goods and experiences. By integrating with popular games and providing a suite of developer APIs, Game.tv helps partners embed tournament features and community tools directly into their games, fostering interactive and revenue-generating experiences for players worldwide.
image: https://cdn.game.tv/images/gametv-share.jpg
layout: provider
modified: '2026-12-02'
name: Game.tv
nav: Providers
network: true
overview: 'Game.tv is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Esports, Content Creation, Monetization, and Platform.


  Game.tv''s developer surface includes documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 16.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/game-tv/game-tv-2026-12-08T211326.png
security:
- kind: domain-security
  name: Game.tv Domain Security
  slug: game-tv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: game-tv
tags:
- Gaming
- Esports
- Content Creation
- Monetization
- Platform
website: https://www.game.tv/
---
