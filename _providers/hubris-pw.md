---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Hubris Agentic Access
  operation_count: 28
  slug: hubris-pw-agentic-access
  summary_line: 28 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Audio API from Hubris — 2 operation(s) for audio.
  name: Hubris Audio API
  slug: hubris-pw-audio-api
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Decisions API from Hubris — 1 operation(s) for decisions.
  name: Hubris Decisions API
  slug: hubris-pw-decisions-api
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Embeddings API from Hubris — 1 operation(s) for embeddings.
  name: Hubris Embeddings API
  slug: hubris-pw-embeddings-api
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Images API from Hubris — 1 operation(s) for images.
  name: Hubris Images API
  slug: hubris-pw-images-api
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Integrations API from Hubris — 2 operation(s) for integrations.
  name: Hubris Integrations API
  slug: hubris-pw-integrations-api
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Management API from Hubris — 5 operation(s) for management.
  name: Hubris Management API
  slug: hubris-pw-management-api
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Messages API from Hubris — 1 operation(s) for messages.
  name: Hubris Messages API
  slug: hubris-pw-messages-api
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Metrics API from Hubris — 1 operation(s) for metrics.
  name: Hubris Metrics API
  slug: hubris-pw-metrics-api
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Models API from Hubris — 1 operation(s) for models.
  name: Hubris Models API
  slug: hubris-pw-models-api
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Rerank API from Hubris — 1 operation(s) for rerank.
  name: Hubris Rerank API
  slug: hubris-pw-rerank-api
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Responses API from Hubris — 1 operation(s) for responses.
  name: Hubris Responses API
  slug: hubris-pw-responses-api
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Usage API from Hubris — 1 operation(s) for usage.
  name: Hubris Usage API
  slug: hubris-pw-usage-api
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Videos API from Hubris — 5 operation(s) for videos.
  name: Hubris Videos API
  slug: hubris-pw-videos-api
- baseURL: https://api.hubris.pw
  baseurl_source: declared
  description: The Chat Completions API from Hubris — 1 operation(s) for chat completions.
  name: Hubris Chat Completions API
  slug: hubris-pw-chat-completions-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/hubris-pw/capabilities/hubris-pw-capability-edges.yml
  title: Hubris Business Capability Map
  type: CapabilityMap
  url: capabilities/hubris-pw-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hubris-pw/agentic-access/hubris-pw-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hubris-pw-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hubris-pw/rules/hubris-pw-rules.yml
  title: ''
  type: Spectral
  url: rules/hubris-pw-rules.yml
- group: design
  href: https://artifacts.apis.io/hubris-pw/json-ld/hubris-pw-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hubris-pw-context.jsonld
- group: design
  href: https://artifacts.apis.io/hubris-pw/vocabulary/hubris-pw-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hubris-pw-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hubris-pw/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hubris-pw/data-model/hubris-pw-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hubris-pw-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hubris-pw/changelog/hubris-pw-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hubris-pw-changelog.yml
- group: design
  href: https://artifacts.apis.io/hubris-pw/conventions/hubris-pw-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hubris-pw-conventions.yml
- group: design
  href: https://artifacts.apis.io/hubris-pw/conventions/hubris-pw-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hubris-pw-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hubris-pw/security/hubris-pw-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hubris-pw-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hubris-pw/authentication/hubris-pw-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hubris-pw-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://hubris.pw/docs/api/versioning.mdx
- group: design
  href: https://artifacts.apis.io/hubris-pw/lifecycle/hubris-pw-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hubris-pw-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hubris-pw/errors/hubris-pw-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hubris-pw-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hubris-pw/conformance/hubris-pw-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hubris-pw-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hubris-pw/llms/hubris-pw-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hubris-pw-llms.txt
- group: auth
  href: https://artifacts.apis.io/hubris-pw/well-known/hubris-pw-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hubris-pw-security.txt
- group: agent
  href: https://artifacts.apis.io/hubris-pw/well-known/hubris-pw-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hubris-pw-well-known.yml
- group: other
  href: https://artifacts.apis.io/hubris-pw/hosts/hubris-pw-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hubris-pw-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hubris.pw/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://hubris.pw/status
- group: start
  title: ''
  type: Login
  url: https://hubris.pw/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://hubris.pw/docs/quickstart.mdx
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.hubris.pw`
- group: docs
  title: ''
  type: APIReference
  url: https://hubris.pw/docs/changelog
- group: auth
  href: https://artifacts.apis.io/hubris-pw/scopes/hubris-pw-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hubris-pw-scopes.yml
- group: auth
  href: https://artifacts.apis.io/hubris-pw/security/hubris-pw-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hubris-pw-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hubris-pw/security/hubris-pw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubris-pw-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hubris.pw/
- group: docs
  title: ''
  type: Documentation
  url: https://hubris.pw/docs
- group: company
  title: ''
  type: Blog
  url: https://hubris.pw/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hubris.pw/privacy
created: '2026-11-11'
description: Hubris is a Russian-language gateway to over 600 AI models, including GPT, Claude, Gemini, DeepSeek, and many others, all accessible via a single OpenAI‑compatible API. It offers a unified chat interface for all models, supports payment by Russian cards, SBP, or corporate accounts, and positions itself as a comprehensive AI model hub.
image: https://hubris.pw/opengraph-image?f271196a2a7f8d38
json_schemas:
- name: AnthropicMessagesRequest
  property_count: 15
  slug: hubris-pw-anthropic-messages-request
- name: ChatCompletionRequest
  property_count: 26
  slug: hubris-pw-chat-completion-request
- name: EmbeddingsRequest
  property_count: 5
  slug: hubris-pw-embeddings-request
- name: UsageResponse
  property_count: 8
  slug: hubris-pw-usage-response
- name: VideoJob
  property_count: 6
  slug: hubris-pw-video-job
- name: VideoTranscription
  property_count: 10
  slug: hubris-pw-video-transcription
jsonld:
- class_count: 83
  name: Hubris Pw Context
  property_count: 168
  slug: hubris-pw-context
layout: provider
modified: '2026-11-11'
name: Hubris
nav: Providers
network: true
overview: 'Hubris publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Audio API, Decisions API, Embeddings API, and 11 more. Tagged areas include Artificial Intelligence, Gateways, Models, OpenAI-Compatible, and Russian.


  The Hubris catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hubris'' developer surface includes changelog, authentication, getting-started guide, API reference, documentation, engineering blog, and 27 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Hubris API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 7
  slug: hubris-pw-rules
scopes:
- name: Hubris Scopes
  scope_count: 6
  slug: hubris-pw-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.47
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 45.2
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hubris-pw/hubris-pw-2026-12-08T215336.png
security:
- kind: authentication
  name: Hubris Authentication
  slug: hubris-pw-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hubris Domain Security
  slug: hubris-pw-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hubris Vulnerability Disclosure
  slug: hubris-pw-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: hubris-pw-manage-api-keys
  slug: hubris-pw-manage-api-keys
  url: https://artifacts.apis.io/hubris-pw/skills/hubris-pw-manage-api-keys.md
- name: hubris-pw-manage-bitrix24-connector
  slug: hubris-pw-manage-bitrix24-connector
  url: https://artifacts.apis.io/hubris-pw/skills/hubris-pw-manage-bitrix24-connector.md
slug: hubris-pw
tags:
- Artificial Intelligence
- Gateways
- Models
- OpenAI-Compatible
- Russian
website: https://hubris.pw/
---
