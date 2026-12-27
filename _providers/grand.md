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
  href: https://artifacts.apis.io/grand/security/grand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grand-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grand.gs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grand.gs/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grand.gs/terms
- group: commercial
  href: https://artifacts.apis.io/grand/terms/grand-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grand-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grand/privacy/grand-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grand-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grand/eligibility/grand-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grand-eligibility.yml
created: '2026-07-17'
description: Grand Games (Grand Games Oyun ve Yazılım) is an Istanbul-based hybrid-casual mobile game studio founded in early 2024 by Bekir Batuhan Çelebi, Mehmet Çalım, and Mustafa Fırtına, a team that previously built Zen Match at Moon Active. The studio develops genre-defining puzzle games for iOS and Android played by millions worldwide, including Magic Sort, Car Match, and Block Out, and has grown to six live titles with fivefold year-over-year revenue. It has raised roughly $103M across three rounds, most recently a $70M Series B led by Balderton Capital's Growth Fund in May 2026. Grand Games publishes consumer mobile games and does not currently expose a public developer API, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grand.png
layout: provider
modified: '2026-07-19'
name: Grand Games
nav: Providers
network: true
overview: Grand Games is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Game Development, Mobile Games, and Hybrid-Casual.
random_paper: 4
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.37
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grand/grand-2026-07-25T220219.png
security:
- kind: domain-security
  name: Grand Games Domain Security
  slug: grand-domain-security
  summary_line: TLSv1.3 · DMARC
slug: grand
tags:
- Company
- Gaming
- Game Development
- Mobile Games
- Hybrid-Casual
- Puzzle Games
- Consumer
website: https://grand.gs/
---
