---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-20'
api_count: 2
apis:
- description: Marketplace API for text, image, video, audio models compatible with OpenAI and Anthropic.
  name: MartLLM API
  slug: martllm-api-2
- baseURL: https://api.martllm.com
  baseurl_source: declared
  description: MartLLM API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: MartLLM API
  slug: martllm-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/martllm/rules/martllm-rules.yml
  title: ''
  type: Spectral
  url: rules/martllm-rules.yml
- group: design
  href: https://artifacts.apis.io/martllm/json-ld/martllm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/martllm-context.jsonld
- group: design
  href: https://artifacts.apis.io/martllm/vocabulary/martllm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/martllm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/martllm/data-model/martllm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/martllm-data-model.yml
- group: operate
  href: https://artifacts.apis.io/martllm/changelog/martllm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/martllm-changelog.yml
- group: design
  href: https://artifacts.apis.io/martllm/conformance/martllm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/martllm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/martllm/llms/martllm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/martllm-llms.txt
- group: agent
  href: https://artifacts.apis.io/martllm/well-known/martllm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/martllm-well-known.yml
- group: other
  href: https://artifacts.apis.io/martllm/hosts/martllm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/martllm-hosts.yml
- group: other
  href: https://artifacts.apis.io/martllm/vendors/martllm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/martllm-vendors.yml
- group: build
  href: https://artifacts.apis.io/martllm/packages/martllm-packages.yml
  title: ''
  type: SDKs
  url: packages/martllm-packages.yml
- group: build
  href: https://artifacts.apis.io/martllm/packages/martllm-packages.yml
  title: ''
  type: Packages
  url: packages/martllm-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://martllm.com/status
- group: start
  title: ''
  type: Login
  url: https://martllm.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://martllm.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://martllm.com/docs/changelog
- group: auth
  href: https://artifacts.apis.io/martllm/security/martllm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/martllm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://martllm.com
- group: docs
  title: ''
  type: Documentation
  url: https://martllm.com/openapi.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://martllm.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://martllm.com/llm-api-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://martllm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://martllm.com/privacy
created: '2026-12-15'
description: MartLLM operates a marketplace for cheap large language model, image, video and audio APIs, offering OpenAI and Anthropic compatible endpoints. Users obtain a single API key to access a variety of models from multiple providers, with pay‑per‑use pricing and no charge for failed requests. The platform emphasizes rapid onboarding, transparent pricing, and a credit system that never expires, targeting developers seeking affordable AI inference across text, vision and audio domains.
image: https://martllm.com/og/home.png?v=1s7e4
json_schemas:
- name: GetV1ModelsKlingKling40ReferenceToVideoResponse
  property_count: 2
  slug: martllm-get-v1-models-kling-kling40-reference-to-video-response
- name: GetV1ModelsSandAiMagi2ReferenceToVideoResponse
  property_count: 3
  slug: martllm-get-v1-models-sand-ai-magi2-reference-to-video-response
- name: GetV1ModelsViduViduQ4ReferenceToVideoResponse
  property_count: 3
  slug: martllm-get-v1-models-vidu-vidu-q4-reference-to-video-response
- name: GetV1VideoGenerationsJobidResponse
  property_count: 4
  slug: martllm-get-v1-video-generations-jobid-response
- name: PostPhotoJpgRequest
  property_count: 5
  slug: martllm-post-photo-jpg-request
- name: PostV1VideoGenerationsRequest
  property_count: 5
  slug: martllm-post-v1-video-generations-request
jsonld:
- class_count: 8
  name: Martllm Context
  property_count: 13
  slug: martllm-context
layout: provider
modified: '2026-12-15'
name: MartLLM
nav: Providers
network: true
overview: 'MartLLM is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Marketplace, LLM, Video Generation, Image-to-Video, and Audio.


  The MartLLM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MartLLM''s developer surface includes changelog, getting-started guide, API reference, documentation, pricing, and 18 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: MartLLM API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: martllm-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 17.9
      score: 17.7
      weight: 0.15
    base: 36.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.95
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.7
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MartLLM Domain Security
  slug: martllm-domain-security
  summary_line: TLSv1.3 · DMARC
slug: martllm
tags:
- API Marketplace
- LLM
- Video Generation
- Image-to-Video
- Audio
- Video
- Developers
- Creators
website: https://martllm.com
---
