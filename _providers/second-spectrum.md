---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.secondspectrum.com/'', ''status'': 302, ''note'': ''declared website redirects to https://performancestudio.geniussports.com/ — a different registrable domain (secondspectrum.com -> geniussports.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Customer-facing platform delivering Second Spectrum tracking data, visualizations, and clips to club analysts and coaching staff. Access is gated by Auth0-backed login under the Genius Sports Performa
  name: Performance Studio
  slug: performance-studio
- description: Skeletal and optical tracking data feed produced from in-venue computer vision systems for football and basketball. Delivered to leagues, clubs, and broadcasters under enterprise agreement; the Premie
  name: Second Spectrum Tracking Data
  slug: tracking-data
artifact_total: 3
common:
- group: other
  title: Genius Sports
  type: ParentCompany
  url: https://apis.io/providers/genius-sports/
- group: auth
  href: https://artifacts.apis.io/second-spectrum/security/second-spectrum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/second-spectrum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.secondspectrum.com/
- group: other
  title: Genius Sports (parent company)
  type: Parent
  url: https://geniussports.com/
- group: start
  title: ''
  type: Portal
  url: https://performancestudio.geniussports.com/
- group: company
  title: ''
  type: Newsroom
  url: https://geniussports.com/news/
- group: company
  title: ''
  type: Careers
  url: https://geniussports.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/second-spectrum
- group: operate
  title: ''
  type: Contact
  url: https://geniussports.com/contact-us/
created: '2026-05-23'
description: Second Spectrum is a Los Angeles–based computer vision and AI sports tracking company, acquired by Genius Sports in 2021 for roughly $200M. It supplies skeletal and optical tracking, machine-learning analytics, and augmented broadcast products to major leagues, clubs, and broadcasters — most notably the NBA (official tracking partner from 2017 to 2023), the Premier League (official tracking partner via Football DataCo), and MLS. The customer-facing offering is the Performance Studio platform, used by club analysts and coaching staff to access tracking data, visualizations, and tagged clips. There is no public developer portal, no published OpenAPI, and no self-serve API keys; data and integration access are delivered exclusively under enterprise agreement with Genius Sports. The product surface is effectively a sales-led, league/club-tier offering rather than a developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/second-spectrum.png
layout: provider
modified: '2026-05-25'
name: Second Spectrum (Genius Sports)
nav: Providers
network: true
overview: 'Second Spectrum (Genius Sports) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Sports Tracking, Computer Vision, Artificial Intelligence, Broadcast, and NBA.


  Second Spectrum (Genius Sports)''s developer surface includes developer portal and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.64
  coverage:
    artifact_dirs: 3
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/second-spectrum/second-spectrum-2026-06-20T193622.png
security:
- kind: domain-security
  name: Second Spectrum (Genius Sports) Domain Security
  slug: second-spectrum-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: second-spectrum
tags:
- Sports Tracking
- Computer Vision
- Artificial Intelligence
- Broadcast
- NBA
- Premier League
- Genius Sports
- Performance Studio
- Skeletal Tracking
- Optical Tracking
- Augmented Broadcast
website: https://www.secondspectrum.com/
---
