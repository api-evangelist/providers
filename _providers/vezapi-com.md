---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    idempotency: documented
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
  score: 20.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Unified AI API for generating and processing video, images, and audio.
  name: VezAPI
  slug: vezapi
- baseURL: https://api.vezapi.com
  baseurl_source: declared
  description: 'VezAPI API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: VezAPI API
  slug: vezapi-com-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/vezapi-com/capabilities/vezapi-com-capability-edges.yml
  title: VezAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/vezapi-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/vezapi-com/plans/vezapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vezapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vezapi-com/rules/vezapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vezapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vezapi-com/json-ld/vezapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vezapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vezapi-com/vocabulary/vezapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vezapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vezapi-com/data-model/vezapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vezapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vezapi-com/conventions/vezapi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vezapi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vezapi-com/conventions/vezapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vezapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vezapi-com/authentication/vezapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vezapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/vezapi-com/conformance/vezapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vezapi-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/vezapi-com/hosts/vezapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vezapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vezapi-com/vendors/vezapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vezapi-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://vezapi.com/login/?next=%2F
- group: start
  title: ''
  type: GettingStarted
  url: https://vezapi.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/vezapi-com/security/vezapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vezapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vezapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://vezapi.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://vezapi.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vezapi.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vezapi.com/privacy/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://api.vezapi.com/mcp
  - status: 200
    url: https://vezapi.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: VezAPI provides a unified AI API for generating and processing video, images, and audio. Users can create, edit, upscale, and transform media across multiple modalities using a single credit‑based system with transparent pricing. The platform offers models from providers such as OpenAI, Google, ByteDance, and Suno, supporting tasks like text‑to‑video, image generation, background removal, lip‑sync, speech‑to‑text, and text‑to‑speech, all accessible via a straightforward REST endpoint.
json_schemas:
- name: GetApiV1JobsRecordinfoResponse
  property_count: 4
  slug: vezapi-com-get-api-v1-jobs-recordinfo-response
jsonld:
- class_count: 1
  name: Vezapi Com Context
  property_count: 4
  slug: vezapi-com-context
layout: provider
modified: '2026-11-16'
name: VezAPI
nav: Providers
network: true
overview: 'VezAPI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Image, Audio, and Credit-based.


  The VezAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VezAPI''s developer surface includes authentication, getting-started guide, documentation, pricing, and 16 more developer resources.'
plans:
- name: VezAPI Plans Pricing
  plan_count: 5
  slug: vezapi-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: VezAPI API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: vezapi-com-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 32.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.51
  coverage:
    artifact_dirs: 19
    catalog_earned: 58.2
    catalog_earned_first_party: 12.0
    catalog_gap: 56.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 32.6
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.5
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
  name: VezAPI Authentication
  slug: vezapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VezAPI Domain Security
  slug: vezapi-com-domain-security
  summary_line: TLSv1.3
slug: vezapi-com
tags:
- Artificial Intelligence
- Video
- Image
- Audio
- Credit-based
website: https://vezapi.com
---
