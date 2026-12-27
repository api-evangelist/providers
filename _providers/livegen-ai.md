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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: LiveGen API provides real‑time AI video generation and offline video task endpoints via a Web SDK. Documentation is at https://livegen.ai/developers/docs.
  name: LiveGen API
  slug: livegen-api
- baseURL: https://api.livegen.ai
  baseurl_source: declared
  description: LiveGen API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: LiveGen API
  slug: livegen-ai-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/livegen-ai/plans/livegen-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/livegen-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/livegen-ai/rules/livegen-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/livegen-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/livegen-ai/json-ld/livegen-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/livegen-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/livegen-ai/vocabulary/livegen-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/livegen-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/livegen-ai/data-model/livegen-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/livegen-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/livegen-ai/changelog/livegen-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/livegen-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/livegen-ai/authentication/livegen-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/livegen-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/livegen-ai/conformance/livegen-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/livegen-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/livegen-ai/llms/livegen-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livegen-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/livegen-ai/hosts/livegen-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/livegen-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/livegen-ai/vendors/livegen-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/livegen-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livegen.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livegen.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://livegen.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://livegen.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://livegen.ai/developers/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/livegen-ai/security/livegen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livegen-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livegen.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://livegen.ai/developers/docs
coverage:
  checked: '2026-12-21'
  detail: Documentation pages exist but no OpenAPI, GraphQL, AsyncAPI, or gRPC specs were found.
  evidence:
  - status: 404
    url: https://api.livegen.ai/openapi.json
  - status: 404
    url: https://api.livegen.ai/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: LiveGen provides real‑time AI video filters for live streamers. Viewers can trigger AI‑generated looks, outfits or scenes via Bits, Channel Points, subscriptions, raids, tips or KICK donations. The service runs in the browser, streams video through WebRTC to the cloud, and outputs the result to OBS via a window capture. It supports Twitch, Kick, YouTube (beta) and other platforms, offering both live interactive filters and offline video task APIs through a Web SDK.
image: https://livegen.ai/assets/posters/homehero.webp
json_schemas:
- name: GetV1ModelsResponse
  property_count: 1
  slug: livegen-ai-get-v1-models-response
- name: GetV1UsageResponse
  property_count: 2
  slug: livegen-ai-get-v1-usage-response
- name: GetV1VideosResponse
  property_count: 2
  slug: livegen-ai-get-v1-videos-response
- name: GetV1VideosVid9E1C4B7A2D8F5E3C0A6B1D4FResponse
  property_count: 9
  slug: livegen-ai-get-v1-videos-vid9-e1-c4-b7-a2-d8-f5-e3-c0-a6-b1-d4-fresponse
- name: PostV1FilesResponse
  property_count: 9
  slug: livegen-ai-post-v1-files-response
- name: PostV1VideosResponse
  property_count: 9
  slug: livegen-ai-post-v1-videos-response
jsonld:
- class_count: 14
  name: Livegen Ai Context
  property_count: 25
  slug: livegen-ai-context
layout: provider
modified: '2026-12-21'
name: LiveGen
nav: Providers
network: true
overview: 'LiveGen is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Streaming, and Web SDK.


  The LiveGen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LiveGen''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: LiveGen Plans Pricing
  plan_count: 4
  slug: livegen-ai-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: LiveGen API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: livegen-ai-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 36.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.9
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LiveGen Authentication
  slug: livegen-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: LiveGen Domain Security
  slug: livegen-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: livegen-ai
tags:
- Company
- Artificial Intelligence
- Video
- Streaming
- Web SDK
- Real-Time
website: https://livegen.ai/
---
