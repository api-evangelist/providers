---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
api_count: 1
apis:
- description: Video Processing API provides endpoints to upload videos, trigger asynchronous processing, and track job status.
  name: Video Processing API
  slug: video-processing-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/buildvr-ai/plans/buildvr-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buildvr-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/buildvr-ai/authentication/buildvr-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buildvr-ai-authentication.yml
- group: other
  href: https://artifacts.apis.io/buildvr-ai/hosts/buildvr-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/buildvr-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/buildvr-ai/vendors/buildvr-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/buildvr-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/buildvr-ai/packages/buildvr-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/buildvr-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/buildvr-ai/packages/buildvr-ai-packages.yml
  title: ''
  type: Packages
  url: packages/buildvr-ai-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.buildvr.ai/
- group: auth
  href: https://artifacts.apis.io/buildvr-ai/security/buildvr-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildvr-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buildvr.ai/home
- group: docs
  title: ''
  type: Documentation
  url: https://buildvr.ai/docs
coverage:
  checked: '2026-12-20'
  detail: API docs require a client ID and secret, returning 302 to a login page.
  evidence:
  - status: 302
    url: https://manage.buildvr.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-19'
description: BuildVR AI provides AI‑powered video conversion services that transform standard 2D footage into immersive 360° VR, VR180, 3D side‑by‑side, depth‑map, and fulldome formats. Their platform offers a Video Processing API for automated pipelines, a ScreenLab SDK for embedding VR previews, and an Immersive AI Video Generator SDK. Customers can upload videos, trigger asynchronous processing, and retrieve headset‑ready content, with support for enterprise pricing and a developer portal.
image: https://storage.googleapis.com/gret-store/gret/previews/WatchVRVideos.webp
layout: provider
modified: '2026-12-19'
name: BuildVR
nav: Providers
network: true
overview: 'BuildVR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Virtual Reality, and Conversion.


  BuildVR''s developer surface includes authentication, engineering blog, documentation, and 7 more developer resources.'
plans:
- name: BuildVR Plans Pricing
  plan_count: 3
  slug: buildvr-ai-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 17.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BuildVR Authentication
  slug: buildvr-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BuildVR Domain Security
  slug: buildvr-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: buildvr-ai
tags:
- Company
- Artificial Intelligence
- Video
- Virtual Reality
- Conversion
website: https://buildvr.ai/home
---
