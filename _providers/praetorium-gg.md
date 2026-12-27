---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: paginated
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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only search and retrieval API for the Praetorium Warhammer 40,000 reference data.
  name: Praetorium Reference API
  slug: praetorium-reference-api
- baseURL: http://praetorium.gg
  baseurl_source: declared
  description: Read-only search and retrieval for the verified Warhammer 40,000 community reference used by Praetorium.
  name: Praetorium game reference API V1 API
  slug: praetorium-game-reference-api-v1-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/praetorium-gg/rules/praetorium-gg-rules.yml
  title: ''
  type: Spectral
  url: rules/praetorium-gg-rules.yml
- group: design
  href: https://artifacts.apis.io/praetorium-gg/json-ld/praetorium-gg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/praetorium-gg-context.jsonld
- group: design
  href: https://artifacts.apis.io/praetorium-gg/vocabulary/praetorium-gg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/praetorium-gg-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/praetorium-gg/data-model/praetorium-gg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/praetorium-gg-data-model.yml
- group: design
  href: https://artifacts.apis.io/praetorium-gg/errors/praetorium-gg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/praetorium-gg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/praetorium-gg/conformance/praetorium-gg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/praetorium-gg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/praetorium-gg/llms/praetorium-gg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/praetorium-gg-llms.txt
- group: agent
  href: https://artifacts.apis.io/praetorium-gg/well-known/praetorium-gg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/praetorium-gg-well-known.yml
- group: other
  href: https://artifacts.apis.io/praetorium-gg/hosts/praetorium-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/praetorium-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/praetorium-gg/vendors/praetorium-gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/praetorium-gg-vendors.yml
- group: auth
  href: https://artifacts.apis.io/praetorium-gg/security/praetorium-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praetorium-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://praetorium.gg/
- group: docs
  title: ''
  type: Documentation
  url: https://praetorium.gg/docs
- group: docs
  title: ''
  type: APIReference
  url: https://praetorium.gg/api/reference/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://praetorium.gg/docs
- group: operate
  title: ''
  type: Support
  url: https://praetorium.gg/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://praetorium.gg/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://praetorium.gg/privacy
- group: start
  title: ''
  type: SignUp
  url: https://praetorium.gg/sign-in?join=true
- group: start
  title: ''
  type: Login
  url: https://praetorium.gg/sign-in
- group: company
  title: ''
  type: Blog
  url: https://praetorium.gg/whats-new
created: '2026-11-21'
description: Praetorium is a free, open‑source Warhammer 40,000 army builder, combat simulator, and battle tracker. It lets users create and import army rosters, simulate match‑ups, and run public games with real‑time scoring. The platform offers a web UI, Android app, and integrations with AI assistants like ChatGPT and Claude. It provides documentation, support, and a public API for developers to access roster data and game results.
image: https://praetorium.gg/api/previews/site
json_schemas:
- name: DetachmentRecord
  property_count: 5
  slug: praetorium-gg-detachment-record
- name: ProductGuide
  property_count: 5
  slug: praetorium-gg-product-guide
- name: ReferenceDocument
  property_count: 8
  slug: praetorium-gg-reference-document
- name: ReferenceIndex
  property_count: 6
  slug: praetorium-gg-reference-index
- name: ReferenceSearchResponse
  property_count: 4
  slug: praetorium-gg-reference-search-response
- name: UnitIndex
  property_count: 7
  slug: praetorium-gg-unit-index
jsonld:
- class_count: 27
  name: Praetorium Gg Context
  property_count: 84
  slug: praetorium-gg-context
layout: provider
modified: '2026-11-21'
name: Praetorium
nav: Providers
network: true
overview: 'Praetorium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including game reference API V1 API, and 1 more. Tagged areas include Warhammer, Gaming, Open Source, Army Builder, and Simulator.


  The Praetorium catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Praetorium''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, engineering blog, and 15 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Praetorium API Rules
  rule_count: 36
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 3
  slug: praetorium-gg-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 36.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Praetorium Domain Security
  slug: praetorium-gg-domain-security
  summary_line: TLSv1.3 · DMARC
slug: praetorium-gg
tags:
- Warhammer
- Gaming
- Open Source
- Army Builder
- Simulator
website: https://praetorium.gg/
---
