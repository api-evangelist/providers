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
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SeedAudio Agentic Access
  operation_count: 4
  slug: seedaudio-now-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://seedaudio.now
  baseurl_source: declared
  description: The Audio API from SeedAudio — 3 operation(s) for audio.
  name: SeedAudio Audio API
  slug: seedaudio-now-audio-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/seedaudio-now/capabilities/seedaudio-now-capability-edges.yml
  title: SeedAudio Business Capability Map
  type: CapabilityMap
  url: capabilities/seedaudio-now-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/seedaudio-now/agentic-access/seedaudio-now-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seedaudio-now-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/seedaudio-now/plans/seedaudio-now-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seedaudio-now-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seedaudio-now/rules/seedaudio-now-rules.yml
  title: ''
  type: Spectral
  url: rules/seedaudio-now-rules.yml
- group: design
  href: https://artifacts.apis.io/seedaudio-now/json-ld/seedaudio-now-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seedaudio-now-context.jsonld
- group: design
  href: https://artifacts.apis.io/seedaudio-now/vocabulary/seedaudio-now-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seedaudio-now-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/seedaudio-now/data-model/seedaudio-now-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seedaudio-now-data-model.yml
- group: design
  href: https://artifacts.apis.io/seedaudio-now/conventions/seedaudio-now-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/seedaudio-now-conventions.yml
- group: design
  href: https://artifacts.apis.io/seedaudio-now/conventions/seedaudio-now-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seedaudio-now-conventions.yml
- group: design
  href: https://artifacts.apis.io/seedaudio-now/errors/seedaudio-now-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seedaudio-now-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seedaudio-now/conformance/seedaudio-now-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seedaudio-now-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seedaudio-now/llms/seedaudio-now-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seedaudio-now-llms.txt
- group: other
  href: https://artifacts.apis.io/seedaudio-now/hosts/seedaudio-now-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seedaudio-now-hosts.yml
- group: other
  href: https://artifacts.apis.io/seedaudio-now/vendors/seedaudio-now-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seedaudio-now-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seedaudio.now/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://seedaudio.now/sign-up?callbackUrl=%2F%23generator
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seedaudio.now/privacy-policy
- group: auth
  href: https://artifacts.apis.io/seedaudio-now/authentication/seedaudio-now-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seedaudio-now-authentication.yml
- group: auth
  href: https://artifacts.apis.io/seedaudio-now/security/seedaudio-now-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seedaudio-now-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seedaudio.now/
- group: docs
  title: ''
  type: Documentation
  url: https://seedaudio.now/openapi
- group: docs
  title: ''
  type: APIReference
  url: https://seedaudio.now/openapi
- group: commercial
  title: ''
  type: Pricing
  url: https://seedaudio.now/pricing
- group: company
  title: ''
  type: Blog
  url: https://seedaudio.now/blog
- group: agent
  title: ''
  type: MCP
  url: https://seedaudio.now/mcp
created: '2026-11-23'
description: SeedAudio is an AI-powered audio generation platform that creates dialogue, music, ambience, and sound effects from text prompts and optional image or audio references. It supports ByteDance's Seed Audio 1.0 model, offering customizable voice generation, credit packs, and subscription plans for creators, developers, and enterprises. The service emphasizes ease of use with a web interface, API access, and detailed documentation, targeting media production, gaming, podcasting, and advertising use cases.
image: https://seedaudio.now/seedaudio/og-home.png
json_schemas:
- name: AudioInput
  property_count: 11
  slug: seedaudio-now-audio-input
- name: AudioTask
  property_count: 8
  slug: seedaudio-now-audio-task
jsonld:
- class_count: 3
  name: Seedaudio Now Context
  property_count: 18
  slug: seedaudio-now-context
layout: provider
modified: '2026-11-23'
name: SeedAudio
nav: Providers
network: true
overview: 'SeedAudio publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Audio API. Tagged areas include Company, Artificial Intelligence, Audio Generation, Media, and Software-as-a-Service.


  The SeedAudio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SeedAudio''s developer surface includes signup flow, authentication, documentation, API reference, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: SeedAudio Plans Pricing
  plan_count: 3
  slug: seedaudio-now-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: SeedAudio API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: seedaudio-now-rules
score:
  band: developing
  composite: 45.7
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
    base: 45.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.74
  coverage:
    artifact_dirs: 24
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 63.9
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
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
  name: SeedAudio Authentication
  slug: seedaudio-now-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SeedAudio Domain Security
  slug: seedaudio-now-domain-security
  summary_line: TLSv1.3 · DMARC
slug: seedaudio-now
tags:
- Company
- Artificial Intelligence
- Audio Generation
- Media
- Software-as-a-Service
website: https://seedaudio.now/
---
