---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for Hermosso visual AI studio
  name: Hermosso API
  slug: hermosso-api
- description: 'Hermosso API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Hermosso API
  slug: hermosso-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/hermosso-com/capabilities/hermosso-com-capability-edges.yml
  title: Hermosso Business Capability Map
  type: CapabilityMap
  url: capabilities/hermosso-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/hermosso-com/plans/hermosso-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hermosso-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hermosso-com/rules/hermosso-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hermosso-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hermosso-com/json-ld/hermosso-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hermosso-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hermosso-com/vocabulary/hermosso-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hermosso-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hermosso-com/data-model/hermosso-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hermosso-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/hermosso-com/conformance/hermosso-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hermosso-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hermosso-com/llms/hermosso-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hermosso-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hermosso-com/hosts/hermosso-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hermosso-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hermosso-com/vendors/hermosso-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hermosso-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hermosso-com/security/hermosso-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hermosso-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hermosso.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hermosso.com/docs/api
- group: company
  title: ''
  type: Blog
  url: https://hermosso.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hermosso.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hermosso.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hermosso.com/privacy
coverage:
  checked: '2026-11-11'
  detail: API documentation page renders via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://hermosso.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: Hermosso (formerly Photomyself) is an all‑in‑one AI visual studio offering image and video generation across multiple models and engines. It provides tools for photo‑to‑video, editing, restoration, and upscaling, with credit‑based pricing and personal AI photoshoots from selfies. The platform targets creators seeking AI‑powered content creation.
image: https://hermosso.com/examples/hero-wide.jpg
json_schemas:
- name: PostApiV1ImagesExtendRequest
  property_count: 2
  slug: hermosso-com-post-api-v1-images-extend-request
- name: PostApiV1ImagesGenerateRequest
  property_count: 5
  slug: hermosso-com-post-api-v1-images-generate-request
- name: PostApiV1VideosAnimateRequest
  property_count: 3
  slug: hermosso-com-post-api-v1-videos-animate-request
- name: PostApiV1VideosGenerateRequest
  property_count: 4
  slug: hermosso-com-post-api-v1-videos-generate-request
- name: PostApiV1VideosUpscaleRequest
  property_count: 3
  slug: hermosso-com-post-api-v1-videos-upscale-request
- name: PostMcpResponse
  property_count: 3
  slug: hermosso-com-post-mcp-response
jsonld:
- class_count: 14
  name: Hermosso Com Context
  property_count: 16
  slug: hermosso-com-context
layout: provider
modified: '2026-11-11'
name: Hermosso
nav: Providers
network: true
overview: 'Hermosso is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Visual Studio, Image Generation, Video Generation, and Creators.


  The Hermosso catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hermosso''s developer surface includes documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Hermosso Plans Pricing
  plan_count: 12
  slug: hermosso-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Hermosso API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: hermosso-com-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 17.9
      score: 15.3
      weight: 0.15
    base: 30.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.7
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hermosso-com/hermosso-com-2026-12-08T214439.png
security:
- kind: domain-security
  name: Hermosso Domain Security
  slug: hermosso-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hermosso-com
tags:
- Artificial Intelligence
- Visual Studio
- Image Generation
- Video Generation
- Creators
website: https://hermosso.com/
---
