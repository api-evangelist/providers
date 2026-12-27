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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 1
  name: QuillHub Agentic Access
  operation_count: 101
  slug: quillhub-ai-agentic-access
  summary_line: 101 operations · 56 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.quillhub.ai
  baseurl_source: declared
  description: Key owner, point balance, and subscription.
  name: QuillHub Account API
  slug: quillhub-ai-account-api
- baseURL: https://api.quillhub.ai
  baseurl_source: declared
  description: The AI Knowledge API from QuillHub — 46 operation(s) for ai knowledge.
  name: QuillHub AI Knowledge API
  slug: quillhub-ai-ai-knowledge-api
- baseURL: https://api.quillhub.ai
  baseurl_source: declared
  description: Chunked WAV upload protocol for the desktop recorder. Start a session, upload 10-second WAV chunks directly to S3, extend the presigned-URL batch as needed, then finalize to hand off to the transcript
  name: QuillHub Desktop API
  slug: quillhub-ai-desktop-api
- baseURL: https://api.quillhub.ai
  baseurl_source: declared
  description: The Public API from QuillHub — 2 operation(s) for public.
  name: QuillHub Public API
  slug: quillhub-ai-public-api
- baseURL: https://api.quillhub.ai
  baseurl_source: declared
  description: Create, list, retrieve, and cancel transcription jobs. Language is auto-detected by default — pass `language` only when you need to override the detector.
  name: QuillHub Transcriptions API
  slug: quillhub-ai-transcriptions-api
- baseURL: https://api.quillhub.ai
  baseurl_source: declared
  description: The Workspaces API from QuillHub — 2 operation(s) for workspaces.
  name: QuillHub Workspaces API
  slug: quillhub-ai-workspaces-api
artifact_total: 20
asyncapis:
- description: ''
  name: Quillhub Ai Webhooks
  slug: quillhub-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/quillhub-ai/capabilities/quillhub-ai-capability-edges.yml
  title: QuillHub Business Capability Map
  type: CapabilityMap
  url: capabilities/quillhub-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quillhub-ai/agentic-access/quillhub-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quillhub-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/quillhub-ai/plans/quillhub-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quillhub-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quillhub-ai/rules/quillhub-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/quillhub-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/quillhub-ai/json-ld/quillhub-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quillhub-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/quillhub-ai/vocabulary/quillhub-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quillhub-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quillhub-ai/asyncapi/quillhub-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/quillhub-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/quillhub-ai/data-model/quillhub-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quillhub-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/quillhub-ai/conventions/quillhub-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/quillhub-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/quillhub-ai/conventions/quillhub-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quillhub-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://quillhub.ai/en/security
- group: auth
  href: https://artifacts.apis.io/quillhub-ai/authentication/quillhub-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quillhub-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/quillhub-ai/errors/quillhub-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quillhub-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quillhub-ai/conformance/quillhub-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quillhub-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quillhub-ai/llms/quillhub-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quillhub-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/quillhub-ai/well-known/quillhub-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quillhub-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/quillhub-ai/hosts/quillhub-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quillhub-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quillhub.ai/en/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://quillhub.ai/en/help
- group: auth
  title: ''
  type: Security
  url: https://quillhub.ai/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quillhub.ai/en/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://quillhub.ai/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://quillhub.ai/en/desktop/media
- group: docs
  title: ''
  type: Documentation
  url: https://quillhub.ai/en/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://quillhub.ai/en/developers
- group: company
  title: ''
  type: Blog
  url: https://quillhub.ai/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://quillhub.ai/en/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://quillhub.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/quillhub-ai/security/quillhub-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quillhub-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quillhub-ai/security/quillhub-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quillhub-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quillhub.ai/
created: '2026-11-22'
description: 'QuillHub provides transcription services that turn audio and video recordings into searchable, timestamped text with speaker separation and summaries. Available via a web app, desktop client, and API/MCP, it supports up to 98 languages, files up to 5 GB, and offers free usage limits. The company emphasizes privacy: recordings are encrypted in transit and at rest, never used to train models, and can be deleted at any time. QuillHub is operated by Axevia Labs LLC in the US and by founder Timofey Zaytsev in Russia.'
image: https://quillhub.ai/en/opengraph-image-ds8rmm?4c9cbb97aa4cc7e0
json_schemas:
- name: Entitlement
  property_count: 7
  slug: quillhub-ai-entitlement
- name: PublicTranscriptResponse
  property_count: 9
  slug: quillhub-ai-public-transcript-response
- name: TranscriptionCreateRequest
  property_count: 9
  slug: quillhub-ai-transcription-create-request
- name: TranscriptionFormatResponse
  property_count: 0
  slug: quillhub-ai-transcription-format-response
- name: Transcription
  property_count: 25
  slug: quillhub-ai-transcription
- name: WorkspacesResponse
  property_count: 1
  slug: quillhub-ai-workspaces-response
jsonld:
- class_count: 19
  name: Quillhub Ai Context
  property_count: 78
  slug: quillhub-ai-context
layout: provider
modified: '2026-11-22'
name: QuillHub
nav: Providers
network: true
overview: 'QuillHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, AI Knowledge API, Desktop API, and 3 more. Tagged areas include Company, Transcription, Artificial Intelligence, Audio, and Video.


  The QuillHub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  QuillHub''s developer surface includes authentication, support, pricing, documentation, engineering blog, getting-started guide, API reference, and 24 more developer resources.'
plans:
- name: QuillHub Plans Pricing
  plan_count: 9
  slug: quillhub-ai-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: QuillHub API Rules
  rule_count: 48
  severity_counts:
    error: 32
    hint: 0
    info: 7
    warn: 9
  slug: quillhub-ai-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.54
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 55.8
    discoverability: 85.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.5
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: QuillHub Authentication
  slug: quillhub-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: QuillHub Domain Security
  slug: quillhub-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: QuillHub Trust Center
  slug: quillhub-ai-trust-center
  summary_line: GDPR
slug: quillhub-ai
tags:
- Company
- Transcription
- Artificial Intelligence
- Audio
- Video
website: https://quillhub.ai/
---
