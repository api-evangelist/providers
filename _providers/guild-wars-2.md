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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Guild Wars 2 is a massively multiplayer online role‑playing game (MMORPG) set in the fantasy world of Tyria. The public API provides access to game data such as achievements, items, maps, guild inform
  name: Guild Wars 2
  slug: guild-wars-2
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/guild-wars-2/vendors/guild-wars-2-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/guild-wars-2-vendors.yml
- group: operate
  href: https://artifacts.apis.io/guild-wars-2/changelog/guild-wars-2-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/guild-wars-2-changelog.yml
- group: auth
  href: https://artifacts.apis.io/guild-wars-2/security/guild-wars-2-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/guild-wars-2-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/guild-wars-2/well-known/guild-wars-2-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guild-wars-2-well-known.yml
- group: other
  href: https://artifacts.apis.io/guild-wars-2/hosts/guild-wars-2-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/guild-wars-2-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.guildwars2.com/hc/en-us
- group: start
  title: ''
  type: GettingStarted
  url: https://help.guildwars2.com/hc/en-us/sections/200307208-Getting-Started
- group: docs
  title: ''
  type: Documentation
  url: https://help.guildwars2.com/
- group: auth
  href: https://artifacts.apis.io/guild-wars-2/security/guild-wars-2-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/guild-wars-2-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guild-wars-2/security/guild-wars-2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guild-wars-2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wiki.guildwars2.com/wiki/API:Main
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://www.guildwars2.com/en/feed/
coverage:
  checked: '2026-12-22'
  detail: The API documentation on the wiki provides HTML pages but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract files.
  evidence:
  - status: 404
    url: https://api.guildwars2.com/openapi.json
  - status: 404
    url: https://api.guildwars2.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Guild Wars 2 is a massively multiplayer online role‑playing game (MMORPG) set in the fantasy world of Tyria. The public API provides access to game data such as achievements, items, maps, guild information, and player‑owned content. It enables developers to build tools, dashboards, and community applications that enhance the player experience while respecting the game's terms of use.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/guild-wars-2.png
layout: provider
modified: '2026-05-28'
name: Guild Wars 2
nav: Providers
network: true
overview: 'Guild Wars 2 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Public APIs, Gaming, Video Games, and MMORPG.


  Guild Wars 2''s developer surface includes changelog, support, getting-started guide, documentation, engineering blog, and 8 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.23
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 23.8
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guild-wars-2/guild-wars-2-2026-07-25T220433.png
security:
- kind: domain-security
  name: Guild Wars 2 Domain Security
  slug: guild-wars-2-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Guild Wars 2 Vulnerability Disclosure
  slug: guild-wars-2-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: guild-wars-2
tags:
- Public APIs
- Gaming
- Video Games
- MMORPG
website: https://wiki.guildwars2.com/wiki/API:Main
---
