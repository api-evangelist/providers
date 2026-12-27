---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: AirCaps AI Agentic Access
  operation_count: 26
  slug: aircaps-ai-agentic-access
  summary_line: 26 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.aircaps.com
  baseurl_source: declared
  description: The Account API from AirCaps AI, for account.
  name: AirCaps AI Account API
  slug: aircaps-ai-account-api
- baseURL: https://api.aircaps.com
  baseurl_source: declared
  description: The Diarizations API from AirCaps AI, for diarizations.
  name: AirCaps AI Diarizations API
  slug: aircaps-ai-diarizations-api
- baseURL: https://api.aircaps.com
  baseurl_source: declared
  description: The Files API from AirCaps AI, for files.
  name: AirCaps AI Files API
  slug: aircaps-ai-files-api
- baseURL: https://api.aircaps.com
  baseurl_source: declared
  description: The Realtime API from AirCaps AI, for realtime.
  name: AirCaps AI Realtime API
  slug: aircaps-ai-realtime-api
- baseURL: https://api.aircaps.com
  baseurl_source: declared
  description: The Speakers API from AirCaps AI, for speakers.
  name: AirCaps AI Speakers API
  slug: aircaps-ai-speakers-api
- baseURL: https://api.aircaps.com
  baseurl_source: declared
  description: The Transcripts API from AirCaps AI, for transcripts.
  name: AirCaps AI Transcripts API
  slug: aircaps-ai-transcripts-api
artifact_total: 24
asyncapis:
- description: ''
  name: Aircaps Ai Webhooks
  slug: aircaps-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/aircaps-ai/capabilities/aircaps-ai-capability-edges.yml
  title: AirCaps AI Business Capability Map
  type: CapabilityMap
  url: capabilities/aircaps-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aircaps-ai/agentic-access/aircaps-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aircaps-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/aircaps-ai/plans/aircaps-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aircaps-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aircaps-ai/rules/aircaps-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/aircaps-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/aircaps-ai/json-ld/aircaps-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aircaps-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/aircaps-ai/vocabulary/aircaps-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aircaps-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aircaps-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aircaps-ai/asyncapi/aircaps-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/aircaps-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/aircaps-ai/data-model/aircaps-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aircaps-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/aircaps-ai/conventions/aircaps-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aircaps-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/aircaps-ai/conventions/aircaps-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aircaps-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aircaps-ai/security/aircaps-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aircaps-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aircaps-ai/authentication/aircaps-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aircaps-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/aircaps-ai/errors/aircaps-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aircaps-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aircaps-ai/conformance/aircaps-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aircaps-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aircaps-ai/llms/aircaps-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aircaps-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/aircaps-ai/well-known/aircaps-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aircaps-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/aircaps-ai/well-known/aircaps-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aircaps-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/aircaps-ai/hosts/aircaps-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aircaps-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/aircaps-ai/vendors/aircaps-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aircaps-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aircaps.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aircaps.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://aircaps.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aircaps
- group: docs
  title: ''
  type: Documentation
  url: https://aircaps.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://aircaps.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://aircaps.ai/docs/api-reference/overview
- group: auth
  href: https://artifacts.apis.io/aircaps-ai/security/aircaps-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aircaps-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aircaps-ai/security/aircaps-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aircaps-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aircaps.ai
created: '2026-12-06'
description: AirCaps AI provides a voice AI platform offering speech‑to‑text, speaker diarization, and speaker identification through a single API. Their models include A5S Async for high‑accuracy transcription with speaker labels, Live‑1 optimized for voice agents, and Diarization‑v1 for identifying who spoke when. The service supports private deployments, enterprise SLAs, and flexible pricing with free tier hours. Documentation, quickstart guides, and SDKs are available, and the company emphasizes data privacy with options for zero retention.
image: https://aircaps.ai/assets/og/home.png
json_schemas:
- name: Account
  property_count: 10
  slug: aircaps-ai-account
- name: CreateTranscriptRequest
  property_count: 15
  slug: aircaps-ai-create-transcript-request
- name: Diarization
  property_count: 20
  slug: aircaps-ai-diarization
- name: DiarizationSummary
  property_count: 15
  slug: aircaps-ai-diarization-summary
- name: Transcript
  property_count: 29
  slug: aircaps-ai-transcript
- name: TranscriptSummary
  property_count: 16
  slug: aircaps-ai-transcript-summary
jsonld:
- class_count: 34
  name: Aircaps Ai Context
  property_count: 88
  slug: aircaps-ai-context
layout: provider
modified: '2026-12-06'
name: AirCaps AI
nav: Providers
network: true
overview: 'AirCaps AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Diarizations API, Files API, and 3 more. Tagged areas include Company, Voice AI, Speech-to-Text, Diarization, and Speaker Identification.


  The AirCaps AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AirCaps AI''s developer surface includes authentication, pricing, documentation, getting-started guide, API reference, and 25 more developer resources.'
plans:
- name: AirCaps AI Plans Pricing
  plan_count: 4
  slug: aircaps-ai-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: AirCaps AI API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 9
  slug: aircaps-ai-rules
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 17.9
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.31
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 79.1
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 21.4
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aircaps-ai/aircaps-ai-2026-12-08T092337.png
security:
- kind: authentication
  name: AirCaps AI Authentication
  slug: aircaps-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AirCaps AI Domain Security
  slug: aircaps-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AirCaps AI Vulnerability Disclosure
  slug: aircaps-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: aircaps-ai-enroll-speaker
  slug: aircaps-ai-enroll-speaker
  url: https://artifacts.apis.io/aircaps-ai/skills/aircaps-ai-enroll-speaker.md
- name: aircaps-ai-realtime-setup
  slug: aircaps-ai-realtime-setup
  url: https://artifacts.apis.io/aircaps-ai/skills/aircaps-ai-realtime-setup.md
- name: aircaps-ai-transcribe-and-retrieve
  slug: aircaps-ai-transcribe-and-retrieve
  url: https://artifacts.apis.io/aircaps-ai/skills/aircaps-ai-transcribe-and-retrieve.md
- name: aircaps-ai-upload-file
  slug: aircaps-ai-upload-file
  url: https://artifacts.apis.io/aircaps-ai/skills/aircaps-ai-upload-file.md
slug: aircaps-ai
tags:
- Company
- Voice AI
- Speech-to-Text
- Diarization
- Speaker Identification
website: https://aircaps.ai
---
