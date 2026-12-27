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
  href: https://artifacts.apis.io/gankster/security/gankster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gankster-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gankster.gg/
- group: company
  title: ''
  type: Blog
  url: https://gankster.gg/blog/
- group: start
  title: ''
  type: SignUp
  url: https://duos.gankster.gg/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/gankster
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gankster-ggwp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gankster.gg/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gankster.gg/privacy-policy/
- group: other
  href: https://artifacts.apis.io/gankster/privacy/gankster-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gankster-privacy-policy.yml
created: '2026-07-17'
description: Gankster is a consumer competitive-gaming social platform — a web and mobile "looking for group" (LFG) network that helps players team up, practice, and compete across titles including Valorant, League of Legends, Dota 2, Counter-Strike 2, Rocket League, Fortnite, and World of Warcraft. It matches players by rank, playstyle, and reputation to find duos, five-stacks, and fill players, and lets teams organize scrims, tournaments, and recruitment. Gankster operates entirely outside the game client (no overlays or client modifications) and ships the Gankster Duos mobile app on iOS and Android. The company is backed by Bessemer Venture Partners and raised $4.25M for its all-in-one competitive gaming platform. Gankster does not currently publish a public developer API, SDKs, or API documentation.
image: https://gankster.gg/wp-content/uploads/2022/08/logo512-300x300.png
layout: provider
modified: '2026-07-19'
name: Gankster
nav: Providers
network: true
overview: 'Gankster is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Gaming, Esports, and Social.


  Gankster''s developer surface includes engineering blog, signup flow, support, and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gankster/gankster-2026-07-25T215437.png
security:
- kind: domain-security
  name: Gankster Domain Security
  slug: gankster-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gankster
tags:
- Company
- Consumer
- Gaming
- Esports
- Social
- LFG
- Matchmaking
website: https://gankster.gg/
---
