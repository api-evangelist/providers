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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: kcaldata Agentic Access
  operation_count: 4
  slug: kcaldata-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Calorie and nutrition data API providing lookup of food items.
  name: kcaldata API
  slug: api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/kcaldata-com/agentic-access/kcaldata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kcaldata-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kcaldata-com/rules/kcaldata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kcaldata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kcaldata-com/json-ld/kcaldata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kcaldata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kcaldata-com/vocabulary/kcaldata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kcaldata-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kcaldata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kcaldata-com/data-model/kcaldata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kcaldata-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kcaldata-com/errors/kcaldata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kcaldata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kcaldata-com/conformance/kcaldata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kcaldata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kcaldata-com/llms/kcaldata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kcaldata-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kcaldata-com/hosts/kcaldata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kcaldata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kcaldata-com/vendors/kcaldata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kcaldata-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kcaldata-com/security/kcaldata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kcaldata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kcaldata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.kcaldata.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.kcaldata.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kcaldata.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kcaldata.com/privacy
- group: agent
  title: ''
  type: llms
  url: https://kcaldata.com/llms.txt
created: '2026-11-13'
description: 'kcaldata-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
jsonld:
- class_count: 3
  name: Kcaldata Com Context
  property_count: 7
  slug: kcaldata-com-context
layout: provider
modified: '2026-11-13'
name: kcaldata
nav: Providers
network: true
overview: 'kcaldata is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Nutrition API, Calorie Data, Machine‑Readable API, Agentic Payments, and USDC.


  The kcaldata catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  kcaldata''s developer surface includes documentation, API reference, and 16 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: kcaldata API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: kcaldata-com-rules
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 19.5
      score: 11.0
      weight: 0.15
    base: 18.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.33
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 7.9
    developer_ergonomics: 22.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kcaldata-com/kcaldata-com-2026-12-08T222535.png
security:
- kind: domain-security
  name: kcaldata Domain Security
  slug: kcaldata-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kcaldata-com
tags:
- Nutrition API
- Calorie Data
- Machine‑Readable API
- Agentic Payments
- USDC
website: https://kcaldata.com/
---
