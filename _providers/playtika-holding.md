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
  href: https://artifacts.apis.io/playtika-holding/security/playtika-holding-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/playtika-holding-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/playtika-holding/security/playtika-holding-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playtika-holding-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PlaytikaOSS
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/playtika
- group: company
  title: ''
  type: Website
  url: https://www.playtika.com
- group: company
  title: ''
  type: Careers
  url: https://www.playtika.com/careers/
- group: company
  title: ''
  type: Blog
  url: https://news.playtika.com/press-releases?pagetemplate=rss
created: '2026-05-04'
description: Playtika Holding is an Israel-based mobile gaming company and Fortune 1000 firm that develops and publishes free-to-play casual and casino-themed games such as Slotomania, Bingo Blitz, and Caesars Slots. The company operates a portfolio of social and casual mobile gaming titles distributed through major app stores and uses data-driven engagement and live operations to monetize its global player base. Playtika does not publish a public developer portal or external API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/playtika-holding.png
layout: provider
modified: '2026-05-04'
name: Playtika Holding
nav: Providers
network: true
overview: 'Playtika Holding is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Mobile Games, and Entertainment.


  Playtika Holding''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.44
  coverage:
    artifact_dirs: 5
    catalog_earned: 19.0
    catalog_earned_first_party: 0.0
    catalog_gap: 96.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 33.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/playtika-holding/playtika-holding-2026-06-20T191809.png
security:
- kind: domain-security
  name: Playtika Holding Domain Security
  slug: playtika-holding-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Playtika Holding Vulnerability Disclosure
  slug: playtika-holding-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: playtika-holding
tags:
- Gaming
- Mobile Games
- Entertainment
website: https://www.playtika.com
---
