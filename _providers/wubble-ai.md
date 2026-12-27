---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: derived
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://prod-backup-backend.wubble.ai
  baseurl_source: declared
  description: Wubble AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Wubble AI API
  slug: wubble-ai-api
artifact_total: 14
asyncapis:
- description: ''
  name: Wubble Ai Webhooks
  slug: wubble-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/wubble-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/wubble-ai/rate-limits/wubble-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wubble-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wubble-ai/plans/wubble-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wubble-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wubble-ai/rules/wubble-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/wubble-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/wubble-ai/json-ld/wubble-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wubble-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/wubble-ai/vocabulary/wubble-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wubble-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wubble-ai/asyncapi/wubble-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wubble-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wubble-ai/data-model/wubble-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wubble-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/wubble-ai/changelog/wubble-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wubble-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/wubble-ai/conventions/wubble-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wubble-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/wubble-ai/conventions/wubble-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wubble-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wubble-ai/authentication/wubble-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wubble-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/wubble-ai/conformance/wubble-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wubble-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wubble-ai/llms/wubble-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wubble-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/wubble-ai/hosts/wubble-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wubble-ai-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://wubble.ai/help/api/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wubble.ai/docs/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://wubble.ai/help
- group: start
  title: ''
  type: Sandbox
  url: https://wubble.ai/help/api/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wubble.ai/docs/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://wubble.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://wubble.ai/newsroom
- group: start
  title: ''
  type: Login
  url: https://wubble.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://wubble.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://wubble.ai/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://wubble.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://wubble.ai/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/wubble-ai/security/wubble-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wubble-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wubble.ai/
created: '2026-11-28'
description: Wubble AI provides generative audio services, enabling creators to produce music, voiceovers, and sound effects using conversational AI. Users describe their ideas, receive example audio, and iteratively refine outputs for videos, games, and other media. The platform aims to democratize professional audio production, making it accessible to everyone through an easy‑to‑use API.
image: https://wubble.ai/og-default.jpg
json_schemas:
- name: GetV1CreditsResponse
  property_count: 1
  slug: wubble-ai-get-v1-credits-response
- name: GetV1RequestsRequestidResponse
  property_count: 6
  slug: wubble-ai-get-v1-requests-requestid-response
- name: GetV1UsageResponse
  property_count: 14
  slug: wubble-ai-get-v1-usage-response
- name: PostApiDeveloperPlaygroundTestRequest
  property_count: 5
  slug: wubble-ai-post-api-developer-playground-test-request
- name: PostApiDeveloperPlaygroundTestResponse
  property_count: 7
  slug: wubble-ai-post-api-developer-playground-test-response
- name: PostV1MusicSongsResponse
  property_count: 4
  slug: wubble-ai-post-v1-music-songs-response
jsonld:
- class_count: 10
  name: Wubble Ai Context
  property_count: 31
  slug: wubble-ai-context
layout: provider
modified: '2026-11-28'
name: Wubble AI
nav: Providers
network: true
overview: 'Wubble AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Audio, Generative, Media, and Software-as-a-Service.


  The Wubble AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Wubble AI''s developer surface includes changelog, authentication, support, sandbox, pricing, documentation, engineering blog, and 22 more developer resources.'
plans:
- name: Wubble AI Plans Pricing
  plan_count: 5
  slug: wubble-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 9
  name: Wubble AI Rate Limits
  slug: wubble-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Wubble AI API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 5
  slug: wubble-ai-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 48.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.44
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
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
  name: Wubble AI Authentication
  slug: wubble-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wubble AI Domain Security
  slug: wubble-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wubble-ai
tags:
- Artificial Intelligence
- Audio
- Generative
- Media
- Software-as-a-Service
website: https://wubble.ai/
---
