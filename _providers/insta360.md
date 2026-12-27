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
api_count: 2
apis:
- description: On-device HTTP/JSON control API for Insta360 consumer 360 cameras (ONE X/X2/X3/X4/X5, ONE R/RS), implemented on Google's Open Spherical Camera (OSC) standard. The camera runs a built-in HTTP server re
  name: Insta360 OSC API
  slug: insta360-osc-api
- description: 'JSON-over-HTTP command API for Insta360 Pro, Pro 2, and Titan professional 360 cameras. Commands are issued to the camera''s built-in HTTP server (osc/commands/execute, osc/state) with file access and '
  name: Insta360 Pro Camera API
  slug: insta360-pro-camera-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.insta360.com/enterprise/industries/news
- group: company
  title: ''
  type: Website
  url: https://insta360.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.insta360.com/enterprise
- group: docs
  title: ''
  type: Documentation
  url: https://insta360develop.github.io/Insta360-Developer_Docs/
- group: docs
  title: ''
  type: APIReference
  url: https://insta360develop.github.io/Insta360-Developer_Docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Insta360Develop
- group: build
  href: https://artifacts.apis.io/insta360/packages/insta360-packages.yml
  title: ''
  type: Packages
  url: packages/insta360-packages.yml
- group: build
  href: https://artifacts.apis.io/insta360/packages/insta360-packages.yml
  title: ''
  type: SDKs
  url: packages/insta360-packages.yml
- group: design
  href: https://artifacts.apis.io/insta360/conformance/insta360-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insta360-conformance.yml
- group: agent
  href: https://artifacts.apis.io/insta360/llms/insta360-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insta360-llms.txt
- group: agent
  href: https://artifacts.apis.io/insta360/well-known/insta360-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insta360-well-known.yml
- group: auth
  href: https://artifacts.apis.io/insta360/security/insta360-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insta360-domain-security.yml
created: '2026-07-17'
description: 'Insta360 (Arashi Vision Co., Ltd) is a consumer and professional imaging company best known for its 360-degree and action cameras (the X, GO, ACE, Link, and Pro/Titan lines). For developers, Insta360 runs a first-party developer program through its Insta360Develop GitHub organization and a VitePress developer-documentation site. Cameras expose on-device HTTP control APIs: consumer models implement Google''s Open Spherical Camera (OSC) API over the camera Wi-Fi AP, and the Pro/Titan line adds a JSON-over-HTTP command API (ProCameraApi) for capture, live streaming, and file access. Native SDKs wrap this surface for C++ (camera control and media stitching/editing), Android, and iOS so third-party apps can connect to, configure, capture from, and post-process footage from Insta360 hardware.'
image: https://raw.githubusercontent.com/api-evangelist/insta360/refs/heads/main/apis.yml
layout: provider
modified: '2026-10-06'
name: Insta360
nav: Providers
network: true
overview: 'Insta360 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Technology, Camera, Imaging, and 360 Video.


  Insta360''s developer surface includes engineering blog, documentation, API reference, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 15.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insta360/insta360-2026-07-25T222554.png
security:
- kind: domain-security
  name: Insta360 Domain Security
  slug: insta360-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: insta360
tags:
- Company
- Consumer Technology
- Camera
- Imaging
- 360 Video
- Action Cameras
- SDK
- Open Spherical Camera
- IoT
website: https://insta360.com/
---
