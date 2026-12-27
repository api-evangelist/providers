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
  href: https://artifacts.apis.io/niantic-8thwall/security/niantic-8thwall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/niantic-8thwall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://8thwall.org
- group: company
  title: ''
  type: LegacyWebsite
  url: https://www.8thwall.com
- group: docs
  title: ''
  type: Documentation
  url: https://8thwall.org/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://8thwall.org/docs/getting-started
- group: other
  title: ''
  type: Studio
  url: https://8thwall.org/docs/studio
- group: other
  title: ''
  type: Engine
  url: https://8thwall.org/docs/engine
- group: docs
  title: ''
  type: MigrationGuide
  url: https://8thwall.org/docs/migration-guide
- group: other
  title: ''
  type: OpenSource
  url: https://8thwall.org/docs/open-source
- group: other
  title: ''
  type: Troubleshooting
  url: https://8thwall.org/docs/troubleshooting
- group: build
  title: ''
  type: GitHub
  url: https://github.com/8thwall
- group: build
  title: ''
  type: Engine-GitHub
  url: https://github.com/8thwall/engine
- group: build
  title: ''
  type: Framework-GitHub
  url: https://github.com/8thwall/8thwall
- group: operate
  title: ''
  type: Forums
  url: https://forum.8thwall.com
- group: company
  title: ''
  type: Blog
  url: https://www.8thwall.com/blog
- group: other
  title: ''
  type: NianticSpatial
  url: https://nianticspatial.com
- group: other
  title: ''
  type: TransitionAnnouncement
  url: https://www.8thwall.com/blog/post/202888018234/8th-wall-update-engine-distribution-and-open-source-plans
- group: commercial
  title: ''
  type: License
  url: https://github.com/8thwall/8thwall/blob/main/LICENSE
created: '2026-05-25'
description: 8th Wall is a web-based augmented reality (WebAR) platform originally founded in 2016 and acquired by Niantic in March 2022. Following Niantic's 2025 sale of its gaming division to Scopely and the spin-off of Niantic Spatial, Inc. as an independent geospatial AI and XR company, 8th Wall's hosted cloud editor, login, and Niantic Studio services were retired on February 28, 2026 and the platform transitioned to a free, open-source distribution model. Existing published 8th Wall experiences continue to run through February 28, 2027. The 8th Wall stack centers on the XR Engine — a SLAM-based WebAR runtime providing World Tracking, Image Targets, Face Effects, Sky Segmentation, and World Effects — exposed to developers as a TypeScript/JavaScript SDK that integrates with A-Frame, three.js, PlayCanvas, and Babylon.js. The Distributed Engine Binary (released January 2026) ships SLAM under a binary-only license for commercial and noncommercial use, while the surrounding framework, utilities,
  and example projects are MIT-licensed on the 8thwall GitHub organization. 8th Wall Studio (formerly Niantic Studio) is a real-time visual editor and game engine for authoring 3D and XR experiences that can be deployed to any web host. 8th Wall does not publish a public REST or HTTP API; the developer surface is a client-side JavaScript SDK plus command-line and utility tooling distributed through GitHub.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/niantic-8thwall.png
layout: provider
modified: '2026-05-25'
name: 8th Wall
nav: Providers
network: true
overview: '8th Wall is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Augmented Reality, WebAR, Extended Reality, 3D, and SLAM.


  8th Wall''s developer surface includes documentation, getting-started guide, GitHub presence, engineering blog, and 14 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.92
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
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/niantic-8thwall/niantic-8thwall-2026-06-20T190318.png
security:
- kind: domain-security
  name: 8th Wall Domain Security
  slug: niantic-8thwall-domain-security
  summary_line: TLSv1.3 · DMARC
slug: niantic-8thwall
tags:
- Augmented Reality
- WebAR
- Extended Reality
- 3D
- SLAM
- World Tracking
- Image Targets
- Face Effects
- Sky Segmentation
- Niantic
- Niantic Spatial
- Open Source
- JavaScript SDK
- TypeScript
- A-Frame
- ThreeJS
- PlayCanvas
- Babylon.js
website: https://8thwall.org
---
