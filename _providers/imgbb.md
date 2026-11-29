---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ImgBB Agentic Access
  operation_count: 2
  slug: imgbb-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.imgbb.com/1
  baseurl_source: declared
  description: The Images API from ImgBB — 1 operation(s) for images.
  name: ImgBB Images API
  slug: imgbb-images-api
artifact_total: 14
collections:
- collection_type: open
  name: ImgBB Image Upload Images API
  slug: open-imgbb-images-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/imgbb/overview
- group: agent
  href: https://artifacts.apis.io/imgbb/agentic-access/imgbb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/imgbb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/imgbb/security/imgbb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgbb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/imgbb/authentication/imgbb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imgbb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://imgbb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.imgbb.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://imgbb.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imgbb.com/page/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imgbb.com/page/privacy_policy
- group: commercial
  href: https://artifacts.apis.io/imgbb/plans/imgbb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imgbb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/imgbb/rate-limits/imgbb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/imgbb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/imgbb/finops/imgbb-finops.yml
  title: ''
  type: FinOps
  url: finops/imgbb-finops.yml
- group: design
  href: https://artifacts.apis.io/imgbb/vocabulary/imgbb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imgbb-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/imgbb/json-ld/imgbb-jsonld.json
  title: ''
  type: JSONLD
  url: json-ld/imgbb-jsonld.json
created: '2026-06-13'
description: ImgBB is a free image hosting and sharing platform with a REST API for uploading images, retrieving shareable links, managing expiration, and accessing image metadata. Supports binary file upload, base64-encoded data, and image URLs up to 32 MB. The API returns direct image links, viewer page URLs, thumbnail URLs, and delete URLs in JSON. No registration is required to use the basic hosting service, but an API key is required for programmatic uploads via the v1 REST API.
examples:
- key_count: 4
  name: Upload Image Base64
  slug: upload-image-base64
- key_count: 4
  name: Upload Image Post
  slug: upload-image-post
- key_count: 4
  name: Upload Image Url
  slug: upload-image-url
finops:
- has_sources: true
  method: generated
  name: ImgBB Finops
  primary_unit: ''
  service_category: ''
  slug: imgbb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/imgbb.png
json_schemas:
- name: ImgBB Upload Request
  property_count: 4
  slug: upload-request
- name: ImgBB Upload Response
  property_count: 3
  slug: upload-response
layout: provider
modified: '2026-06-13'
name: ImgBB
nav: Providers
network: true
overview: 'ImgBB publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Images API. Tagged areas include Image Hosting, Image Upload, File Sharing, Cloud Storage, and Media.


  The ImgBB catalog on APIs.io includes 1 Spectral governance ruleset.


  ImgBB''s developer surface includes authentication, documentation, pricing, and 11 more developer resources.'
plans:
- name: ImgBB Plans Pricing
  plan_count: 4
  slug: imgbb-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: ImgBB Rate Limits
  slug: imgbb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ImgBB — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: imgbb-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.74
  coverage:
    artifact_dirs: 18
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 23.5
    contract_quality: 69.0
    developer_ergonomics: 11.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 32.7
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
    score: 14.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/imgbb/imgbb-2026-06-20T183249.png
security:
- kind: authentication
  name: ImgBB Authentication
  slug: imgbb-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ImgBB Domain Security
  slug: imgbb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imgbb
tags:
- Image Hosting
- Image Upload
- File Sharing
- Cloud Storage
- Media
- REST API
website: https://imgbb.com/
---
