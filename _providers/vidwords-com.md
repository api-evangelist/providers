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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: VidWords Agentic Access
  operation_count: 5
  slug: vidwords-com-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://vidwords.com
  baseurl_source: declared
  description: List a channel's uploaded videos
  name: VidWords Channels API
  slug: vidwords-com-channels-api
- baseURL: https://vidwords.com
  baseurl_source: declared
  description: Fetch video transcripts
  name: VidWords Transcripts API
  slug: vidwords-com-transcripts-api
- baseURL: https://vidwords.com
  baseurl_source: declared
  description: Signed event deliveries to your HTTPS endpoint (Pro and Team)
  name: VidWords Webhooks API
  slug: vidwords-com-webhooks-api
artifact_total: 16
asyncapis:
- description: ''
  name: Vidwords Com Webhooks
  slug: vidwords-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/vidwords-com/agentic-access/vidwords-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vidwords-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vidwords-com/plans/vidwords-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vidwords-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vidwords-com/rules/vidwords-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vidwords-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vidwords-com/json-ld/vidwords-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vidwords-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vidwords-com/vocabulary/vidwords-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vidwords-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vidwords-com/asyncapi/vidwords-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vidwords-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vidwords-com/data-model/vidwords-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vidwords-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vidwords-com/errors/vidwords-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vidwords-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vidwords-com/conformance/vidwords-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vidwords-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vidwords-com/llms/vidwords-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vidwords-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vidwords-com/well-known/vidwords-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vidwords-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vidwords-com/hosts/vidwords-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vidwords-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vidwords-com/authentication/vidwords-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vidwords-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vidwords-com/security/vidwords-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidwords-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vidwords.com/
- group: docs
  title: ''
  type: APIReference
  url: https://vidwords.com/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://vidwords.com/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://vidwords.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vidwords.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vidwords.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://vidwords.com/register
- group: operate
  title: ''
  type: Support
  url: https://vidwords.com/resources
- group: start
  title: ''
  type: Login
  url: https://vidwords.com/login
created: '2026-11-28'
description: VidWords provides a free and paid service to extract YouTube video transcripts into searchable, downloadable text formats. Users can paste any public YouTube video or Shorts link and receive the full spoken word transcript with timestamps, available as plain text, SRT, VTT, CSV, or JSON. The platform also offers AI‑enhanced watch features, channel radar for new uploads, bulk playlist extraction, and an API for developers to integrate transcript retrieval into their own applications. VidWords emphasizes privacy, data security, and compliance with Chrome Web Store policies, offering a limited free tier and paid plans for higher request volumes and advanced features.
image: https://vidwords.com/img/og.png
json_schemas:
- name: ChannelsRequest
  property_count: 1
  slug: vidwords-com-channels-request
- name: ChannelsResponse
  property_count: 1
  slug: vidwords-com-channels-response
- name: TranscriptsRequest
  property_count: 4
  slug: vidwords-com-transcripts-request
- name: TranscriptsResponse
  property_count: 4
  slug: vidwords-com-transcripts-response
- name: WatchJob
  property_count: 11
  slug: vidwords-com-watch-job
- name: WatchStartRequest
  property_count: 4
  slug: vidwords-com-watch-start-request
jsonld:
- class_count: 10
  name: Vidwords Com Context
  property_count: 44
  slug: vidwords-com-context
layout: provider
modified: '2026-11-28'
name: VidWords
nav: Providers
network: true
overview: 'VidWords publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Channels API, Transcripts API, and Webhooks API. Tagged areas include Video, Transcripts, Artificial Intelligence, and Chrome Extension.


  The VidWords catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  VidWords'' developer surface includes authentication, API reference, documentation, pricing, signup flow, support, and 17 more developer resources.'
plans:
- name: VidWords Plans Pricing
  plan_count: 4
  slug: vidwords-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: VidWords API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: vidwords-com-rules
score:
  band: developing
  composite: 47.9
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
    base: 48.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.94
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.2
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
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
security:
- kind: authentication
  name: VidWords Authentication
  slug: vidwords-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: VidWords Domain Security
  slug: vidwords-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vidwords-com
tags:
- Video
- Transcripts
- Artificial Intelligence
- Chrome Extension
website: https://vidwords.com/
---
