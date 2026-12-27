---
access_model:
  confidence: medium
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
api_count: 2
apis:
- description: Transcription API documented at Pepys developer docs.
  name: Pepys API
  slug: pepys-api
- description: 'Pepys API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Pepys API
  slug: pepys-co-api
artifact_total: 13
asyncapis:
- description: ''
  name: Pepys Co Webhooks
  slug: pepys-co-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pepys-co/capabilities/pepys-co-capability-edges.yml
  title: Pepys Business Capability Map
  type: CapabilityMap
  url: capabilities/pepys-co-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/pepys-co/plans/pepys-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pepys-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pepys-co/rules/pepys-co-rules.yml
  title: ''
  type: Spectral
  url: rules/pepys-co-rules.yml
- group: design
  href: https://artifacts.apis.io/pepys-co/json-ld/pepys-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pepys-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/pepys-co/vocabulary/pepys-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pepys-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pepys-co/asyncapi/pepys-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pepys-co-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pepys-co/data-model/pepys-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pepys-co-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pepys.co/security
- group: auth
  href: https://artifacts.apis.io/pepys-co/authentication/pepys-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pepys-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/pepys-co/conformance/pepys-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pepys-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pepys-co/llms/pepys-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pepys-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/pepys-co/well-known/pepys-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pepys-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/pepys-co/hosts/pepys-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pepys-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/pepys-co/vendors/pepys-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pepys-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pepys.co/terms
- group: operate
  title: ''
  type: Support
  url: https://pepys.co/support
- group: operate
  title: ''
  type: StatusPage
  url: https://pepys.co/status
- group: auth
  title: ''
  type: Security
  url: https://pepys.co/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pepys.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pepys.co/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://pepys.co/changelog
- group: company
  title: ''
  type: Blog
  url: https://pepys.co/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://pepys.co/docs/getting-started/create-an-account
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pepys.co/
- group: auth
  href: https://artifacts.apis.io/pepys-co/security/pepys-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pepys-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pepys-co/security/pepys-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pepys-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pepys.co/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://pepys.co/api/mcp
  - status: 200
    url: https://pepys.co/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: Pepys provides AI-powered transcription services that convert audio and video into accurate, timestamped text. Available as a pay‑as‑you‑go platform, it supports over 99 languages and offers features like speaker diarization, summaries, and integrations with tools such as Claude, ChatGPT, Google Drive, and Zoom. Users range from podcasters and researchers to lawyers and sales teams, benefiting from flexible pricing and no subscription commitments.
image: https://pepys.co/opengraph-image
json_schemas:
- name: PostApiV1PodcastsTranscribeRequest
  property_count: 3
  slug: pepys-co-post-api-v1-podcasts-transcribe-request
- name: PostApiV1TranscriptionsRequest
  property_count: 1
  slug: pepys-co-post-api-v1-transcriptions-request
- name: PostApiV1UploadsRequest
  property_count: 3
  slug: pepys-co-post-api-v1-uploads-request
- name: PutApiV1TranscriptionsRequest
  property_count: 1
  slug: pepys-co-put-api-v1-transcriptions-request
jsonld:
- class_count: 4
  name: Pepys Co Context
  property_count: 7
  slug: pepys-co-context
layout: provider
modified: '2026-11-20'
name: Pepys
nav: Providers
network: true
overview: 'Pepys is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Transcription, Artificial Intelligence, Audio, Video, and Software-as-a-Service.


  The Pepys catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pepys'' developer surface includes authentication, support, pricing, changelog, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Pepys Plans Pricing
  plan_count: 8
  slug: pepys-co-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Pepys API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: pepys-co-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 40.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.77
  coverage:
    artifact_dirs: 22
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 28.4
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.8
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
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pepys Authentication
  slug: pepys-co-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pepys Domain Security
  slug: pepys-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pepys Trust Center
  slug: pepys-co-trust-center
  summary_line: GDPR
slug: pepys-co
tags:
- Transcription
- Artificial Intelligence
- Audio
- Video
- Software-as-a-Service
website: https://pepys.co/
---
