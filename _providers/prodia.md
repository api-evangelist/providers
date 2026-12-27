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
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Prodia Agentic Access
  operation_count: 18
  slug: prodia-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.prodia.com/v1
  baseurl_source: declared
  description: List available embeddings
  name: Prodia Embedding Information API
  slug: prodia-embedding-information-api
- baseURL: https://api.prodia.com/v1
  baseurl_source: declared
  description: Image Upscaling API
  name: Prodia Image Upscaling API
  slug: prodia-image-upscaling-api
- baseURL: https://api.prodia.com/v1
  baseurl_source: declared
  description: Retrieve details about submitted jobs/generations
  name: Prodia Job Information API
  slug: prodia-job-information-api
- baseURL: https://api.prodia.com/v1
  baseurl_source: declared
  description: 'List available Loras. General Usage notation inside of a prompt: <lora:LoraName:weight>'
  name: Prodia Lora Information API
  slug: prodia-lora-information-api
- baseURL: https://api.prodia.com/v1
  baseurl_source: declared
  description: List available models
  name: Prodia Model/Checkpoint Information API
  slug: prodia-model-checkpoint-information-api
- baseURL: https://api.prodia.com/v1
  baseurl_source: declared
  description: The Sampler Information API from Prodia, for sampler information.
  name: Prodia Sampler Information API
  slug: prodia-sampler-information-api
- baseURL: https://api.prodia.com/v1
  baseurl_source: declared
  description: Image Generation API
  name: Prodia SD 1.X Image Generation API
  slug: prodia-sd-1-x-image-generation-api
- baseURL: https://api.prodia.com/v1
  baseurl_source: declared
  description: SDXL Generation API
  name: Prodia SDXL Image Generation API
  slug: prodia-sdxl-image-generation-api
- baseURL: https://api.prodia.com/v1
  baseurl_source: declared
  description: List of image enhancing utilities
  name: Prodia Utilities API
  slug: prodia-utilities-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/prodia/agentic-access/prodia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prodia-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/prodia/rules/prodia-rules.yml
  title: ''
  type: Spectral
  url: rules/prodia-rules.yml
- group: design
  href: https://artifacts.apis.io/prodia/json-ld/prodia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prodia-context.jsonld
- group: design
  href: https://artifacts.apis.io/prodia/vocabulary/prodia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prodia-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prodia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prodia/data-model/prodia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prodia-data-model.yml
- group: auth
  href: https://artifacts.apis.io/prodia/authentication/prodia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prodia-authentication.yml
- group: design
  href: https://artifacts.apis.io/prodia/errors/prodia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prodia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prodia/conformance/prodia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prodia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prodia/llms/prodia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prodia-llms.txt
- group: agent
  href: https://artifacts.apis.io/prodia/well-known/prodia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prodia-well-known.yml
- group: other
  href: https://artifacts.apis.io/prodia/hosts/prodia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prodia-hosts.yml
- group: other
  href: https://artifacts.apis.io/prodia/vendors/prodia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prodia-vendors.yml
- group: build
  href: https://artifacts.apis.io/prodia/packages/prodia-packages.yml
  title: ''
  type: SDKs
  url: packages/prodia-packages.yml
- group: build
  href: https://artifacts.apis.io/prodia/packages/prodia-packages.yml
  title: ''
  type: Packages
  url: packages/prodia-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prodia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prodia.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://prodia.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.prodia.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prodialabs
- group: company
  title: ''
  type: Blog
  url: https://blog.prodia.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prodia.com/reference/price/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prodia.com/
- group: auth
  href: https://artifacts.apis.io/prodia/security/prodia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prodia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prodia.com/
created: '2026-12-19'
description: Prodia provides a fast, low‑cost AI video and image generation platform. It offers a range of models for creating high‑quality visual content via a simple API, with pricing aimed at developers and enterprises. Users can test models, compare costs, and integrate generation capabilities directly into their applications, supported by detailed documentation and example guides.
image: https://prodia.com/assets/og.jpg
json_schemas:
- name: ControlNetRequest
  property_count: 18
  slug: prodia-control-net-request
- name: InpaintingRequest
  property_count: 20
  slug: prodia-inpainting-request
- name: Model
  property_count: 0
  slug: prodia-model
- name: SDXLInpaintingRequest
  property_count: 20
  slug: prodia-sdxlinpainting-request
- name: SDXLTransformRequest
  property_count: 14
  slug: prodia-sdxltransform-request
- name: TransformRequest
  property_count: 14
  slug: prodia-transform-request
jsonld:
- class_count: 20
  name: Prodia Context
  property_count: 32
  slug: prodia-context
layout: provider
modified: '2026-12-19'
name: Prodia
nav: Providers
network: true
overview: 'Prodia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Embedding Information API, Image Upscaling API, Job Information API, and 6 more. Tagged areas include Artificial Intelligence, Video Generation, Image Generation, and Platform.


  The Prodia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prodia''s developer surface includes authentication, pricing, engineering blog, API reference, documentation, and 20 more developer resources.'
plans:
- name: Prodia Plans Pricing
  plan_count: 0
  slug: prodia-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Prodia API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 1
  slug: prodia-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.77
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Prodia Authentication
  slug: prodia-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Prodia Domain Security
  slug: prodia-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: prodia-sdxl-image-workflow
  slug: prodia-sdxl-image-workflow
  url: https://artifacts.apis.io/prodia/skills/prodia-sdxl-image-workflow.md
slug: prodia
tags:
- Artificial Intelligence
- Video Generation
- Image Generation
- Platform
website: https://prodia.com/
---
