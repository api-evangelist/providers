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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Everything you need to build with WoWSQL – from quick starts to advanced guides on database, auth, storage, and realtime.
  name: WoWSQL API
  slug: wowsql-api
- description: WoWSQL Technologies Private Limited API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: WoWSQL Technologies Private Limited API
  slug: wowsql-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/wowsql-com/capabilities/wowsql-com-capability-edges.yml
  title: WoWSQL Technologies Private Limited Business Capability Map
  type: CapabilityMap
  url: capabilities/wowsql-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/wowsql-com/plans/wowsql-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wowsql-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wowsql-com/rules/wowsql-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wowsql-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wowsql-com/json-ld/wowsql-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wowsql-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wowsql-com/vocabulary/wowsql-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wowsql-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wowsql-com/data-model/wowsql-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wowsql-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/wowsql-com/authentication/wowsql-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wowsql-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/wowsql-com/conformance/wowsql-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wowsql-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wowsql-com/llms/wowsql-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wowsql-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wowsql-com/well-known/wowsql-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wowsql-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wowsql-com/hosts/wowsql-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wowsql-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wowsql.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://wowsql.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wowsql.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.wowsql.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://wowsql.com/docs/self-hosting/docker-setup-docs
- group: auth
  href: https://artifacts.apis.io/wowsql-com/security/wowsql-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wowsql-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wowsql.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wowsql.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://wowsql.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://wowsql.com/blog
- group: operate
  title: ''
  type: Support
  url: https://wowsql.com/contact
coverage:
  checked: '2026-11-30'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://wowsql.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: WoWSQL Technologies Private Limited provides an Indian Backend-as-a-Service platform that offers managed PostgreSQL databases, authentication, storage, and real‑time capabilities. It targets developers seeking a Supabase‑like solution with auto‑generated REST APIs, SDKs for multiple languages, and AI‑assisted query writing. The service includes a dashboard, extensive documentation, and a free tier, positioning itself as a local alternative for building modern applications quickly and securely.
image: https://wowsql.com/opengraph-image?13089de81a2a6f6e
json_schemas:
- name: PostAuthV1LoginRequest
  property_count: 3
  slug: wowsql-com-post-auth-v1-login-request
- name: PostAuthV1SignupRequest
  property_count: 4
  slug: wowsql-com-post-auth-v1-signup-request
- name: PostAuthV12FaRecoveryCodesRequest
  property_count: 2
  slug: wowsql-com-post-auth-v12-fa-recovery-codes-request
- name: PostAuthV12FaVerifyLoginRequest
  property_count: 3
  slug: wowsql-com-post-auth-v12-fa-verify-login-request
- name: PostRealtimeV1EnableRequest
  property_count: 2
  slug: wowsql-com-post-realtime-v1-enable-request
- name: PostRestV1UsersRequest
  property_count: 3
  slug: wowsql-com-post-rest-v1-users-request
jsonld:
- class_count: 9
  name: Wowsql Com Context
  property_count: 14
  slug: wowsql-com-context
layout: provider
modified: '2026-11-28'
name: WoWSQL Technologies Private Limited
nav: Providers
network: true
overview: 'WoWSQL Technologies Private Limited is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include BaaS, PostgreSQL, Backend, Indian, and Supabase-alternative.


  The WoWSQL Technologies Private Limited catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WoWSQL Technologies Private Limited''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: WoWSQL Technologies Private Limited Plans Pricing
  plan_count: 3
  slug: wowsql-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: WoWSQL Technologies Private Limited API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: wowsql-com-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 38.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.05
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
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
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: WoWSQL Technologies Private Limited Authentication
  slug: wowsql-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: WoWSQL Technologies Private Limited Domain Security
  slug: wowsql-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wowsql-com
tags:
- BaaS
- PostgreSQL
- Backend
- Indian
- Supabase-alternative
website: https://wowsql.com/
---
