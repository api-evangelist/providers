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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Imgix Agentic Access
  operation_count: 6
  slug: imgix-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: The imgix Rendering API can optimize your images, improve your page speed, and make it easy to create responsive designs. Images are processed and delivered in real-time via URL parameters.
  name: Imgix Rendering API
  slug: imgix-rendering-api
- baseURL: https://api.imgix.com
  baseurl_source: spec
  description: The Sources API from Imgix — 4 operation(s) for sources.
  name: Imgix Sources API
  slug: imgix-sources-api
artifact_total: 27
collections:
- collection_type: open
  name: imgix Management Sources API
  slug: open-imgix-sources-api
- collection_type: open
  name: imgix Management API
  slug: open-imgix
common:
- group: commercial
  href: https://artifacts.apis.io/imgix/plans/imgix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imgix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/imgix/rate-limits/imgix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/imgix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/imgix/finops/imgix-finops.yml
  title: ''
  type: FinOps
  url: finops/imgix-finops.yml
- group: agent
  href: https://artifacts.apis.io/imgix/agentic-access/imgix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/imgix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/imgix/security/imgix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/imgix/authentication/imgix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imgix-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/imgix
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/imgix
- group: company
  title: ''
  type: Website
  url: https://imgix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.imgix.com/
- group: operate
  title: ''
  type: Support
  url: https://support.imgix.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.imgix.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://imgix.com/blog
created: '2024-11-13'
description: imgix is a real-time image processing and CDN service that helps developers optimize images, improve page speed, and build responsive designs. The imgix Rendering API provides powerful image transformation and optimization capabilities directly through URL parameters.
features:
- 'Starter $25/mo: 100 credits, 50 GB storage, 100 GB bandwidth'
- 'Basic $75/mo: 375 credits, 187.5 GB storage, 375 GB bandwidth'
- 'Midrange $150/mo: 830 credits'
- 'Growth $300/mo: 1,875 credits'
- 'Growth Plus $500/mo: 3,570 credits'
- 'Enterprise: custom credits and workflows'
- Per-extra-credit declines from $0.25 (Starter) to $0.12 (Growth Plus)
- On-the-fly URL-based image transformations
- 100+ transformation parameters
- 'Render API: unmetered requests (counted in credits)'
- 'Management API: 100 req/sec/source'
- Master image counts toward storage
- Webhooks for source/asset events
- Auto-format (WebP/AVIF), auto-quality, auto-compress
- Video processing (separate Video product)
- Asset Manager DAM and Asset Cleanup
finops:
- has_sources: true
  method: generated
  name: Imgix Finops
  primary_unit: ''
  service_category: Image CDN
  slug: imgix-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/imgix.png
layout: provider
modified: '2026-05-04'
name: Imgix
nav: Providers
network: true
overview: 'Imgix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Sources API, and 1 more. Tagged areas include CDN, Image Optimization, Image Processing, and Media.


  The Imgix catalog on APIs.io includes 1 Spectral governance ruleset.


  Imgix''s developer surface includes authentication, documentation, support, engineering blog, and 9 more developer resources.'
plans:
- name: Imgix Plans Pricing
  plan_count: 6
  slug: imgix-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Imgix Rate Limits
  slug: imgix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Imgix API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: imgix-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.21
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.8
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/imgix/imgix-2026-06-20T183253.png
security:
- kind: authentication
  name: Imgix Authentication
  slug: imgix-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Imgix Domain Security
  slug: imgix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imgix
tags:
- CDN
- Image Optimization
- Image Processing
- Media
website: https://imgix.com/
---
