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
  href: https://artifacts.apis.io/startplayinggames/well-known/startplayinggames-intercom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/startplayinggames-intercom-security.txt
- group: agent
  href: https://artifacts.apis.io/startplayinggames/llms/startplayinggames-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/startplayinggames-llms.txt
- group: agent
  href: https://artifacts.apis.io/startplayinggames/well-known/startplayinggames-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/startplayinggames-well-known.yml
- group: other
  href: https://artifacts.apis.io/startplayinggames/hosts/startplayinggames-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/startplayinggames-hosts.yml
- group: other
  href: https://artifacts.apis.io/startplayinggames/vendors/startplayinggames-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/startplayinggames-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://startplaying.games/
- group: auth
  href: https://artifacts.apis.io/startplayinggames/security/startplayinggames-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/startplayinggames-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://startplaying.games/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://intercom.help/startplaying
- group: operate
  title: ''
  type: Contact
  url: https://startplaying.games/blog/contact-startplaying
- group: commercial
  title: ''
  type: TermsOfService
  url: https://startplaying.games/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://startplaying.games/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/startplaying
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/startplaying-games/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://startplaying.games/legal/startplaying-privacy-policy.pdf
coverage:
  checked: '2026-12-23'
  detail: StartPlaying runs a Next.js consumer marketplace for paid TTRPG sessions with no developer portal, API docs or published contract; its llms.txt, sitemap and footer name no API, /developers returns 404, and the only machine surfaces are an undocumented internal /api/graphql and a public CSV merchant product feed.
  evidence:
  - status: 200
    url: https://startplaying.games/
  - status: 200
    url: https://startplaying.games/llms.txt
  - status: 404
    url: https://startplaying.games/developers
  - status: 200
    url: https://startplaying.games/api/product-feed
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: StartPlaying (StartPlaying.Games) is an online marketplace for tabletop roleplaying games, where players find, book and pay for sessions of Dungeons & Dragons, Pathfinder, Call of Cthulhu and other systems run by professional Game Masters on virtual tabletops or in person. The platform handles scheduling, payments and reviews for GMs, sells gift cards, offers team-building games, and runs Young Heroes, a kids games service. It is backed by Y Combinator. It publishes no public developer API or documentation; its site is a Next.js application backed by an internal GraphQL endpoint.
layout: provider
modified: '2026-12-23'
name: StartPlaying
nav: Providers
network: true
overview: 'StartPlaying is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tabletop RPG, Team Building, Corporate Events, Virtual Tabletop, and Games.


  StartPlaying''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 12.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 62.5
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StartPlaying Domain Security
  slug: startplayinggames-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: startplayinggames
tags:
- Tabletop RPG
- Team Building
- Corporate Events
- Virtual Tabletop
- Games
- Marketplace
- Y Combinator
website: https://startplaying.games/
---
