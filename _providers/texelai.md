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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Texel.ai Agentic Access
  operation_count: 14
  slug: texelai-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 3
apis:
- baseURL: https://api.prod.texel.ai
  baseurl_source: declared
  description: Usage and costs for your API key.
  name: Texel.ai Billing API
  slug: texelai-billing-api-api
- baseURL: https://api.prod.texel.ai
  baseurl_source: declared
  description: Usage and costs for your API key.
  name: Texel.ai Billing API
  slug: texelai-billing-api
- baseURL: https://api.prod.texel.ai
  baseurl_source: declared
  description: Common usage and cost queries.
  name: Texel.ai Billing Examples API
  slug: texelai-billing-examples-api
- baseURL: https://api.prod.texel.ai
  baseurl_source: declared
  description: The Image Generation API from Texel.ai, for image generation.
  name: Texel.ai Image Generation API
  slug: texelai-image-generation-api
- baseURL: https://api.prod.texel.ai
  baseurl_source: declared
  description: Track the progress of submitted jobs.
  name: Texel.ai Status Checks API
  slug: texelai-status-checks-api-api
- baseURL: https://api.prod.texel.ai
  baseurl_source: declared
  description: Track the progress of submitted jobs.
  name: Texel.ai Status Checks API
  slug: texelai-status-checks-api
- baseURL: https://api.prod.texel.ai
  baseurl_source: declared
  description: Checking, waiting for, and debugging jobs.
  name: Texel.ai Status Checks Examples API
  slug: texelai-status-checks-examples-api
- baseURL: https://api.prod.texel.ai
  baseurl_source: declared
  description: The Video Generation API from Texel.ai, for video generation.
  name: Texel.ai Video Generation API
  slug: texelai-video-generation-api
- baseURL: https://api.prod.texel.ai
  baseurl_source: declared
  description: Submit, cancel, and download video jobs.
  name: Texel.ai Video Processing API
  slug: texelai-video-processing-api-api
- baseURL: https://api.prod.texel.ai
  baseurl_source: declared
  description: Submit, cancel, and download video jobs.
  name: Texel.ai Video Processing API
  slug: texelai-video-processing-api
- baseURL: https://api.prod.texel.ai
  baseurl_source: declared
  description: Ready-to-use request bodies for `POST /v1/video_encoder/encode`, each showing the original video next to the API's output.
  name: Texel.ai Video Processing Examples API
  slug: texelai-video-processing-examples-api
artifact_total: 24
common:
- group: build
  href: https://artifacts.apis.io/texelai/integrations/texelai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/texelai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/texelai/agentic-access/texelai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/texelai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/texelai/rules/texelai-rules.yml
  title: ''
  type: Spectral
  url: rules/texelai-rules.yml
- group: design
  href: https://artifacts.apis.io/texelai/json-ld/texelai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/texelai-context.jsonld
- group: design
  href: https://artifacts.apis.io/texelai/vocabulary/texelai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/texelai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/texelai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/texelai/data-model/texelai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/texelai-data-model.yml
- group: design
  href: https://artifacts.apis.io/texelai/conventions/texelai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/texelai-conventions.yml
- group: design
  href: https://artifacts.apis.io/texelai/lifecycle/texelai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/texelai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/texelai/errors/texelai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/texelai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/texelai/conformance/texelai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/texelai-conformance.yml
- group: other
  href: https://artifacts.apis.io/texelai/hosts/texelai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/texelai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/texelai/authentication/texelai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/texelai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/texelai/security/texelai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/texelai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://texel.ai
- group: docs
  title: ''
  type: APIReference
  url: https://api.prod.texel.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://texel.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://texel.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://texel.ai/blog/feed/
- group: start
  title: ''
  type: SignUp
  url: https://texel.ai/accounts/signup/
- group: start
  title: ''
  type: Login
  url: https://texel.ai/accounts/login/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/texel-ai
created: '2026-12-24'
description: 'Texel.ai is a Y Combinator (Winter 2023) company that runs GPU-accelerated media processing APIs for developers. Its Texel API accepts JSON jobs that point at your media and processes them asynchronously on cloud GPUs: FFmpeg filter-graph video editing and transcoding with NVENC hardware encoding, AI enhancement filters such as eye contact correction and studio voice, lip-syncing a speaker to a new audio track, Stable Diffusion style image and video generation, and itemized usage and billing reports. Jobs return an ID immediately and report progress through status endpoints or a callback URL. Texel powers Kapwing''s auto lip sync feature.'
image: https://texel.ai/static/images/favicons/favicon-96x96.png
json_schemas:
- name: EncoderRequest
  property_count: 14
  slug: texelai-encoder-request
- name: InferenceRequest
  property_count: 5
  slug: texelai-inference-request
- name: LipsyncRequest
  property_count: 7
  slug: texelai-lipsync-request
- name: UsageResponse
  property_count: 13
  slug: texelai-usage-response
jsonld:
- class_count: 16
  name: Texelai Context
  property_count: 81
  slug: texelai-context
layout: provider
modified: '2026-12-24'
name: Texel.ai
nav: Providers
network: true
overview: 'Texel.ai publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Billing API, Billing Examples API, and 9 more. Tagged areas include Media Generation, AI APIs, Image Processing, Video Processing, and Audio Processing.


  The Texel.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Texel.ai''s developer surface includes authentication, API reference, documentation, engineering blog, signup flow, and 17 more developer resources.'
plans:
- name: Texel.ai Plans Pricing
  plan_count: 0
  slug: texelai-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Texel.ai Rate Limits
  slug: texelai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Texel.ai API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: texelai-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.1
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 64.3
    developer_ergonomics: 32.0
    discoverability: 71.4
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 62.5
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Texel.ai Authentication
  slug: texelai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Texel.ai Domain Security
  slug: texelai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: texelai-encode-video
  slug: texelai-encode-video
  url: https://artifacts.apis.io/texelai/skills/texelai-encode-video.md
- name: texelai-lipsync-video
  slug: texelai-lipsync-video
  url: https://artifacts.apis.io/texelai/skills/texelai-lipsync-video.md
slug: texelai
tags:
- Media Generation
- AI APIs
- Image Processing
- Video Processing
- Audio Processing
- Y Combinator
website: https://texel.ai
---
