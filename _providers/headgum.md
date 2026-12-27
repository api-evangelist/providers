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
  href: https://artifacts.apis.io/headgum/security/headgum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/headgum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.headgum.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/headgum
- group: company
  title: ''
  type: Blog
  url: https://blog.gumball.fm
created: '2026-07-17'
description: Headgum is an American comedy podcast network founded in 2015 by Marty Michael, Amir Blumenfeld, and Jake Hurwitz, with studios in Los Angeles and New York. It produces and distributes premium comedy and entertainment podcasts including Doughboys, Not Another D&D Podcast, Dead Eyes, Hey Riddle Riddle, and Why Won't You Date Me?, and operates Gumball, a host-read podcast and YouTube advertising marketplace that lets brands buy ads directly from creators. Headgum is a portfolio company of Union Square Ventures. This profile is maintained in the API Evangelist network; as of this pass Headgum publishes no public developer API, SDK, or OpenAPI surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/headgum.png
layout: provider
modified: '2026-07-19'
name: Headgum
nav: Providers
network: true
overview: 'Headgum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Podcasts, Podcast Network, Media, and Entertainment.


  Headgum''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.3
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/headgum/headgum-2026-07-25T220815.png
security:
- kind: domain-security
  name: Headgum Domain Security
  slug: headgum-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: headgum
tags:
- Company
- Podcasts
- Podcast Network
- Media
- Entertainment
- Comedy
- Advertising
- Podcast Advertising
website: https://www.headgum.com
---
