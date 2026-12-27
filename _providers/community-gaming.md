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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/community-gaming/security/community-gaming-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/community-gaming-domain-security.yml
- group: docs
  title: Community Gaming Knowledge Center
  type: Documentation
  url: https://docs.communitygaming.io
- group: operate
  title: Community Gaming Knowledge Center
  type: Support
  url: https://docs.communitygaming.io
- group: company
  title: ''
  type: Website
  url: https://communitygaming.io
created: '2026-07-17'
description: Community Gaming is a web3 esports and gaming platform where players earn cryptocurrency rewards by competing in tournaments and completing quests. Players link a Sequence wallet, collect keys from quests and matches to open loot boxes and giveaway tickets, and enter prize draws paid out in USDC. The platform also serves tournament organizers with hosting tools, sponsorships, and grants. Backed by Multicoin Capital, it publishes a public knowledge center for players and organizers but does not currently document a public developer API, OpenAPI specification, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/community-gaming.png
layout: provider
modified: '2026-07-18'
name: Community Gaming
nav: Providers
network: true
overview: 'Community Gaming is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Gaming, Esports, and Tournaments.


  Community Gaming''s developer surface includes documentation, support, and 2 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 7.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.99
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/community-gaming/community-gaming-2026-07-25T210139.png
security:
- kind: domain-security
  name: Community Gaming Domain Security
  slug: community-gaming-domain-security
  summary_line: DNSSEC · DMARC
slug: community-gaming
tags:
- Company
- Web3
- Gaming
- Esports
- Tournaments
- Rewards
- Blockchain
- Cryptocurrency
website: https://communitygaming.io
---
