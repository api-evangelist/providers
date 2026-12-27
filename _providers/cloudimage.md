---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    openapi_examples: verified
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Cloudimage Agentic Access
  operation_count: 9
  slug: cloudimage-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://{token}.cloudimg.io
  baseurl_source: declared
  description: Upload and asset-management REST endpoints.
  name: Cloudimage Filerobot DAM API
  slug: cloudimage-filerobot-dam-api
- baseURL: https://{token}.cloudimg.io
  baseurl_source: declared
  description: URL-based image transformation operations.
  name: Cloudimage Image API
  slug: cloudimage-image-api
- baseURL: https://{token}.cloudimg.io
  baseurl_source: declared
  description: URL-based video transformation and transcoding operations.
  name: Cloudimage Video API
  slug: cloudimage-video-api
artifact_total: 14
collections:
- collection_type: open
  name: Cloudimage Filerobot DAM API
  slug: open-cloudimage-filerobot-dam-api
- collection_type: open
  name: Cloudimage Filerobot DAM Image API
  slug: open-cloudimage-image-api
- collection_type: open
  name: Cloudimage Filerobot DAM Video API
  slug: open-cloudimage-video-api
- collection_type: open
  name: Cloudimage API
  slug: open-cloudimage
common:
- group: agent
  href: https://artifacts.apis.io/cloudimage/agentic-access/cloudimage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudimage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudimage/security/cloudimage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudimage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudimage/authentication/cloudimage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudimage-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scaleflex
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scaleflex
- group: company
  title: ''
  type: Website
  url: https://www.cloudimage.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudimage.io/
- group: commercial
  href: https://artifacts.apis.io/cloudimage/plans/cloudimage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudimage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudimage/rate-limits/cloudimage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudimage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudimage/finops/cloudimage-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudimage-finops.yml
created: '2026-06-20'
description: Cloudimage (by Scaleflex) is an image and video optimization, resizing, and CDN service. Its core interface is a URL-based transformation API - you request an origin image through https://{token}.cloudimg.io/{origin-url} and apply resize, crop, format, compression, filter, and watermark operations via query parameters, delivered over a global multi-CDN. A companion Filerobot DAM provides a REST upload and asset-management API.
finops:
- has_sources: true
  method: generated
  name: Cloudimage Finops
  primary_unit: ''
  service_category: Content Delivery and Media Optimization
  slug: cloudimage-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudimage.png
layout: provider
modified: '2026-06-20'
name: Cloudimage
nav: Providers
network: true
overview: 'Cloudimage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Filerobot DAM API, Image API, and Video API. Tagged areas include Image Optimization, Image CDN, Resizing, Transformation, and Digital Asset Management.


  The Cloudimage catalog on APIs.io includes 1 Spectral governance ruleset.


  Cloudimage''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Cloudimage Plans Pricing
  plan_count: 4
  slug: cloudimage-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 6
  name: Cloudimage Rate Limits
  slug: cloudimage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Cloudimage API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: cloudimage-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.11
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.1
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudimage/cloudimage-2026-06-20T174604.png
security:
- kind: authentication
  name: Cloudimage Authentication
  slug: cloudimage-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cloudimage Domain Security
  slug: cloudimage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloudimage
tags:
- Image Optimization
- Image CDN
- Resizing
- Transformation
- Digital Asset Management
website: https://www.cloudimage.io/
---
