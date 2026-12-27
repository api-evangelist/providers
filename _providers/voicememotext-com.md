---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for converting voice memos to text via the service.
  name: Voice Memo to Text API
  slug: voice-memo-to-text-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/voicememotext-com/capabilities/voicememotext-com-capability-edges.yml
  title: Voice Memo to Text Business Capability Map
  type: CapabilityMap
  url: capabilities/voicememotext-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/voicememotext-com/plans/voicememotext-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voicememotext-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/voicememotext-com/llms/voicememotext-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voicememotext-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/voicememotext-com/mcp/voicememotext-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voicememotext-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/voicememotext-com/hosts/voicememotext-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voicememotext-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/voicememotext-com/vendors/voicememotext-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voicememotext-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/voicememotext-com/security/voicememotext-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voicememotext-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voicememotext.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.voicememotext.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.voicememotext.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voicememotext.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voicememotext.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.voicememotext.com/api/mcp
  - status: 200
    url: https://voicememotext.com/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: Voice Memo to Text provides a free AI‑powered transcription service that converts voice memos, recordings, and video audio into accurate, punctuated text. Users can upload files up to 25 MB in formats such as MP3, WAV, M4A, and MP4, and receive transcripts in over 90 languages powered by OpenAI Whisper. The service processes files in memory without storing them, ensuring privacy. It offers three free transcriptions per day with no account required, and paid plans for higher volume.
image: https://www.voicememotext.com/og/home.jpg
json_schemas:
- name: GetApiV1TranscribeResponse
  property_count: 1
  slug: voicememotext-com-get-api-v1-transcribe-response
- name: GetApiV1UsageResponse
  property_count: 1
  slug: voicememotext-com-get-api-v1-usage-response
- name: PostApiMcpRequest
  property_count: 3
  slug: voicememotext-com-post-api-mcp-request
- name: PostApiMcpResponse
  property_count: 1
  slug: voicememotext-com-post-api-mcp-response
- name: PostApiV1TranscribeRequest
  property_count: 1
  slug: voicememotext-com-post-api-v1-transcribe-request
- name: PostApiV1TranscribeResponse
  property_count: 1
  slug: voicememotext-com-post-api-v1-transcribe-response
jsonld:
- class_count: 6
  name: Voicememotext Com Context
  property_count: 5
  slug: voicememotext-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.voicememotext.com requiring an API key.
  name: Voice Memo to Text MCP Server
  slug: voicememotext-com-mcp-yml
modified: '2026-11-28'
name: Voice Memo to Text
nav: Providers
network: true
overview: 'Voice Memo to Text is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Voice Memo, Transcription, Artificial Intelligence, Free, and Privacy.


  The Voice Memo to Text catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Voice Memo to Text''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: Voice Memo to Text Plans Pricing
  plan_count: 7
  slug: voicememotext-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Voice Memo to Text API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: voicememotext-com-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 24.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.49
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 14.7
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Voice Memo to Text Domain Security
  slug: voicememotext-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voicememotext-com
tags:
- Voice Memo
- Transcription
- Artificial Intelligence
- Free
- Privacy
website: https://voicememotext.com/
---
