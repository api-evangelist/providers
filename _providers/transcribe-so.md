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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Transcribe.so Agentic Access
  operation_count: 37
  slug: transcribe-so-agentic-access
  summary_line: 37 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://transcribe.so
  baseurl_source: declared
  description: User account, wallet balance, navigation links.
  name: Transcribe.so Account API
  slug: transcribe-so-account-api
- baseURL: https://transcribe.so
  baseurl_source: declared
  description: 'Hosted captioned clip renders of a completed transcription, up to 60 s per clip (180 s where enabled). Outputs: `audiogram` (default: audio segment over a generated background with word-by-word captio'
  name: Transcribe.so Clips API
  slug: transcribe-so-clips-api
- baseURL: https://transcribe.so
  baseurl_source: declared
  description: The transcription capability catalog and pricing.
  name: Transcribe.so Pipelines API
  slug: transcribe-so-pipelines-api
- baseURL: https://transcribe.so
  baseurl_source: declared
  description: Preview cost before committing.
  name: Transcribe.so Quotes API
  slug: transcribe-so-quotes-api
- baseURL: https://transcribe.so
  baseurl_source: declared
  description: Live microphone transcription sessions (internal beta).
  name: Transcribe.so Realtime API
  slug: transcribe-so-realtime-api
- baseURL: https://transcribe.so
  baseurl_source: declared
  description: Submit, list, fetch, delete, retry transcriptions.
  name: Transcribe.so Transcriptions API
  slug: transcribe-so-transcriptions-api
- baseURL: https://transcribe.so
  baseurl_source: declared
  description: Segment-by-segment translation of a completed transcript into another language. Free, with per-plan limits per transcription and per day.
  name: Transcribe.so Translations API
  slug: transcribe-so-translations-api
- baseURL: https://transcribe.so
  baseurl_source: declared
  description: 'Two upload modes: short-lived presigned S3 PUT for one-shot uploads, or resumable tusd uploads for large files / flaky networks.'
  name: Transcribe.so Uploads API
  slug: transcribe-so-uploads-api
- baseURL: https://transcribe.so
  baseurl_source: declared
  description: Register and manage webhook delivery URLs.
  name: Transcribe.so Webhooks API
  slug: transcribe-so-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Transcribe So Webhooks
  slug: transcribe-so-webhooks
common:
- group: other
  href: https://artifacts.apis.io/transcribe-so/capabilities/transcribe-so-capability-edges.yml
  title: Transcribe.so Business Capability Map
  type: CapabilityMap
  url: capabilities/transcribe-so-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/transcribe-so/agentic-access/transcribe-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transcribe-so-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/transcribe-so/plans/transcribe-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transcribe-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/transcribe-so/rules/transcribe-so-rules.yml
  title: ''
  type: Spectral
  url: rules/transcribe-so-rules.yml
- group: design
  href: https://artifacts.apis.io/transcribe-so/json-ld/transcribe-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transcribe-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/transcribe-so/vocabulary/transcribe-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transcribe-so-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/transcribe-so/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/transcribe-so/asyncapi/transcribe-so-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/transcribe-so-webhooks.yml
- group: design
  href: https://artifacts.apis.io/transcribe-so/data-model/transcribe-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transcribe-so-data-model.yml
- group: design
  href: https://artifacts.apis.io/transcribe-so/conventions/transcribe-so-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/transcribe-so-conventions.yml
- group: design
  href: https://artifacts.apis.io/transcribe-so/conventions/transcribe-so-conventions.yml
  title: ''
  type: Conventions
  url: conventions/transcribe-so-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://transcribe.so/privacy-policy
- group: design
  href: https://artifacts.apis.io/transcribe-so/errors/transcribe-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transcribe-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transcribe-so/conformance/transcribe-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transcribe-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transcribe-so/llms/transcribe-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transcribe-so-llms.txt
- group: auth
  href: https://artifacts.apis.io/transcribe-so/well-known/transcribe-so-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transcribe-so-security.txt
- group: agent
  href: https://artifacts.apis.io/transcribe-so/well-known/transcribe-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transcribe-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/transcribe-so/hosts/transcribe-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transcribe-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/transcribe-so/vendors/transcribe-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transcribe-so-vendors.yml
- group: build
  href: https://artifacts.apis.io/transcribe-so/packages/transcribe-so-packages.yml
  title: ''
  type: SDKs
  url: packages/transcribe-so-packages.yml
