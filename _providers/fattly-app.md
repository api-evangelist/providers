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
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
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
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Fattly AI Agentic Access
  operation_count: 11
  slug: fattly-app-agentic-access
  summary_line: 11 operations · 8 acting
api_count: 1
apis:
- baseURL: https://fattly.app
  baseurl_source: declared
  description: The Account API from Fattly AI — 3 operation(s) for account.
  name: Fattly AI Account API
  slug: fattly-app-account-api
- baseURL: https://fattly.app
  baseurl_source: declared
  description: Turn a product photo into ads.
  name: Fattly AI Ad Studio API
  slug: fattly-app-ad-studio-api
- baseURL: https://fattly.app
  baseurl_source: declared
  description: The Audio API from Fattly AI — 1 operation(s) for audio.
  name: Fattly AI Audio API
  slug: fattly-app-audio-api
- baseURL: https://fattly.app
  baseurl_source: declared
  description: The Images API from Fattly AI — 3 operation(s) for images.
  name: Fattly AI Images API
  slug: fattly-app-images-api
- baseURL: https://fattly.app
  baseurl_source: declared
  description: The Video API from Fattly AI — 2 operation(s) for video.
  name: Fattly AI Video API
  slug: fattly-app-video-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/fattly-app/capabilities/fattly-app-capability-edges.yml
  title: Fattly AI Business Capability Map
  type: CapabilityMap
  url: capabilities/fattly-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fattly-app/agentic-access/fattly-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fattly-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fattly-app/plans/fattly-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fattly-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fattly-app/rules/fattly-app-rules.yml
  title: ''
  type: Spectral
  url: rules/fattly-app-rules.yml
- group: design
  href: https://artifacts.apis.io/fattly-app/json-ld/fattly-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fattly-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/fattly-app/vocabulary/fattly-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fattly-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fattly-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fattly-app/data-model/fattly-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fattly-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/fattly-app/security/fattly-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fattly-app-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/fattly-app/errors/fattly-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fattly-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fattly-app/conformance/fattly-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fattly-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fattly-app/llms/fattly-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fattly-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/fattly-app/well-known/fattly-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fattly-app-security.txt
- group: agent
  href: https://artifacts.apis.io/fattly-app/well-known/fattly-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fattly-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/fattly-app/hosts/fattly-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fattly-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/fattly-app/vendors/fattly-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fattly-app-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://fattly.app/pricing
- group: start
  title: ''
  type: Login
  url: https://fattly.app/login
- group: company
  title: ''
  type: Blog
  url: https://fattly.app/blog
- group: auth
  href: https://artifacts.apis.io/fattly-app/authentication/fattly-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fattly-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fattly-app/security/fattly-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fattly-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fattly-app/security/fattly-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fattly-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fattly.app/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://fattly.app/openapi.json
  - status: 401
    url: https://fattly.app/api/mcp
  - status: 200
    url: https://fattly.app/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: Fattly AI is a web application at fattly.app offering AI-powered image, video, voiceover and ad generation. Users can create professional marketing content from simple prompts using 40+ AI models, with a free credit start and pay-as-you-go credits. The platform targets marketers, e‑commerce sellers and content creators, providing tools for image, video, text‑to‑speech, avatar creation and more.
image: https://fattly.app/opengraph-image.png
jsonld:
- class_count: 1
  name: Fattly App Context
  property_count: 1
  slug: fattly-app-context
layout: provider
modified: '2026-11-07'
name: Fattly AI
nav: Providers
network: true
overview: 'Fattly AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Ad Studio API, Audio API, and 2 more. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Marketing, and Content Creation.


  The Fattly AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fattly AI''s developer surface includes pricing, engineering blog, authentication, and 20 more developer resources.'
plans:
- name: Fattly AI Plans Pricing
  plan_count: 7
  slug: fattly-app-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Fattly AI API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 4
  slug: fattly-app-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 17.9
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.18
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 58.5
    developer_ergonomics: 15.7
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fattly AI Authentication
  slug: fattly-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fattly AI Domain Security
  slug: fattly-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fattly AI Vulnerability Disclosure
  slug: fattly-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: generate-media
  slug: fattly-app-generate-media
  url: https://artifacts.apis.io/fattly-app/skills/fattly-app-generate-media.md
slug: fattly-app
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Marketing
- Content Creation
website: https://fattly.app/
---
