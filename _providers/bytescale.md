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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Bytescale Agentic Access
  operation_count: 9
  slug: bytescale-agentic-access
  summary_line: 9 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.bytescale.com/v2/accounts/{accountId}
  baseurl_source: declared
  description: The Files API from Bytescale — 3 operation(s) for files.
  name: Bytescale Files API
  slug: bytescale-files-api
- baseURL: https://api.bytescale.com/v2/accounts/{accountId}
  baseurl_source: declared
  description: The Folders API from Bytescale — 2 operation(s) for folders.
  name: Bytescale Folders API
  slug: bytescale-folders-api
- baseURL: https://api.bytescale.com/v2/accounts/{accountId}
  baseurl_source: declared
  description: The Upload API from Bytescale — 3 operation(s) for upload.
  name: Bytescale Upload API
  slug: bytescale-upload-api
artifact_total: 14
collections:
- collection_type: open
  name: Bytescale Files API
  slug: open-bytescale-files-api
- collection_type: open
  name: Bytescale Files Folders API
  slug: open-bytescale-folders-api
- collection_type: open
  name: Bytescale Files Upload API
  slug: open-bytescale-upload-api
- collection_type: open
  name: Bytescale API
  slug: open-bytescale
common:
- group: agent
  href: https://artifacts.apis.io/bytescale/agentic-access/bytescale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bytescale-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bytescale/security/bytescale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bytescale-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bytescale/authentication/bytescale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bytescale-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bytescale
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bytescale
- group: company
  title: ''
  type: Website
  url: https://www.bytescale.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.bytescale.com/docs
- group: commercial
  href: https://artifacts.apis.io/bytescale/plans/bytescale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bytescale-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bytescale/rate-limits/bytescale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bytescale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bytescale/finops/bytescale-finops.yml
  title: ''
  type: FinOps
  url: finops/bytescale-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.bytescale.com/rss/
created: '2026-06-20'
description: Bytescale (formerly Upload.io) is a file upload, storage, image / video / audio processing, and CDN platform for developers. A simple REST API uploads files (binary, multipart form data, or from a URL), manages files and folders, and serves optimized media through real-time, URL-based transformations on a global CDN.
finops:
- has_sources: true
  method: generated
  name: Bytescale Finops
  primary_unit: ''
  service_category: Storage and Content Delivery
  slug: bytescale-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bytescale.png
layout: provider
modified: '2026-06-20'
name: Bytescale
nav: Providers
network: true
overview: 'Bytescale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Files API, Folders API, and Upload API. Tagged areas include File Upload, Storage, Image Processing, CDN, and Media.


  The Bytescale catalog on APIs.io includes 1 Spectral governance ruleset.


  Bytescale''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Bytescale Plans Pricing
  plan_count: 6
  slug: bytescale-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Bytescale Rate Limits
  slug: bytescale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Bytescale API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: bytescale-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 30.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.76
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.8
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
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/bytescale/bytescale-2026-06-20T173832.png
security:
- kind: authentication
  name: Bytescale Authentication
  slug: bytescale-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bytescale Domain Security
  slug: bytescale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bytescale
tags:
- File Upload
- Storage
- Image Processing
- CDN
- Media
website: https://www.bytescale.com
---
