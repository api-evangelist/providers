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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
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
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Depositphotos Agentic Access
  operation_count: 1
  slug: depositphotos-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 2
apis:
- description: The Enterprise API provides organizations with full content licensing workflows including searching 331M+ assets, licensing items, invoice management, license transfer, complimentary downloads, and AI
  name: Depositphotos Enterprise API
  slug: depositphotos-enterprise-api
- description: The Depositphotos Suite API bundles a graphic design editor, access to the 331M+ stock library, and generative AI tools (AI Assistant, AI Image Generator) into a single integration point for embedding
  name: Depositphotos Suite API
  slug: depositphotos-suite-api
- baseURL: https://api.depositphotos.com
  baseurl_source: declared
  description: The Authentication API from Depositphotos — 1 operation(s) for authentication.
  name: Depositphotos Authentication API
  slug: depositphotos-authentication-api
artifact_total: 21
collections:
- collection_type: open
  name: Depositphotos Enterprise Authentication API
  slug: open-depositphotos-authentication-api
common:
- group: design
  href: https://artifacts.apis.io/depositphotos/rules/depositphotos-rules.yml
  title: ''
  type: Spectral
  url: rules/depositphotos-rules.yml
- group: design
  href: https://artifacts.apis.io/depositphotos/rules/depositphotos-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/depositphotos-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/depositphotos/json-ld/depositphotos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/depositphotos-context.jsonld
- group: design
  href: https://artifacts.apis.io/depositphotos/vocabulary/depositphotos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/depositphotos-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/depositphotos/data-model/depositphotos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/depositphotos-data-model.yml
- group: design
  href: https://artifacts.apis.io/depositphotos/conformance/depositphotos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/depositphotos-conformance.yml
- group: agent
  href: https://artifacts.apis.io/depositphotos/llms/depositphotos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/depositphotos-llms.txt
- group: agent
  href: https://artifacts.apis.io/depositphotos/well-known/depositphotos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/depositphotos-well-known.yml
- group: other
  href: https://artifacts.apis.io/depositphotos/hosts/depositphotos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/depositphotos-hosts.yml
- group: build
  href: https://artifacts.apis.io/depositphotos/integrations/depositphotos-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/depositphotos-integration-edges.yml
- group: start
  title: ''
  type: SignUp
  url: https://depositphotos.com/signup.html?backURL=%2F
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://depositphotos.com/privacy-policy.html
- group: agent
  href: https://artifacts.apis.io/depositphotos/agentic-access/depositphotos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/depositphotos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/depositphotos/security/depositphotos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/depositphotos-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/depositphotos/authentication/depositphotos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/depositphotos-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://depositphotos.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.depositphotos.com/doc/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/depositphotos
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/depositphotos
- group: company
  title: ''
  type: Blog
  url: https://blog.depositphotos.com
- group: commercial
  title: ''
  type: Pricing
  url: https://depositphotos.com/api-plans.html
- group: operate
  title: ''
  type: StatusPage
  url: https://depositphotos.com/status
- group: other
  title: ''
  type: X
  url: https://x.com/depositphotos
- group: commercial
  href: https://artifacts.apis.io/depositphotos/plans/depositphotos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/depositphotos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/depositphotos/rate-limits/depositphotos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/depositphotos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/depositphotos/finops/depositphotos-finops.yml
  title: ''
  type: FinOps
  url: finops/depositphotos-finops.yml
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI or other machine-readable contract found at standard endpoints.
  evidence:
  - status: 404
    url: https://api.depositphotos.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Depositphotos is a stock photo, vector, and video marketplace offering a REST API for searching and downloading images, managing subscriptions, lightboxes, and contributor portfolios. The API supports Partner and Reseller programs, an Enterprise solution with advanced licensing and invoicing, and an AI Suite for generative image creation and graphic editing. All API calls use HTTP GET/POST requests with JSON responses and session-based authentication.
examples:
- key_count: 4
  name: License Item Enterprise
  slug: license-item-enterprise
- key_count: 4
  name: Login Request
  slug: login-request
- key_count: 4
  name: Search Request
  slug: search-request
finops:
- has_sources: false
  method: generated
  name: Depositphotos Finops
  primary_unit: ''
  service_category: ''
  slug: depositphotos-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/depositphotos.png
json_schemas:
- name: APIResponse
  property_count: 6
  slug: api-response
- name: BaseResponse
  property_count: 3
  slug: depositphotos-base-response
- name: MediaItem
  property_count: 22
  slug: media-item
- name: SearchRequest
  property_count: 25
  slug: search-request
jsonld:
- class_count: 1
  name: Depositphotos Context
  property_count: 3
  slug: depositphotos-context
- class_count: 0
  name: Depositphotos Context
  property_count: 0
  slug: depositphotos
layout: provider
modified: '2026-06-13'
name: Depositphotos
nav: Providers
network: true
overview: 'Depositphotos publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Authentication API, and 2 more. Tagged areas include Stock Photos, Image, Video, Vectors, and Media.


  The Depositphotos catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Depositphotos'' developer surface includes signup flow, authentication, documentation, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: Depositphotos Plans Pricing
  plan_count: 6
  slug: depositphotos-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 6
  name: Depositphotos Rate Limits
  slug: depositphotos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Depositphotos — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: depositphotos-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Depositphotos API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: depositphotos-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.43
      facet: regulatory
      mean: 17.9
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.11
  coverage:
    artifact_dirs: 29
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.8
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/depositphotos/depositphotos-2026-06-20T175928.png
security:
- kind: authentication
  name: Depositphotos Authentication
  slug: depositphotos-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Depositphotos Domain Security
  slug: depositphotos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: depositphotos
tags:
- Stock Photos
- Image
- Video
- Vectors
- Media
- Creative Assets
- Generative AI
website: https://depositphotos.com
---
