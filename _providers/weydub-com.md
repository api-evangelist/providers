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
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.zhaoli.com
  baseurl_source: declared
  description: 'Weydub API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Weydub API
  slug: weydub-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/weydub-com/plans/weydub-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weydub-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/weydub-com/rules/weydub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/weydub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/weydub-com/json-ld/weydub-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weydub-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/weydub-com/vocabulary/weydub-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weydub-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/weydub-com/data-model/weydub-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weydub-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/weydub-com/authentication/weydub-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weydub-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/weydub-com/conformance/weydub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weydub-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/weydub-com/llms/weydub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weydub-com-llms.txt
- group: other
  href: https://artifacts.apis.io/weydub-com/hosts/weydub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weydub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/weydub-com/vendors/weydub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/weydub-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://weydub.com/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://weydub.com/docs/api/quickstart.html
- group: auth
  href: https://artifacts.apis.io/weydub-com/security/weydub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weydub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weydub.com
- group: docs
  title: ''
  type: Documentation
  url: https://weydub.com/api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://weydub.com/Terms_of_Services_en.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://weydub.com/Privacy_Policy_en.pdf
- group: commercial
  title: ''
  type: Pricing
  url: https://weydub.com/vip/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://blogs.weydub.com/mcp
  - status: 200
    url: https://weydub.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Weydub is an AI media localization studio that helps global teams remove subtitles, translate and dub videos, generate subtitles, translate images, and automate repeatable localization workflows. The platform offers tools for video text removal, subtitle generation, video translation, dubbing, and image translation, supporting scalable media processing for enterprises and creators.
json_schemas:
- name: PostVWCGatewayVeImageTranslateRedoRequest
  property_count: 5
  slug: weydub-com-post-vwcgateway-ve-image-translate-redo-request
- name: PostVWCGatewayVeImageTranslateRequest
  property_count: 6
  slug: weydub-com-post-vwcgateway-ve-image-translate-request
- name: PostVWCGatewayVeWorkFreeRequest
  property_count: 11
  slug: weydub-com-post-vwcgateway-ve-work-free-request
- name: PostVWCGatewayVeWorkVoiceIncorporateResponse
  property_count: 2
  slug: weydub-com-post-vwcgateway-ve-work-voice-incorporate-response
- name: PostVWCVeImageTranslateTaskLaunchRequest
  property_count: 3
  slug: weydub-com-post-vwcve-image-translate-task-launch-request
- name: PostVWCVeImageTranslateTaskQueryResponse
  property_count: 2
  slug: weydub-com-post-vwcve-image-translate-task-query-response
jsonld:
- class_count: 19
  name: Weydub Com Context
  property_count: 32
  slug: weydub-com-context
layout: provider
modified: '2026-11-21'
name: Weydub
nav: Providers
network: true
overview: 'Weydub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Media Localization, Video Processing, Subtitle Generation, and Image Translation.


  The Weydub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Weydub''s developer surface includes authentication, getting-started guide, documentation, pricing, and 14 more developer resources.'
plans:
- name: Weydub Plans Pricing
  plan_count: 7
  slug: weydub-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Weydub API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 4
  slug: weydub-com-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 35.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.86
  coverage:
    artifact_dirs: 17
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 32.6
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Weydub Authentication
  slug: weydub-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Weydub Domain Security
  slug: weydub-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: weydub-com
tags:
- Artificial Intelligence
- Media Localization
- Video Processing
- Subtitle Generation
- Image Translation
website: https://weydub.com
---
