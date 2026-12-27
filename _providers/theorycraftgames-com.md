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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://www.theorycraftgames.com/security-reporting-guidelines
- group: auth
  href: https://artifacts.apis.io/theorycraftgames-com/well-known/theorycraftgames-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theorycraftgames-com-security.txt
- group: agent
  href: https://artifacts.apis.io/theorycraftgames-com/well-known/theorycraftgames-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theorycraftgames-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theorycraftgames-com/hosts/theorycraftgames-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/theorycraftgames-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theorycraftgames-com/vendors/theorycraftgames-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/theorycraftgames-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/theorycraftgames-com/security/theorycraftgames-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/theorycraftgames-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/theorycraftgames-com/security/theorycraftgames-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theorycraftgames-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theorycraftgames.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theorycraftgames.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.theorycraftgames.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.theorycraftgames.com/team
- group: company
  title: ''
  type: Careers
  url: https://www.theorycraftgames.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/theorycraft-games/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@theorycraftgames
- group: other
  title: ''
  type: X
  url: https://x.com/theorycraft_inc
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/theorycraftgames/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.theorycraftgames.com/privacy
coverage:
  checked: '2026-12-24'
  detail: Theorycraft Games' Squarespace site (www.theorycraftgames.com) presents only the studio, SUPERVIVE, team, careers, press and privacy pages; api.theorycraftgames.com does not resolve, no llms.txt, OpenAPI, MCP or agent card was found, and it has no public GitHub organization.
  evidence:
  - status: 200
    url: https://www.theorycraftgames.com/
  - status: 0
    url: https://api.theorycraftgames.com/
  - status: 404
    url: https://www.theorycraftgames.com/llms.txt
  - status: 200
    url: https://www.theorycraftgames.com/privacy
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Theorycraft Games is an independent video game studio in Santa Monica, California, founded in 2020 by veterans of Blizzard, Riot and Bungie and backed by NEA. Its first game, SUPERVIVE, released in 2024 and grew from a Discord playtesting community to a global player base; the studio is now working on its next game. It publishes games for players and offers no public API, SDK or developer program.
image: http://static1.squarespace.com/static/646e5f891ff4046ef1470852/t/649f1713bfe0ad7115cf49fb/1688147731566/TC_Spark_SEO.png?format=1500w
layout: provider
modified: '2026-12-24'
name: Theorycraft Games
nav: Providers
network: true
overview: 'Theorycraft Games is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Games, Player Community, Steam, Video Games, and Game Development.


  Theorycraft Games'' developer surface includes YouTube channel and 16 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 9.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.21
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Theorycraft Games Domain Security
  slug: theorycraftgames-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Theorycraft Games Vulnerability Disclosure
  slug: theorycraftgames-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: theorycraftgames-com
tags:
- Games
- Player Community
- Steam
- Video Games
- Game Development
- Entertainment
website: https://www.theorycraftgames.com
---
