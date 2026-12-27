---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Fathom AI providing endpoints for note‑taking, transcription, and summarization services.
  name: Fathom API
  slug: fathom-api
- baseURL: https://api.fathom.ai
  baseurl_source: declared
  description: 'Fathom AI API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Fathom AI API
  slug: fathom-ai-api
artifact_total: 19
asyncapis:
- description: ''
  name: Fathom Ai Webhooks
  slug: fathom-ai-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/fathom-ai/rate-limits/fathom-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fathom-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fathom-ai/plans/fathom-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fathom-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fathom-ai/rules/fathom-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fathom-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fathom-ai/json-ld/fathom-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fathom-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fathom-ai/vocabulary/fathom-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fathom-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fathom-ai/asyncapi/fathom-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fathom-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fathom-ai/data-model/fathom-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fathom-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/fathom-ai/conventions/fathom-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fathom-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fathom-ai/authentication/fathom-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fathom-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/fathom-ai/conformance/fathom-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fathom-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fathom-ai/llms/fathom-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fathom-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/fathom-ai/a2a/fathom-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fathom-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fathom-ai/well-known/fathom-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fathom-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fathom-ai/hosts/fathom-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fathom-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fathom-ai/vendors/fathom-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fathom-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/fathom-ai/packages/fathom-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/fathom-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/fathom-ai/packages/fathom-ai-packages.yml
  title: ''
  type: Packages
  url: packages/fathom-ai-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fathom.ai/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.fathom.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.fathom.ai/whats-new
- group: docs
  title: ''
  type: APIReference
  url: https://developers.fathom.ai/api-overview
- group: auth
  href: https://artifacts.apis.io/fathom-ai/security/fathom-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fathom-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fathom.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fathom.ai/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fathom.ai/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fathom.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fathom.ai/terms
coverage:
  checked: '2026-11-08'
  detail: API documentation is served as a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developers.fathom.ai/api-overview
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Fathom AI provides an AI‑powered note‑taking service that captures, transcribes, and summarizes Zoom, Google Meet, and Microsoft Teams calls. It offers a free tier for individuals and paid plans for teams with CRM integration, delivering searchable, editable meeting notes and actionable insights. The platform emphasizes privacy, accuracy, and seamless workflow integration for modern remote collaboration environments.
image: https://cdn.prod.website-files.com/6899da9beccbdbe92be49b5d/68f20f5cd1c6d0de365b8849_Fathom-Visual_Identity_Concepts-Stage_07-Website_Thumbnail-01.jpg
json_schemas:
- name: GetExternalV1MeetingsResponse
  property_count: 1
  slug: fathom-ai-get-external-v1-meetings-response
- name: GetExternalV1RecordingsRecordingidDownloadResponse
  property_count: 6
  slug: fathom-ai-get-external-v1-recordings-recordingid-download-response
- name: GetExternalV1RecordingsRecordingidTranscriptResponse
  property_count: 2
  slug: fathom-ai-get-external-v1-recordings-recordingid-transcript-response
- name: GetExternalV1WebhooksResponse
  property_count: 9
  slug: fathom-ai-get-external-v1-webhooks-response
- name: GetMeetingsResponse
  property_count: 3
  slug: fathom-ai-get-meetings-response
- name: GetRecordingsRecordingidDownloadsDownloadidResponse
  property_count: 6
  slug: fathom-ai-get-recordings-recordingid-downloads-downloadid-response
- name: GetRecordingsRecordingidTranscriptResponse
  property_count: 1
  slug: fathom-ai-get-recordings-recordingid-transcript-response
- name: PostExternalV1RecordingsRecordingidDownloadResponse
  property_count: 6
  slug: fathom-ai-post-external-v1-recordings-recordingid-download-response
- name: PostWebhooksRequest
  property_count: 6
  slug: fathom-ai-post-webhooks-request
- name: PostWebhooksResponse
  property_count: 9
  slug: fathom-ai-post-webhooks-response
jsonld:
- class_count: 14
  name: Fathom Ai Context
  property_count: 24
  slug: fathom-ai-context
layout: provider
modified: '2026-11-08'
name: Fathom AI
nav: Providers
network: true
overview: 'Fathom AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Note Taking, Collaboration, Transcription, and Productivity.


  The Fathom AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fathom AI''s developer surface includes authentication, changelog, API reference, documentation, getting-started guide, pricing, and 21 more developer resources.'
plans:
- name: Fathom AI Plans Pricing
  plan_count: 5
  slug: fathom-ai-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Fathom AI Rate Limits
  slug: fathom-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Fathom AI API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 1
  slug: fathom-ai-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 44.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.61
  coverage:
    artifact_dirs: 24
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 55.8
    discoverability: 64.3
    operational_transparency: 40.5
  previous_composite: 44.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fathom AI Authentication
  slug: fathom-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Fathom AI Domain Security
  slug: fathom-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fathom-ai
tags:
- Artificial Intelligence
- Note Taking
- Collaboration
- Transcription
- Productivity
website: https://www.fathom.ai/
---
