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
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CometAPI Agentic Access
  operation_count: 1
  slug: cometapi-agentic-access
  summary_line: 1 operation
api_count: 2
apis:
- baseURL: https://api.cometapi.com/v1
  baseurl_source: declared
  description: List of supported models routable by CometAPI.
  name: CometAPI Models API
  slug: cometapi-models-api
- baseURL: https://api.cometapi.com/v1
  baseurl_source: declared
  description: Speech synthesis, transcription, and translation.
  name: CometAPI Audio API
  slug: cometapi-audio-api
- baseURL: https://api.cometapi.com/v1
  baseurl_source: declared
  description: Vector embeddings for retrieval and similarity.
  name: CometAPI Embeddings API
  slug: cometapi-embeddings-api
- baseURL: https://api.cometapi.com/v1
  baseurl_source: declared
  description: Text-to-image and image-to-image generation.
  name: CometAPI Images API
  slug: cometapi-images-api
- baseURL: https://api.cometapi.com/v1
  baseurl_source: declared
  description: Text-to-video, image-to-video, and video extension.
  name: CometAPI Video API
  slug: cometapi-video-api
- baseURL: https://api.cometapi.com/v1
  baseurl_source: declared
  description: Chat completions across LLM providers.
  name: CometAPI Chat Completions API
  slug: cometapi-chat-completions-api
artifact_total: 25
collections:
- collection_type: open
  name: CometAPI Unified Audio API
  slug: open-cometapi-audio-api
- collection_type: open
  name: CometAPI Unified Audio Chat API
  slug: open-cometapi-chat-api
- collection_type: open
  name: CometAPI Unified Audio Embeddings API
  slug: open-cometapi-embeddings-api
- collection_type: open
  name: CometAPI Unified Audio Images API
  slug: open-cometapi-images-api
- collection_type: open
  name: CometAPI Unified Audio Models API
  slug: open-cometapi-models-api
- collection_type: open
  name: CometAPI Unified API
  slug: open-cometapi-unified-api
- collection_type: open
  name: CometAPI Unified Audio Video API
  slug: open-cometapi-video-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cometapi.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.cometapi.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cometapi.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cometapi.com/pricing/
- group: agent
  href: https://artifacts.apis.io/cometapi/well-known/cometapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cometapi-well-known.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://apidoc.cometapi.com/overview/quick-start
- group: design
  href: https://artifacts.apis.io/cometapi/rules/cometapi-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cometapi-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cometapi/vocabulary/cometapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cometapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cometapi/data-model/cometapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cometapi-data-model.yml
- group: build
  href: https://artifacts.apis.io/cometapi/cli/cometapi-cli.yml
  title: ''
  type: CLI
  url: cli/cometapi-cli.yml
- group: design
  href: https://artifacts.apis.io/cometapi/conformance/cometapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cometapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cometapi/llms/cometapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cometapi-llms.txt
- group: other
  href: https://artifacts.apis.io/cometapi/a2a/cometapi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cometapi-a2a.yml
- group: other
  href: https://artifacts.apis.io/cometapi/hosts/cometapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cometapi-hosts.yml
- group: build
  href: https://artifacts.apis.io/cometapi/integrations/cometapi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cometapi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cometapi/vendors/cometapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cometapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/cometapi/packages/cometapi-packages.yml
  title: ''
  type: SDKs
  url: packages/cometapi-packages.yml
- group: build
  href: https://artifacts.apis.io/cometapi/packages/cometapi-packages.yml
  title: ''
  type: Packages
  url: packages/cometapi-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cometapi.com/status/models
- group: start
  title: ''
  type: Sandbox
  url: https://www.cometapi.com/console
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.cometapi.com`
- group: docs
  title: ''
  type: APIReference
  url: https://apidoc.cometapi.com
- group: other
  href: https://artifacts.apis.io/cometapi/capabilities/cometapi-capability-edges.yml
  title: CometAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/cometapi-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/cometapi/plans/cometapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cometapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cometapi/rate-limits/cometapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cometapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cometapi/finops/cometapi-finops.yml
  title: ''
  type: FinOps
  url: finops/cometapi-finops.yml
- group: agent
  href: https://artifacts.apis.io/cometapi/agentic-access/cometapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cometapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cometapi/security/cometapi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cometapi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cometapi/security/cometapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cometapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cometapi/authentication/cometapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cometapi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CometAPI-dev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cometapi
- group: company
  title: ''
  type: Website
  url: https://www.cometapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidoc.cometapi.com/
- group: design
  href: https://artifacts.apis.io/cometapi/json-ld/cometapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cometapi-context.jsonld
- group: docs
  href: https://artifacts.apis.io/cometapi/json-schema/cometapi-chat-completion-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cometapi-chat-completion-schema.json
- group: design
  href: https://artifacts.apis.io/cometapi/rules/cometapi-rules.yml
  title: ''
  type: Spectral
  url: rules/cometapi-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://www.cometapi.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.cometapi.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cometapi-dev/integrations
created: '2026-03-16'
description: CometAPI is an AI API aggregator that consolidates access to 500+ models from multiple providers (OpenAI, Anthropic, Google, xAI, DeepSeek, Alibaba, and more) behind a single OpenAI-compatible REST surface. It supports chat completions, embeddings, image generation, text-to-video and image-to-video, speech synthesis, and audio transcription. CometAPI positions itself as a drop-in replacement for the OpenAI SDK (changing only the base URL and key), with pay-as-you-go pricing reportedly 20-40% cheaper than direct vendor rates, sub-400ms median latency, and 99.9% service availability.
finops:
- has_sources: false
  method: generated
  name: CometAPI Finops
  primary_unit: request
  service_category: API
  slug: cometapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cometapi.png
json_schemas:
- name: CometAPI Chat Completion Response
  property_count: 6
  slug: cometapi-chat-completion
- name: Pricing
  property_count: 5
  slug: cometapi-pricing
jsonld:
- class_count: 0
  name: Cometapi Context
  property_count: 4
  slug: cometapi-context
layout: provider
modified: '2026-05-19'
name: CometAPI
nav: Providers
network: true
overview: 'CometAPI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Models API, Audio API, Embeddings API, and 3 more. Tagged areas include Artificial Intelligence, Aggregator, Audio, Chat, and Embeddings.


  The CometAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  CometAPI''s developer surface includes support, pricing, getting-started guide, CLI, sandbox, API reference, authentication, and 33 more developer resources.'
plans:
- name: CometAPI Plans Pricing
  plan_count: 3
  slug: cometapi-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: CometAPI Rate Limits
  slug: cometapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CometAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cometapi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: CometAPI API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 3
  slug: cometapi-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 17.9
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.8
  coverage:
    artifact_dirs: 31
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 69.1
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cometapi/cometapi-2026-06-20T174808.png
security:
- kind: authentication
  name: CometAPI Authentication
  slug: cometapi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CometAPI Domain Security
  slug: cometapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CometAPI Trust Center
  slug: cometapi-trust-center
  summary_line: trust center published
slug: cometapi
tags:
- Artificial Intelligence
- Aggregator
- Audio
- Chat
- Embeddings
- Generative AI
- Image
- LLM
- Multi-Model
- OpenAI-Compatible
- Video
website: https://www.cometapi.com/
---
