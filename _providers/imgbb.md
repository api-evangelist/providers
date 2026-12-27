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
    agent_skills: documented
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
  score: 29.9
  scored_at: '2026-12-26'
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
artifact_total: 17
collections:
- collection_type: open
  name: ImgBB Image Upload Images API
  slug: open-imgbb-images-api
common:
- group: agent
  href: https://artifacts.apis.io/imgbb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imgbb.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imgbb.com/privacy
- group: design
  href: https://artifacts.apis.io/imgbb/rules/imgbb-rules.yml
  title: ''
  type: Spectral
  url: rules/imgbb-rules.yml
- group: design
  href: https://artifacts.apis.io/imgbb/rules/imgbb-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/imgbb-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/imgbb/json-ld/imgbb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/imgbb-context.jsonld
- group: design
  href: https://artifacts.apis.io/imgbb/data-model/imgbb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imgbb-data-model.yml
- group: design
  href: https://artifacts.apis.io/imgbb/errors/imgbb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/imgbb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/imgbb/conformance/imgbb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imgbb-conformance.yml
- group: other
  href: https://artifacts.apis.io/imgbb/hosts/imgbb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imgbb-hosts.yml
- group: build
  href: https://artifacts.apis.io/imgbb/integrations/imgbb-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/imgbb-integration-edges.yml
- group: start
  title: ''
  type: Login
  url: https://imgbb.com/login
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
coverage:
  checked: '2026-12-09'
  detail: Provider's API endpoint returns HTML pages for openapi.json and openapi.yaml, no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://api.imgbb.com/openapi.json
  - status: 200
    url: https://api.imgbb.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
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
jsonld:
- class_count: 5
  name: Imgbb Context
  property_count: 25
  slug: imgbb-context
layout: provider
modified: '2026-06-13'
name: ImgBB
nav: Providers
network: true
overview: 'ImgBB publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Images API. Tagged areas include Image Hosting, Image Upload, File Sharing, Cloud Storage, and Media.


  The ImgBB catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  ImgBB''s developer surface includes authentication, documentation, pricing, and 21 more developer resources.'
plans:
- name: ImgBB Plans Pricing
  plan_count: 4
  slug: imgbb-plans-pricing
random_paper: 33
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
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: ImgBB API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: imgbb-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.06
  coverage:
    artifact_dirs: 28
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 77.1
    developer_ergonomics: 2.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
skill_count: 1
skills:
- name: imgbb-upload-image
  slug: imgbb-upload-image
  url: https://artifacts.apis.io/imgbb/skills/imgbb-upload-image.md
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
