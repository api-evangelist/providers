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
  href: https://artifacts.apis.io/true3d/hosts/true3d-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/true3d-hosts.yml
- group: other
  href: https://artifacts.apis.io/true3d/vendors/true3d-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/true3d-vendors.yml
- group: build
  href: https://artifacts.apis.io/true3d/packages/true3d-packages.yml
  title: ''
  type: SDKs
  url: packages/true3d-packages.yml
- group: build
  href: https://artifacts.apis.io/true3d/packages/true3d-packages.yml
  title: ''
  type: Packages
  url: packages/true3d-packages.yml
- group: auth
  href: https://artifacts.apis.io/true3d/security/true3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/true3d-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.true3d.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.true3d.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.true3d.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/True3DLabs
coverage:
  checked: '2026-12-24'
  detail: 'True3D Labs runs a spatial-video lab and VR cinema screenings with no web API or developer docs: www.true3d.com is a single-page app whose /docs, /pricing and /terms all render a client-side "Page not found", and its only developer output is the spatialstudio (PyPI) and spatial-player (npm) client libraries.'
  evidence:
  - status: 200
    url: https://www.true3d.com/
  - status: 200
    url: https://www.true3d.com/docs
  - status: 0
    url: https://api.true3d.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'True3D Labs (legal entity True3D Technologies, Inc.) is a Y Combinator-backed spatial video lab that builds the AI models, capture systems and immersive VR cinema screenings that give video depth and presence. It publishes no web API or developer program; its developer-facing output is a set of client libraries for creating, encoding and playing back Spatials (4D voxel videos in the .splv format): spatialstudio on PyPI and spatial-player (SpatialJS, a WebAssembly build with web components) on npm.'
image: https://true3d.com/og-image.jpg
layout: provider
modified: '2026-12-24'
name: True3D Labs
nav: Providers
network: true
overview: True3D Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spatial Video, 3D Video, Volumetric Video, and Virtual Reality.
random_paper: 39
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.72
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: True3D Labs Domain Security
  slug: true3d-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: true3d
tags:
- Company
- Spatial Video
- 3D Video
- Volumetric Video
- Virtual Reality
- Gaussian Splatting
- SDK
website: https://www.true3d.com/
---