- group: build
  href: https://artifacts.apis.io/transcribe-so/packages/transcribe-so-packages.yml
  title: ''
  type: Packages
  url: packages/transcribe-so-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transcribe.so/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://transcribe.so/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transcribe.so/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://transcribe.so/pricing
- group: start
  title: ''
  type: Login
  url: https://transcribe.so/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://transcribe.so/developers
- group: company
  title: ''
  type: Blog
  url: https://transcribe.so/blog
- group: docs
  title: ''
  type: APIReference
  url: https://transcribe.so/developers/docs
- group: auth
  href: https://artifacts.apis.io/transcribe-so/scopes/transcribe-so-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/transcribe-so-scopes.yml
- group: auth
  href: https://artifacts.apis.io/transcribe-so/authentication/transcribe-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transcribe-so-authentication.yml
- group: auth
  href: https://artifacts.apis.io/transcribe-so/security/transcribe-so-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/transcribe-so-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transcribe-so/security/transcribe-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcribe-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transcribe.so/
created: '2026-11-26'
description: Transcribe.so provides AI‑powered speech‑to‑text and transcription services that turn audio and video recordings into searchable, timestamped text. Users can upload files or paste links, then retrieve full transcripts, speaker diarization, subtitles, and highlights via a simple HTTP API, MCP server, or integrated ChatGPT and Claude plugins. The platform supports multiple languages, offers free tiers, and includes paid plans with per‑minute billing, targeting professionals, students, journalists, and enterprises.
image: https://transcribe.so/opengraph-image?v=18
json_schemas:
- name: Clip
  property_count: 23
  slug: transcribe-so-clip
- name: CreateClipRequest
  property_count: 14
  slug: transcribe-so-create-clip-request
- name: CreateTranscriptionRequest
  property_count: 12
  slug: transcribe-so-create-transcription-request
- name: Me
  property_count: 12
  slug: transcribe-so-me
- name: TranscriptionResult
  property_count: 34
  slug: transcribe-so-transcription-result
- name: Transcription
  property_count: 24
  slug: transcribe-so-transcription
jsonld:
- class_count: 40
  name: Transcribe So Context
  property_count: 153
  slug: transcribe-so-context
layout: provider
modified: '2026-11-26'
name: Transcribe.so
nav: Providers
network: true
overview: 'Transcribe.so publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Clips API, Pipelines API, and 6 more. Tagged areas include Speech-to-Text, Artificial Intelligence, Transcription, and Developer Tools.


  The Transcribe.so catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Transcribe.so''s developer surface includes support, pricing, engineering blog, API reference, authentication, and 29 more developer resources.'
plans:
- name: Transcribe.so Plans Pricing
  plan_count: 4
  slug: transcribe-so-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Transcribe.so API Rules
  rule_count: 76
  severity_counts:
    error: 61
    hint: 0
    info: 4
    warn: 11
  slug: transcribe-so-rules
scopes:
- name: Transcribe.so Scopes
  scope_count: 2
  slug: transcribe-so-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 15.1
      score: 36.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.26
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.6
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Transcribe.so Authentication
  slug: transcribe-so-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Transcribe.so Domain Security
  slug: transcribe-so-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Transcribe.so Vulnerability Disclosure
  slug: transcribe-so-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: transcribe-so-create-and-retrieve-clip
  slug: transcribe-so-create-and-retrieve-clip
  url: https://artifacts.apis.io/transcribe-so/skills/transcribe-so-create-and-retrieve-clip.md
- name: transcribe-so-manage-webhook
  slug: transcribe-so-manage-webhook
  url: https://artifacts.apis.io/transcribe-so/skills/transcribe-so-manage-webhook.md
- name: transcribe-so-submit-and-fetch-transcription
  slug: transcribe-so-submit-and-fetch-transcription
  url: https://artifacts.apis.io/transcribe-so/skills/transcribe-so-submit-and-fetch-transcription.md
- name: transcribe-so-translate-transcription
  slug: transcribe-so-translate-transcription
  url: https://artifacts.apis.io/transcribe-so/skills/transcribe-so-translate-transcription.md
slug: transcribe-so
tags:
- Speech-to-Text
- Artificial Intelligence
- Transcription
- Developer Tools
website: https://transcribe.so/
---
