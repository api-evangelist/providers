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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'HanoLab API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HanoLab API
  slug: hanolab-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/hanolab-com/capabilities/hanolab-com-capability-edges.yml
  title: HanoLab Business Capability Map
  type: CapabilityMap
  url: capabilities/hanolab-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/hanolab-com/plans/hanolab-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hanolab-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hanolab-com/rules/hanolab-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hanolab-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hanolab-com/json-ld/hanolab-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hanolab-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hanolab-com/vocabulary/hanolab-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hanolab-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hanolab-com/data-model/hanolab-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hanolab-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/hanolab-com/cli/hanolab-com-cli.yml
  title: ''
  type: CLI
  url: cli/hanolab-com-cli.yml
- group: design
  href: https://artifacts.apis.io/hanolab-com/conformance/hanolab-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hanolab-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hanolab-com/llms/hanolab-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hanolab-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hanolab-com/well-known/hanolab-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hanolab-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hanolab-com/hosts/hanolab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hanolab-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hanolab-com/vendors/hanolab-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hanolab-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hanolab.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://hanolab.com/status
- group: start
  title: ''
  type: SignUp
  url: https://hanolab.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hanolab.com/privacy
- group: auth
  href: https://artifacts.apis.io/hanolab-com/security/hanolab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hanolab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hanolab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hanolab.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hanolab.com/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://hanolab.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://hanolab.com/blog
created: '2026-11-10'
description: HanoLab is an AI-powered music creation platform that offers professional-grade tools for generating music, converting voices, separating stems, and training custom styles. It enables creators of all skill levels to produce high-quality tracks, experiment with AI-driven composition, and integrate custom AI models into their workflow. The service provides a web-based interface and APIs for seamless integration into music production pipelines, catering to musicians, developers, and content creators seeking innovative audio solutions.
json_schemas:
- name: PostApiV1AudioSeparateRequest
  property_count: 2
  slug: hanolab-com-post-api-v1-audio-separate-request
- name: PostApiV1MusicGenerateRequest
  property_count: 4
  slug: hanolab-com-post-api-v1-music-generate-request
- name: PostApiV1UploadCompleteResponse
  property_count: 2
  slug: hanolab-com-post-api-v1-upload-complete-response
- name: PostApiV1UploadRequest
  property_count: 3
  slug: hanolab-com-post-api-v1-upload-request
- name: PostApiV1VoiceConvertFlashRequest
  property_count: 3
  slug: hanolab-com-post-api-v1-voice-convert-flash-request
- name: PostApiV1VoiceConvertRequest
  property_count: 9
  slug: hanolab-com-post-api-v1-voice-convert-request
jsonld:
- class_count: 11
  name: Hanolab Com Context
  property_count: 23
  slug: hanolab-com-context
layout: provider
modified: '2026-11-10'
name: HanoLab
nav: Providers
network: true
overview: 'HanoLab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Music, Audio, Platform, and Creation.


  The HanoLab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HanoLab''s developer surface includes CLI, signup flow, documentation, API reference, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: HanoLab Plans Pricing
  plan_count: 4
  slug: hanolab-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: HanoLab API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: hanolab-com-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 35.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.78
  coverage:
    artifact_dirs: 19
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.2
    developer_ergonomics: 27.9
    discoverability: 60.7
    operational_transparency: 14.3
  previous_composite: 35.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
screenshot: https://apis.io/screenshots/hanolab-com/hanolab-com-2026-12-08T213847.png
security:
- kind: domain-security
  name: HanoLab Domain Security
  slug: hanolab-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hanolab-com
tags:
- Artificial Intelligence
- Music
- Audio
- Platform
- Creation
website: https://hanolab.com/
---
