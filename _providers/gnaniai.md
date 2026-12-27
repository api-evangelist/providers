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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Gnani AI services as documented
  name: Gnani AI API
  slug: gnani-ai-api
- baseURL: https://api.vachana.ai/v1
  baseurl_source: declared
  description: Gnaniai API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Gnaniai API
  slug: gnaniai-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/gnaniai/rules/gnaniai-rules.yml
  title: ''
  type: Spectral
  url: rules/gnaniai-rules.yml
- group: design
  href: https://artifacts.apis.io/gnaniai/json-ld/gnaniai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gnaniai-context.jsonld
- group: design
  href: https://artifacts.apis.io/gnaniai/vocabulary/gnaniai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gnaniai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gnaniai/data-model/gnaniai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gnaniai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gnaniai/changelog/gnaniai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gnaniai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/gnaniai/authentication/gnaniai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gnaniai-authentication.yml
- group: design
  href: https://artifacts.apis.io/gnaniai/conformance/gnaniai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gnaniai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gnaniai/llms/gnaniai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gnaniai-llms.txt
- group: agent
  href: https://artifacts.apis.io/gnaniai/llms/gnani-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gnani-llms.txt
- group: other
  href: https://artifacts.apis.io/gnaniai/a2a/gnaniai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gnaniai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gnaniai/well-known/gnaniai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gnaniai-well-known.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gnani.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.gnani.ai/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gnani-ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gnani.ai/api/introduction/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gnani.ai/
- group: other
  href: https://artifacts.apis.io/gnaniai/hosts/gnaniai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gnaniai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gnaniai/vendors/gnaniai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gnaniai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gnaniai/security/gnaniai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gnaniai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gnani.ai
coverage:
  detail: documentation is publicly available at https://docs.gnani.ai/ but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec could be found
  evidence:
  - status: 404
    url: https://docs.gnani.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gnani AI provides a suite of in‑house AI models and an agent platform for voice, WhatsApp and chat interactions. Its offerings include the Evon language model, Prisma speech‑to‑text, Timbre text‑to‑speech and speech‑to‑speech services, which enterprises use for banking, insurance, retail and other customer‑facing use cases.
image: https://cdn.prod.website-files.com/6848bfb15c1067d1b767ceb1/6a9b0a1f245c918d153cc93d_e666448fd2f4b50fe780f8ce45e507ab_OG%20image.png
json_schemas:
- name: PostApiV1TtsInferenceResponse
  property_count: 1
  slug: gnaniai-post-api-v1-tts-inference-response
- name: PostApiV1TtsVoiceCloneEmbeddingsResponse
  property_count: 1
  slug: gnaniai-post-api-v1-tts-voice-clone-embeddings-response
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: gnaniai-post-v1-chat-completions-request
- name: PostV1ChatCompletionsResponse
  property_count: 1
  slug: gnaniai-post-v1-chat-completions-response
jsonld:
- class_count: 4
  name: Gnaniai Context
  property_count: 4
  slug: gnaniai-context
layout: provider
modified: '2026-12-02'
name: Gnaniai
nav: Providers
network: true
overview: 'Gnaniai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Conversational AI, Voice AI, Speech-to-Text, Text-to-Speech, and Language-Model.


  The Gnaniai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gnaniai''s developer surface includes changelog, authentication, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Gnaniai API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: gnaniai-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 17.9
      score: 17.2
      weight: 0.15
    base: 25.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.81
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 25.1
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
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
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gnaniai/gnaniai-2026-12-08T212609.png
security:
- kind: authentication
  name: Gnaniai Authentication
  slug: gnaniai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gnaniai Domain Security
  slug: gnaniai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gnaniai
tags:
- Conversational AI
- Voice AI
- Speech-to-Text
- Text-to-Speech
- Language-Model
- Enterprise AI
- Customer Service
- Sovereign AI
website: https://gnani.ai
---
