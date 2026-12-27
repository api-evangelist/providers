---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'MeetNotes API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: MeetNotes API
  slug: getmeetnotes-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Getmeetnotes Com Webhooks
  slug: getmeetnotes-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/getmeetnotes-com/capabilities/getmeetnotes-com-capability-edges.yml
  title: MeetNotes Business Capability Map
  type: CapabilityMap
  url: capabilities/getmeetnotes-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/getmeetnotes-com/plans/getmeetnotes-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getmeetnotes-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getmeetnotes-com/rules/getmeetnotes-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getmeetnotes-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getmeetnotes-com/json-ld/getmeetnotes-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getmeetnotes-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getmeetnotes-com/vocabulary/getmeetnotes-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getmeetnotes-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getmeetnotes-com/asyncapi/getmeetnotes-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/getmeetnotes-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/getmeetnotes-com/data-model/getmeetnotes-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getmeetnotes-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getmeetnotes-com/conformance/getmeetnotes-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getmeetnotes-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getmeetnotes-com/llms/getmeetnotes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getmeetnotes-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getmeetnotes-com/well-known/getmeetnotes-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getmeetnotes-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getmeetnotes-com/hosts/getmeetnotes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getmeetnotes-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://getmeetnotes.com/help/
- group: company
  title: ''
  type: Newsroom
  url: https://getmeetnotes.com/press/
- group: start
  title: ''
  type: Login
  url: https://getmeetnotes.com/partner/login
- group: start
  title: ''
  type: GettingStarted
  url: https://getmeetnotes.com/business/docs/
- group: auth
  href: https://artifacts.apis.io/getmeetnotes-com/security/getmeetnotes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getmeetnotes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmeetnotes.com/
- group: company
  title: ''
  type: Blog
  url: https://getmeetnotes.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://getmeetnotes.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmeetnotes.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmeetnotes.com/privacy.html
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are HTML without any OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://getmeetnotes.com/business/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: MeetNotes provides an AI-powered meeting minutes app that records in‑person meetings on your phone or captures virtual sessions from Zoom, Google Meet and Teams. It generates speaker‑labeled transcripts, AI‑summarized minutes, and shareable PDFs, supporting multilingual transcription and free‑to‑start usage.
image: https://getmeetnotes.com/og.png
json_schemas:
- name: GetV1IngestEventidResponse
  property_count: 6
  slug: getmeetnotes-com-get-v1-ingest-eventid-response
- name: GetV1TranscriptsJobidFileResponse
  property_count: 1
  slug: getmeetnotes-com-get-v1-transcripts-jobid-file-response
- name: GetV1TranscriptsJobidResponse
  property_count: 1
  slug: getmeetnotes-com-get-v1-transcripts-jobid-response
- name: PatchV1TranscriptsJobidSpeakersRequest
  property_count: 1
  slug: getmeetnotes-com-patch-v1-transcripts-jobid-speakers-request
- name: PostShortMp3Request
  property_count: 2
  slug: getmeetnotes-com-post-short-mp3-request
- name: PostV1IngestRequest
  property_count: 9
  slug: getmeetnotes-com-post-v1-ingest-request
jsonld:
- class_count: 7
  name: Getmeetnotes Com Context
  property_count: 16
  slug: getmeetnotes-com-context
layout: provider
modified: '2026-11-09'
name: MeetNotes
nav: Providers
network: true
overview: 'MeetNotes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Meetings, Transcription, and Software-as-a-Service.


  The MeetNotes catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MeetNotes'' developer surface includes support, getting-started guide, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: MeetNotes Plans Pricing
  plan_count: 2
  slug: getmeetnotes-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: MeetNotes API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: getmeetnotes-com-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 32.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.1
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
screenshot: https://apis.io/screenshots/getmeetnotes-com/getmeetnotes-com-2026-12-08T212128.png
security:
- kind: domain-security
  name: MeetNotes Domain Security
  slug: getmeetnotes-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getmeetnotes-com
tags:
- Company
- Artificial Intelligence
- Meetings
- Transcription
- Software-as-a-Service
- Productivity
website: https://getmeetnotes.com/
---
