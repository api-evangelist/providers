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
- group: company
  title: ''
  type: Blog
  url: https://www.jungleegames.com:443/blog/
- group: company
  title: ''
  type: Website
  url: https://jungleegames.com
- group: company
  title: ''
  type: About
  url: https://www.jungleegames.com/aboutus.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jungleegames.com/terms-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jungleegames.com/privacy-policy.html
- group: operate
  title: ''
  type: Support
  url: https://www.jungleegames.com/reachus.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/junglee-games/
- group: auth
  href: https://artifacts.apis.io/junglee-games/security/junglee-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/junglee-games-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/junglee-games/well-known/junglee-games-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/junglee-games-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/junglee-games/terms/junglee-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/junglee-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/junglee-games/privacy/junglee-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/junglee-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/junglee-games/eligibility/junglee-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/junglee-games-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/junglee-games/data-license/junglee-games-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/junglee-games-data-license.yml
created: '2026-07-17'
description: Junglee Games is a skill-based online gaming company founded in 2012 by Ankush Gera, operating as an independent subsidiary of Flutter Entertainment, which acquired a majority stake in 2021 in a deal valuing the company at more than $440 million. Headquartered in Gurugram with a studio in Bengaluru, the company builds and operates consumer real-money and casual gaming apps for a base of over 150 million users, with flagship titles including Junglee Rummy, the Howzat fantasy cricket and football platform, Carrom Stars, and Junglee Poker. The company positions trust, safety, and fairness as engineering priorities. Junglee Games is a consumer gaming provider and does not publish a public developer API, SDK, or documented API program; this profile captures its identity, web properties, and probed security posture for the API Evangelist network. It was surfaced as a portfolio company of 500 Global.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/junglee-games.png
layout: provider
modified: '2026-10-06'
name: Junglee Games
nav: Providers
network: true
overview: 'Junglee Games is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Online Gaming, Real Money Gaming, and Fantasy Sports.


  Junglee Games'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.3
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
screenshot: https://apis.io/screenshots/junglee-games/junglee-games-2026-07-25T223320.png
security:
- kind: domain-security
  name: Junglee Games Domain Security
  slug: junglee-games-domain-security
  summary_line: TLSv1.3 · DMARC
slug: junglee-games
tags:
- Company
- Gaming
- Online Gaming
- Real Money Gaming
- Fantasy Sports
- Rummy
- Poker
- Skill Games
- Mobile Games
- Entertainment
- India
website: https://jungleegames.com
---
