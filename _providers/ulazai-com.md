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
    consent_identity: signal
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
    operation_distinctiveness: false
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for UlazAI as documented in the public developer docs.
  name: UlazAI API
  slug: ulazai-api
- baseURL: https://ulazai.com
  baseurl_source: declared
  description: UlazAI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: UlazAI API
  slug: ulazai-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/ulazai-com/capabilities/ulazai-com-capability-edges.yml
  title: UlazAI Business Capability Map
  type: CapabilityMap
  url: capabilities/ulazai-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ulazai-com/plans/ulazai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ulazai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ulazai-com/rules/ulazai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ulazai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ulazai-com/json-ld/ulazai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ulazai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ulazai-com/vocabulary/ulazai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ulazai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ulazai-com/data-model/ulazai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ulazai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ulazai-com/conventions/ulazai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ulazai-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ulazai-com/authentication/ulazai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ulazai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ulazai-com/conformance/ulazai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ulazai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ulazai-com/well-known/ulazai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ulazai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ulazai-com/hosts/ulazai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ulazai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ulazai-com/vendors/ulazai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ulazai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ulazai.com/terms/
- group: operate
  title: ''
  type: Roadmap
  url: https://ulazai.com/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ulazai.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://ulazai.com/login/
- group: docs
  title: ''
  type: Documentation
  url: https://ulazai.com/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://ulazai.com/changelog/
- group: docs
  title: ''
  type: APIReference
  url: https://ulazai.com/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://ulazai.com/docs/agent-quickstart
- group: auth
  href: https://artifacts.apis.io/ulazai-com/security/ulazai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ulazai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ulazai.com/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; the public docs provide only HTML reference.
  evidence:
  - status: 0
    url: https://api.ulazai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: UlazAI offers AI-powered tools for generating images, videos, and music. The platform provides a unified credit wallet that users can spend across its Image Studio, Video Studio, Music Studio, and API. It targets creators, marketers, and sellers who need content such as product photos, ads, and audio tracks.
image: https://ulazai.com/static/marketing/showcase/ulazai-og-default.jpg
json_schemas:
- name: GetApiV1MusicStudioResponse
  property_count: 2
  slug: ulazai-com-get-api-v1-music-studio-response
- name: PostApiV1GenerateRequest
  property_count: 5
  slug: ulazai-com-post-api-v1-generate-request
- name: PostApiV1GenerateResponse
  property_count: 3
  slug: ulazai-com-post-api-v1-generate-response
- name: PostApiV1VideoStudioGenerateRequest
  property_count: 19
  slug: ulazai-com-post-api-v1-video-studio-generate-request
- name: PostApiV1VideoStudioGenerateResponse
  property_count: 6
  slug: ulazai-com-post-api-v1-video-studio-generate-response
- name: PostJobsWithRequest
  property_count: 8
  slug: ulazai-com-post-jobs-with-request
jsonld:
- class_count: 27
  name: Ulazai Com Context
  property_count: 39
  slug: ulazai-com-context
layout: provider
modified: '2026-11-27'
name: UlazAI
nav: Providers
network: true
overview: 'UlazAI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Image Generation, AI Video Generation, AI Music Generation, Creative Studio, and Credits wallet.


  The UlazAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UlazAI''s developer surface includes authentication, documentation, changelog, API reference, getting-started guide, and 17 more developer resources.'
plans:
- name: UlazAI Plans Pricing
  plan_count: 6
  slug: ulazai-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: UlazAI API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 2
  slug: ulazai-com-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 36.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.18
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.1
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: UlazAI Authentication
  slug: ulazai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: UlazAI Domain Security
  slug: ulazai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ulazai-com
tags:
- AI Image Generation
- AI Video Generation
- AI Music Generation
- Creative Studio
- Credits wallet
- Creators
- Marketers
website: https://ulazai.com/
---
