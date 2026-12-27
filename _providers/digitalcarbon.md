---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: DigitalCarbon Agentic Access
  operation_count: 9
  slug: digitalcarbon-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 2
apis:
- baseURL: https://api.digitalcarbon.ai
  baseurl_source: declared
  description: The Ping API from DigitalCarbon, for ping.
  name: DigitalCarbon Ping API
  slug: digitalcarbon-ping-api
- baseURL: https://api.digitalcarbon.ai
  baseurl_source: declared
  description: The V0 Beta API from DigitalCarbon, for v0 beta.
  name: DigitalCarbon V0 Beta API
  slug: digitalcarbon-v0-beta-api
- baseURL: https://api.digitalcarbon.ai
  baseurl_source: declared
  description: The V1 Beta API from DigitalCarbon, for v1 beta.
  name: DigitalCarbon V1 Beta API
  slug: digitalcarbon-v1-beta-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/digitalcarbon/agentic-access/digitalcarbon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/digitalcarbon-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/digitalcarbon/rules/digitalcarbon-rules.yml
  title: ''
  type: Spectral
  url: rules/digitalcarbon-rules.yml
- group: design
  href: https://artifacts.apis.io/digitalcarbon/json-ld/digitalcarbon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/digitalcarbon-context.jsonld
- group: design
  href: https://artifacts.apis.io/digitalcarbon/vocabulary/digitalcarbon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/digitalcarbon-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/digitalcarbon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/digitalcarbon/data-model/digitalcarbon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/digitalcarbon-data-model.yml
- group: design
  href: https://artifacts.apis.io/digitalcarbon/conventions/digitalcarbon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/digitalcarbon-conventions.yml
- group: operate
  href: https://artifacts.apis.io/digitalcarbon/lifecycle/digitalcarbon-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/digitalcarbon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/digitalcarbon/lifecycle/digitalcarbon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/digitalcarbon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/digitalcarbon/errors/digitalcarbon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/digitalcarbon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/digitalcarbon/conformance/digitalcarbon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/digitalcarbon-conformance.yml
- group: other
  href: https://artifacts.apis.io/digitalcarbon/overlays/digitalcarbon-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/digitalcarbon-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/digitalcarbon/hosts/digitalcarbon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digitalcarbon-hosts.yml
- group: other
  href: https://artifacts.apis.io/digitalcarbon/vendors/digitalcarbon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digitalcarbon-vendors.yml
- group: auth
  href: https://artifacts.apis.io/digitalcarbon/authentication/digitalcarbon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/digitalcarbon-authentication.yml
- group: auth
  href: https://artifacts.apis.io/digitalcarbon/security/digitalcarbon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digitalcarbon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.digitalcarbon.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.digitalcarbon.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.digitalcarbon.ai/docs/v1_beta
- group: operate
  title: ''
  type: Support
  url: mailto:founders@digitalcarbon.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digitalcarbon.ai/policies/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.digitalcarbon.ai/policies/terms
created: '2026-12-15'
description: DigitalCarbon (DigitalCarbon Inc., a Y Combinator-backed company) offers a Gaussian Splatting API and app that transform ordinary smartphone images and videos into immersive, interactive 3D scenes using AI. Use cases it names include product showcases, real estate and immersive tours, e-commerce, destination tourism, drone inspections and digital twins. Its developer API, currently in beta, generates 3D videos from image URLs using template-based rendering, with a v1-beta version and an older v0-beta version slated for deprecation.
image: https://www.digitalcarbon.ai/favicon.ico
json_schemas:
- name: GenerateVideoRequest
  property_count: 7
  slug: digitalcarbon-app-v0-beta-models-generate-video-request
- name: GenerateVideoRequest
  property_count: 2
  slug: digitalcarbon-app-v1-beta-models-generate-video-request
- name: Body_upload_video_result_v0_beta_generate_video__job_id__results_upload_video_post
  property_count: 1
  slug: digitalcarbon-body-upload-video-result-v0-beta-generate-video-job-id-results-upload-video-post
- name: Body_upload_video_result_v1_beta_generate_video__job_id__results_upload_video_post
  property_count: 1
  slug: digitalcarbon-body-upload-video-result-v1-beta-generate-video-job-id-results-upload-video-post
jsonld:
- class_count: 15
  name: Digitalcarbon Context
  property_count: 31
  slug: digitalcarbon-context
layout: provider
modified: '2026-12-15'
name: DigitalCarbon
nav: Providers
network: true
overview: 'DigitalCarbon publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Ping API, V0 Beta API, and V1 Beta API. Tagged areas include Company, Gaussian Splatting, 3D, Artificial Intelligence, and Video Generation.


  The DigitalCarbon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DigitalCarbon''s developer surface includes authentication, documentation, API reference, support, and 18 more developer resources.'
plans:
- name: DigitalCarbon Plans Pricing
  plan_count: 0
  slug: digitalcarbon-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: DigitalCarbon Rate Limits
  slug: digitalcarbon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: DigitalCarbon API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: digitalcarbon-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 17.9
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.61
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -4.7
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 34.3
    discoverability: 66.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DigitalCarbon Authentication
  slug: digitalcarbon-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DigitalCarbon Domain Security
  slug: digitalcarbon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: digitalcarbon-deliver-video-to-url
  slug: digitalcarbon-deliver-video-to-url
  url: https://artifacts.apis.io/digitalcarbon/skills/digitalcarbon-deliver-video-to-url.md
- name: digitalcarbon-generate-3d-video
  slug: digitalcarbon-generate-3d-video
  url: https://artifacts.apis.io/digitalcarbon/skills/digitalcarbon-generate-3d-video.md
slug: digitalcarbon
tags:
- Company
- Gaussian Splatting
- 3D
- Artificial Intelligence
- Video Generation
- Computer Vision
- Digital Twin
website: https://www.digitalcarbon.ai
---
