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
- group: other
  title: Teamworks
  type: ParentCompany
  url: https://apis.io/providers/teamworks/
- group: auth
  href: https://artifacts.apis.io/sportlogiq/security/sportlogiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sportlogiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sportlogiq.com
- group: company
  title: ''
  type: About
  url: https://www.sportlogiq.com/about-us/
- group: other
  title: ''
  type: Technology
  url: https://www.sportlogiq.com/technology/
- group: other
  title: ''
  type: Hockey
  url: https://www.sportlogiq.com/hockey/
- group: other
  title: ''
  type: Soccer
  url: https://www.sportlogiq.com/soccer/
- group: other
  title: ''
  type: Football
  url: https://www.sportlogiq.com/football/
- group: other
  title: ''
  type: YouthSports
  url: https://www.sportlogiq.com/youth-sports/
- group: other
  title: ''
  type: Media
  url: https://www.sportlogiq.com/media/
- group: company
  title: ''
  type: NewsAndViews
  url: https://www.sportlogiq.com/news-views/
- group: company
  title: ''
  type: Careers
  url: https://www.sportlogiq.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.sportlogiq.com/contact/
- group: other
  title: ''
  type: 8BY8
  url: https://www.8by8.io/
- group: other
  title: ''
  type: Parent
  url: https://teamworks.com
- group: other
  title: ''
  type: Acquisition
  url: https://teamworks.com/blog/teamworks-acquires-sportlogiq/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Sportlogiq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sportlogiq
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sportlogiq
- group: company
  title: ''
  type: Blog
  url: https://www.sportlogiq.com/feed/
created: '2026-05-25'
description: Sportlogiq is a Montreal, Quebec-based sports analytics company that applies patented computer vision and machine learning to broadcast video to generate high-resolution player tracking, event, and performance datasets across ice hockey, soccer/global football, American football, and youth sports. Founded in 2015 by Olympic figure skater Craig Buntin and computer-vision PhD Mehrsan Javan, the company is led by CEO Mitchell Wasserman and employs roughly 75 people, including a research team of ~13 AI scientists with 180+ patents and publications. Sportlogiq describes itself as the global leader in hockey analytics, with adoption across the majority of NHL franchises, 150+ professional and amateur hockey clubs worldwide, international hockey federations and leagues (SHL, PWHL, IIHF), NCAA hockey programs, NFL franchises, and global football organizations — collectively serving 220+ clients. In November 2024 Sportlogiq acquired 8BY8, a sports video infrastructure platform that combines
  multi-angle video, data streams, and audio for officiating, coaching, and player health workflows. In January 2026 Sportlogiq was itself acquired by Teamworks, where it continues to operate as the AI analytics layer of Teamworks' broader operating system for sport. Sportlogiq exposes its tracking and event data to teams, leagues, broadcasters, and analytics partners through a private partner API and bulk data feeds; there is no public developer portal, no self-service signup, no published OpenAPI specification, and no public SDKs or open-source repositories. Access is sold as part of commercial contracts and integrated directly into partner workflows.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sportlogiq.png
layout: provider
modified: '2026-05-25'
name: Sportlogiq
nav: Providers
network: true
overview: 'Sportlogiq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Sports Analytics, Computer Vision, Machine Learning, and Artificial Intelligence.


  Sportlogiq''s developer surface includes GitHub presence, engineering blog, and 18 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.1
  coverage:
    artifact_dirs: 6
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
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sportlogiq/sportlogiq-2026-06-20T194338.png
security:
- kind: domain-security
  name: Sportlogiq Domain Security
  slug: sportlogiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sportlogiq
tags:
- Sports
- Sports Analytics
- Computer Vision
- Machine Learning
- Artificial Intelligence
- Player Tracking
- Event Data
- Hockey
- Ice Hockey
- NHL
- Soccer
- Football
- NFL
- Youth Sports
- Broadcast
- Video Analytics
- Officiating
- Performance Analysis
website: https://www.sportlogiq.com
---
