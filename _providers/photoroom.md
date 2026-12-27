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
    operation_distinctiveness: false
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
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Photoroom Agentic Access
  operation_count: 7
  slug: photoroom-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://image-api.photoroom.com
  baseurl_source: declared
  description: The Account API from Photoroom — 2 operation(s) for account.
  name: Photoroom Account API
  slug: photoroom-account-api
- baseURL: https://image-api.photoroom.com
  baseurl_source: declared
  description: The Edit API from Photoroom — 1 operation(s) for edit.
  name: Photoroom Edit API
  slug: photoroom-edit-api
- baseURL: https://image-api.photoroom.com
  baseurl_source: declared
  description: The Render API from Photoroom — 1 operation(s) for render.
  name: Photoroom Render API
  slug: photoroom-render-api
- baseURL: https://image-api.photoroom.com
  baseurl_source: declared
  description: The Segment API from Photoroom — 1 operation(s) for segment.
  name: Photoroom Segment API
  slug: photoroom-segment-api
artifact_total: 16
collections:
- collection_type: open
  name: Photoroom Account API
  slug: open-photoroom-account-api
- collection_type: open
  name: Photoroom Account Edit API
  slug: open-photoroom-edit-api
- collection_type: open
  name: Photoroom Account Render API
  slug: open-photoroom-render-api
- collection_type: open
  name: Photoroom Account Segment API
  slug: open-photoroom-segment-api
- collection_type: open
  name: Photoroom API
  slug: open-photoroom
common:
- group: company
  title: ''
  type: Blog
  url: https://www.photoroom.com/blog
- group: agent
  href: https://artifacts.apis.io/photoroom/agentic-access/photoroom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/photoroom-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/photoroom/security/photoroom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photoroom-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/photoroom/authentication/photoroom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/photoroom-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Photoroom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/photoroom
- group: company
  title: ''
  type: Website
  url: https://www.photoroom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.photoroom.com/
- group: docs
  href: https://artifacts.apis.io/photoroom/openapi/_original/photoroom-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/photoroom-openapi.yml
- group: commercial
  href: https://artifacts.apis.io/photoroom/plans/photoroom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/photoroom-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/photoroom/rate-limits/photoroom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/photoroom-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/photoroom/finops/photoroom-finops.yml
  title: ''
  type: FinOps
  url: finops/photoroom-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.photoroom.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.photoroom.com/llms.txt
created: '2026-05-08'
description: Photoroom is an AI image editing platform with strong background removal and e-commerce-style product photo generation. Public APIs include the Remove Background API and the Image Editing API (Plus plan), with specialized endpoints for PhotoFix, Reposition, Product Beautifier, Analyze QA, Image to Video, Photo Composition, Virtual Model, Flat Lay, and Ghost Mannequin. OpenAPI spec is published.
finops:
- has_sources: true
  method: generated
  name: Photoroom Finops
  primary_unit: ''
  service_category: AI
  slug: photoroom-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/photoroom.png
layout: provider
modified: '2026-10-06'
name: Photoroom
nav: Providers
network: true
overview: 'Photoroom publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Edit API, Render API, and 1 more. Tagged areas include Artificial Intelligence, Image Editing, Background Removal, E-Commerce, and Visual.


  The Photoroom catalog on APIs.io includes 1 Spectral governance ruleset.


  Photoroom''s developer surface includes engineering blog, authentication, documentation, and 11 more developer resources.'
plans:
- name: Photoroom Plans Pricing
  plan_count: 5
  slug: photoroom-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Photoroom Rate Limits
  slug: photoroom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Photoroom API Rules
  rule_count: 63
  severity_counts:
    error: 56
    hint: 0
    info: 5
    warn: 2
  slug: photoroom-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.36
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 32.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/photoroom/photoroom-2026-06-20T191651.png
security:
- kind: authentication
  name: Photoroom Authentication
  slug: photoroom-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Photoroom Domain Security
  slug: photoroom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: photoroom
tags:
- Artificial Intelligence
- Image Editing
- Background Removal
- E-Commerce
- Visual
website: https://www.photoroom.com/
---
