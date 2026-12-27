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
  href: https://artifacts.apis.io/polycam/security/polycam-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/polycam-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/polycam/security/polycam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polycam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://poly.cam
- group: commercial
  title: ''
  type: Pricing
  url: https://poly.cam/pricing
- group: other
  title: ''
  type: ObjectCapture
  url: https://poly.cam/object-capture
- group: other
  title: ''
  type: SpaceCapture
  url: https://poly.cam/space-capture
- group: commercial
  title: ''
  type: FloorPlans
  url: https://poly.cam/floor-plans
- group: other
  title: ''
  type: Drone
  url: https://poly.cam/drone
- group: build
  title: ''
  type: Tools
  url: https://poly.cam/tools
- group: other
  title: ''
  type: Solutions
  url: https://poly.cam/solutions
- group: learn
  title: ''
  type: LearningHub
  url: https://learn.poly.cam
- group: operate
  title: ''
  type: HelpCenter
  url: https://learn.poly.cam/hc/en-us
- group: operate
  title: ''
  type: Community
  url: https://poly.cam/community
- group: build
  title: ''
  type: GitHub
  url: https://github.com/PolyCam
- group: other
  title: ''
  type: Polyform
  url: https://github.com/PolyCam/polyform
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/polycam-lidar-3d-scanner/id1532482376
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=ai.polycam
- group: operate
  title: ''
  type: ContactSales
  url: https://sales.poly.cam/demo/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Polycam3D
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/polycam-inc
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/polycam3d
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@polycam3d
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/polycam
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Polycam3D
- group: company
  title: ''
  type: Blog
  url: https://poly.cam/blog
created: '2026-05-25'
description: Polycam is a cross-platform 3D scanning and capture company building consumer and professional tools for turning the physical world into high-fidelity 3D content. Its iOS, Android, and web apps support LiDAR-based space capture, photogrammetry, photosphere capture, AI-generated 3D models, and Gaussian Splat reconstructions, with export formats including glTF/GLB, OBJ, FBX, DAE, STL, USDZ, point clouds, and CAD-friendly files. Polycam serves freelancers, AEC and real-estate teams, VFX and game studios, e-commerce sellers, and enterprise operators with 2D/3D floor plans, measurement tools, shared team libraries, virtual walkthroughs, AI reports, custom branding, SSO, and TransformEngine for custom 3D file creation. Revenue is subscription based across Free, Basic ($30/mo or $150/yr), Business ($400/yr per user), and Enterprise tiers, with sales-led pricing for organizations at scale. Polycam exposes a developer mode in the iOS app that unlocks a raw-data export bundle (raw.glb
  mesh, keyframes, images, cameras, depth maps, confidence data, mesh_info.json) used by partners such as Vuforia, Immersal, and Unity/Unreal workflows, and ships an open-source Python toolkit (polyform) for converting raw captures to NeRF and other research formats. As of this profile there is no public REST API, OpenAPI specification, or developer portal — integrations happen through raw exports, partner pipelines, and the Polycam app surface itself.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polycam.png
layout: provider
modified: '2026-05-25'
name: Polycam
nav: Providers
network: true
overview: 'Polycam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include 3D Scanning, 3D Capture, Photogrammetry, LiDAR, and Gaussian Splatting.


  Polycam''s developer surface includes pricing, tooling, GitHub presence, YouTube channel, engineering blog, and 20 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.64
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/polycam/polycam-2026-06-20T191900.png
security:
- kind: domain-security
  name: Polycam Domain Security
  slug: polycam-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Polycam Trust Center
  slug: polycam-trust-center
  summary_line: SOC 2, GDPR
slug: polycam
tags:
- 3D Scanning
- 3D Capture
- Photogrammetry
- LiDAR
- Gaussian Splatting
- NeRF
- Floor Plans
- Drone Mapping
- Spatial Computing
- Mobile Capture
- AEC
- VFX
- Mesh Export
- glTF
- USDZ
website: https://poly.cam
---
