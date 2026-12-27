---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Shotstack Agentic Access
  operation_count: 20
  slug: shotstack-agentic-access
  summary_line: 20 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.shotstack.io/edit/v1
  baseurl_source: declared
  description: Generate AI assets such as text-to-speech and text-to-image.
  name: Shotstack Create API
  slug: shotstack-create-api
- baseURL: https://api.shotstack.io/edit/v1
  baseurl_source: declared
  description: Render videos, images, and audio from a JSON edit specification.
  name: Shotstack Edit API
  slug: shotstack-edit-api
- baseURL: https://api.shotstack.io/edit/v1
  baseurl_source: declared
  description: Upload, store, and transform source assets.
  name: Shotstack Ingest API
  slug: shotstack-ingest-api
- baseURL: https://api.shotstack.io/edit/v1
  baseurl_source: declared
  description: Inspect, manage, and deliver hosted assets.
  name: Shotstack Serve API
  slug: shotstack-serve-api
- baseURL: https://api.shotstack.io/edit/v1
  baseurl_source: declared
  description: Manage and render reusable edit templates with merge fields.
  name: Shotstack Templates API
  slug: shotstack-templates-api
artifact_total: 18
collections:
- collection_type: open
  name: Shotstack Create API
  slug: open-shotstack-create-api
- collection_type: open
  name: Shotstack Create Edit API
  slug: open-shotstack-edit-api
- collection_type: open
  name: Shotstack Create Ingest API
  slug: open-shotstack-ingest-api
- collection_type: open
  name: Shotstack Create Serve API
  slug: open-shotstack-serve-api
- collection_type: open
  name: Shotstack Create Templates API
  slug: open-shotstack-templates-api
- collection_type: open
  name: Shotstack API
  slug: open-shotstack
common:
- group: other
  href: https://artifacts.apis.io/shotstack/capabilities/shotstack-capability-edges.yml
  title: Shotstack Business Capability Map
  type: CapabilityMap
  url: capabilities/shotstack-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shotstack/agentic-access/shotstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shotstack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shotstack/security/shotstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shotstack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shotstack/authentication/shotstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shotstack-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shotstack
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shotstack
- group: company
  title: ''
  type: Website
  url: https://shotstack.io
- group: docs
  title: ''
  type: Documentation
  url: https://shotstack.io/docs/
- group: commercial
  href: https://artifacts.apis.io/shotstack/plans/shotstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shotstack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shotstack/rate-limits/shotstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shotstack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shotstack/finops/shotstack-finops.yml
  title: ''
  type: FinOps
  url: finops/shotstack-finops.yml
created: '2026-06-20'
description: Shotstack is a cloud video-editing platform that turns a JSON timeline into a rendered video, image, or audio file. The Edit API renders programmatically from a JSON edit specification and templates, the Ingest API uploads and transforms source footage, the Serve API hosts and delivers generated assets, and the Create API generates AI assets such as text-to-speech, text-to-image, and image-to-video.
finops:
- has_sources: true
  method: generated
  name: Shotstack Finops
  primary_unit: ''
  service_category: Media and Content
  slug: shotstack-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shotstack.png
layout: provider
modified: '2026-06-20'
name: Shotstack
nav: Providers
network: true
overview: 'Shotstack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Create API, Edit API, Ingest API, and 2 more. Tagged areas include Video, Video Editing, Media, Rendering, and Generative AI.


  The Shotstack catalog on APIs.io includes 1 Spectral governance ruleset.


  Shotstack''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Shotstack Plans Pricing
  plan_count: 4
  slug: shotstack-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: Shotstack Rate Limits
  slug: shotstack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Shotstack API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: shotstack-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 17.9
      score: 6.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.56
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 57.7
    developer_ergonomics: 29.1
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shotstack/shotstack-2026-06-20T193841.png
security:
- kind: authentication
  name: Shotstack Authentication
  slug: shotstack-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Shotstack Domain Security
  slug: shotstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shotstack
tags:
- Video
- Video Editing
- Media
- Rendering
- Generative AI
website: https://shotstack.io
---
