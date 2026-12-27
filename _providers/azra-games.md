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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/azra-games/security/azra-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azra-games-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.azragames.com/
- group: company
  title: ''
  type: Blog
  url: https://www.azragames.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.azragames.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.azragames.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/azra-games/terms/azra-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azra-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azra-games/privacy/azra-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/azra-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/azra-games/eligibility/azra-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azra-games-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/azra-games/ai-preferences/azra-games-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/azra-games-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/azra-games/data-license/azra-games-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azra-games-data-license.yml
created: '2026-07-17'
description: Azra Games is a mobile role-playing game studio founded in 2022 by Mark Otero and headquartered in Sacramento, California. The studio builds RPGs on its proprietary "RPG GameKit" technology, with its flagship title UnGodly, a dark sword-and-sorcery RPG. Azra Games is backed by a16z and Pantera Capital and was added to the API Evangelist network as a company profile. As a game studio it publishes a public website, news, careers, terms, and privacy pages but does not expose a public developer API, SDK, or documentation surface at this time.
image: https://azragames.com/wp-content/uploads/2025/02/azra-logo-color.svg
layout: provider
modified: '2026-07-18'
name: Azra Games
nav: Providers
network: true
overview: 'Azra Games is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Video Games, Mobile Games, and RPG.


  Azra Games'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.8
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
screenshot: https://apis.io/screenshots/azra-games/azra-games-2026-07-25T202118.png
security:
- kind: domain-security
  name: Azra Games Domain Security
  slug: azra-games-domain-security
  summary_line: TLSv1.3 · DMARC
slug: azra-games
tags:
- Company
- Gaming
- Video Games
- Mobile Games
- RPG
- Game Studio
- Web3
- Entertainment
website: https://www.azragames.com/
---
