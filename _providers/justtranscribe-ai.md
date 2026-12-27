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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: JustTranscribe Agentic Access
  operation_count: 6
  slug: justtranscribe-ai-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://justtranscribe.ai
  baseurl_source: declared
  description: The Me API from JustTranscribe — 1 operation(s) for me.
  name: JustTranscribe Me API
  slug: justtranscribe-ai-me-api
- baseURL: https://justtranscribe.ai
  baseurl_source: declared
  description: The Transcripts API from JustTranscribe — 3 operation(s) for transcripts.
  name: JustTranscribe Transcripts API
  slug: justtranscribe-ai-transcripts-api
artifact_total: 9
asyncapis:
- description: ''
  name: Justtranscribe Ai Webhooks
  slug: justtranscribe-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/justtranscribe-ai/capabilities/justtranscribe-ai-capability-edges.yml
  title: JustTranscribe Business Capability Map
  type: CapabilityMap
  url: capabilities/justtranscribe-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/justtranscribe-ai/agentic-access/justtranscribe-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/justtranscribe-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/justtranscribe-ai/rules/justtranscribe-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/justtranscribe-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/justtranscribe-ai/json-ld/justtranscribe-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/justtranscribe-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/justtranscribe-ai/vocabulary/justtranscribe-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/justtranscribe-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/justtranscribe-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/justtranscribe-ai/asyncapi/justtranscribe-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/justtranscribe-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/justtranscribe-ai/data-model/justtranscribe-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/justtranscribe-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/justtranscribe-ai/conformance/justtranscribe-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/justtranscribe-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/justtranscribe-ai/llms/justtranscribe-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justtranscribe-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/justtranscribe-ai/well-known/justtranscribe-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justtranscribe-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/justtranscribe-ai/hosts/justtranscribe-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justtranscribe-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/justtranscribe-ai/authentication/justtranscribe-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/justtranscribe-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/justtranscribe-ai/security/justtranscribe-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justtranscribe-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justtranscribe.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://justtranscribe.ai/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://justtranscribe.ai/pricing
- group: company
  title: ''
  type: About
  url: https://justtranscribe.ai/about
- group: operate
  title: ''
  type: Contact
  url: https://justtranscribe.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justtranscribe.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://justtranscribe.ai/terms
- group: company
  title: ''
  type: Blog
  url: https://justtranscribe.ai/blog
created: '2026-11-13'
description: JustTranscribe provides a browser‑based transcription service that converts audio and video files into searchable text with word‑level timestamps, speaker labels and translation into over 100 languages. Users can upload files up to 500 MB or 150 minutes, or submit public video links from platforms like YouTube, TikTok and Instagram. The platform runs on OpenAI’s speech‑to‑text and Anthropic’s Claude for analysis, offering free unlimited transcription during its beta, with options to export results as TXT, SRT, VTT, CSV, PDF or DOCX.
image: https://justtranscribe.ai/og.png
jsonld:
- class_count: 2
  name: Justtranscribe Ai Context
  property_count: 11
  slug: justtranscribe-ai-context
layout: provider
modified: '2026-11-13'
name: JustTranscribe
nav: Providers
network: true
overview: 'JustTranscribe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Me API and Transcripts API. Tagged areas include Transcription, Audio, Video, Artificial Intelligence, and Free.


  The JustTranscribe catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  JustTranscribe''s developer surface includes authentication, documentation, pricing, engineering blog, and 18 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: JustTranscribe API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: justtranscribe-ai-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.26
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 25.0
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/justtranscribe-ai/justtranscribe-ai-2026-12-08T222242.png
security:
- kind: authentication
  name: JustTranscribe Authentication
  slug: justtranscribe-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: JustTranscribe Domain Security
  slug: justtranscribe-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: justtranscribe-ai-transcribe-and-export
  slug: justtranscribe-ai-transcribe-and-export
  url: https://artifacts.apis.io/justtranscribe-ai/skills/justtranscribe-ai-transcribe-and-export.md
slug: justtranscribe-ai
tags:
- Transcription
- Audio
- Video
- Artificial Intelligence
- Free
- Software-as-a-Service
website: https://justtranscribe.ai/
---
