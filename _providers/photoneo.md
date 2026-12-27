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
  url: https://www.photoneo.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.photoneo.com/news/feed/
- group: other
  title: Zebra Technologies
  type: ParentCompany
  url: https://apis.io/providers/zebra-technologies/
- group: auth
  href: https://artifacts.apis.io/photoneo/security/photoneo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photoneo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.photoneo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.photoneo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.photoneo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/photoneo-3d
- group: company
  title: ''
  type: About
  url: https://www.photoneo.com/about-us/
- group: other
  title: ''
  type: Downloads
  url: https://www.photoneo.com/downloads/device-resources/
- group: other
  title: ''
  type: KnowledgeBase
  url: https://wiki.photoneo.com/
- group: build
  href: https://artifacts.apis.io/photoneo/packages/photoneo-packages.yml
  title: ''
  type: Packages
  url: packages/photoneo-packages.yml
- group: build
  href: https://artifacts.apis.io/photoneo/packages/photoneo-packages.yml
  title: ''
  type: SDKs
  url: packages/photoneo-packages.yml
- group: agent
  href: https://artifacts.apis.io/photoneo/llms/photoneo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photoneo-llms.txt
created: '2026-07-17'
description: Photoneo is a Slovak (Bratislava, founded 2013) machine-vision company and a global pioneer of high-resolution structured-light 3D measurement. Its flagship products are the PhoXi 3D Scanner family and the MotionCam-3D, a parallel structured-light camera that captures moving scenes in real-time 3D, together with AI-enabled software such as Bin Picking Studio, Locator, and Palletizing for robotic automation. Rather than a hosted web/REST API, Photoneo exposes a developer surface through the PhoXi Control software and its official C++, C#, and Python device APIs, GenICam/GigE Vision standard connectivity, TCP/IP robot interfaces (UR, ABB, FANUC, Staubli, Mitsubishi, Kawasaki, Yaskawa), and a set of BSD-licensed example repositories on GitHub. Documentation lives in the Photoneo Knowledge Base (docs.photoneo.com) and the 3D scanning wiki. Photoneo (now part of the Brightpick Group) was acquired by Zebra Technologies.
image: https://www.photoneo.com/wp-content/uploads/2021/03/photoneo-logo.png
layout: provider
modified: '2026-10-06'
name: Photoneo
nav: Providers
network: true
overview: 'Photoneo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Vision, Machine Vision, Computer Vision, and Robotics.


  Photoneo''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 11.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.63
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - slovakia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/photoneo/photoneo-2026-09-02T151157.png
security:
- kind: domain-security
  name: Photoneo Domain Security
  slug: photoneo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: photoneo
tags:
- Company
- 3D Vision
- Machine Vision
- Computer Vision
- Robotics
- Automation
- Bin Picking
- Industrial
- Hardware
- SDK
website: https://www.photoneo.com/
---
