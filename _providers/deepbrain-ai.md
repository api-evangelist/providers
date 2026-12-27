---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    operation_distinctiveness: mostly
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
- description: API documentation is hosted at https://docs.aistudios.com/ but no OpenAPI or other machine-readable contract was found.
  name: DeepBrain AI API
  slug: deepbrain-ai-api-2
- baseURL: https://app.aistudios.com
  baseurl_source: declared
  description: DeepBrain AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: DeepBrain AI API
  slug: deepbrain-ai-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/deepbrain-ai/plans/deepbrain-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deepbrain-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/deepbrain-ai/rules/deepbrain-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/deepbrain-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/deepbrain-ai/json-ld/deepbrain-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deepbrain-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/deepbrain-ai/vocabulary/deepbrain-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deepbrain-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/deepbrain-ai/data-model/deepbrain-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deepbrain-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/deepbrain-ai/changelog/deepbrain-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/deepbrain-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/deepbrain-ai/authentication/deepbrain-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deepbrain-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/deepbrain-ai/conformance/deepbrain-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deepbrain-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/deepbrain-ai/llms/deepbrain-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepbrain-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/deepbrain-ai/well-known/deepbrain-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deepbrain-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/deepbrain-ai/well-known/deepbrain-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deepbrain-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/deepbrain-ai/hosts/deepbrain-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepbrain-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/deepbrain-ai/vendors/deepbrain-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepbrain-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aistudios.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.aistudios.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aistudios.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aistudios.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.aistudios.com/solutions/news
- group: start
  title: ''
  type: Login
  url: https://app.aistudios.com/auth/signin
- group: company
  title: ''
  type: Blog
  url: https://www.aistudios.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aistudios.com/1.3.x/aihuman/android-sdk/aiplayer/setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aistudios.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.deepbrain.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/deepbrain-ai/security/deepbrain-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepbrain-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aistudios.com/
coverage:
  checked: '2026-11-30'
  detail: Documentation is public at https://docs.aistudios.com/ but provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files.
  evidence:
  - status: 404
    url: https://docs.aistudios.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: DeepBrain AI provides the AI Studios platform, which enables businesses and educators to create videos using realistic AI avatars, AI‑generated dubbing in 70+ languages, and interactive conversational avatars. The service includes tools for text‑to‑video, product‑to‑video, and SCORM‑compatible training video creation, as well as deep‑fake detection and enterprise‑grade security features.
image: https://cdn.prod.website-files.com/63da3362f67ed6f71c9489c1/69047f747c871f4cbc58dffb_og_AIStudios.jpg
json_schemas:
- name: GetApiOdinEditorProgressKeyResponse
  property_count: 2
  slug: deepbrain-ai-get-api-odin-editor-progress-key-response
- name: GetApiOdinEditorProjectKeyResponse
  property_count: 5
  slug: deepbrain-ai-get-api-odin-editor-project-key-response
- name: GetApiOdinV3EditorProgressKeyResponse
  property_count: 2
  slug: deepbrain-ai-get-api-odin-v3-editor-progress-key-response
- name: GetApiOdinV3EditorProjectKeyResponse
  property_count: 17
  slug: deepbrain-ai-get-api-odin-v3-editor-project-key-response
- name: PostApiOdinV3EditorProjectRequest
  property_count: 3
  slug: deepbrain-ai-post-api-odin-v3-editor-project-request
- name: PostApiOdinV3SimpleAudioRequest
  property_count: 3
  slug: deepbrain-ai-post-api-odin-v3-simple-audio-request
jsonld:
- class_count: 6
  name: Deepbrain Ai Context
  property_count: 30
  slug: deepbrain-ai-context
layout: provider
modified: '2026-11-30'
name: DeepBrain AI
nav: Providers
network: true
overview: 'DeepBrain AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Avatars, Video Generation, AI Dubbing, Interactive Avatar, and Deepfake Detection.


  The DeepBrain AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DeepBrain AI''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: DeepBrain AI Plans Pricing
  plan_count: 4
  slug: deepbrain-ai-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: DeepBrain AI API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: deepbrain-ai-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 17.9
      score: 24.5
      weight: 0.15
    base: 45.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.99
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DeepBrain AI Authentication
  slug: deepbrain-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DeepBrain AI Domain Security
  slug: deepbrain-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: deepbrain-ai
tags:
- AI Avatars
- Video Generation
- AI Dubbing
- Interactive Avatar
- Deepfake Detection
- Enterprise AI Studio
- SCORM Training
website: https://www.aistudios.com/
---
