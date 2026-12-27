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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A free, read‑only JSON API providing car repair cost and trouble‑code data.
  name: Oil & Miles API
  slug: oil-miles-api
- baseURL: https://oilandmiles.com
  baseurl_source: declared
  description: Oil & Miles API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider's own document.
  name: Oil & Miles API
  slug: oilandmiles-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/oilandmiles/rules/oilandmiles-rules.yml
  title: ''
  type: Spectral
  url: rules/oilandmiles-rules.yml
- group: design
  href: https://artifacts.apis.io/oilandmiles/json-ld/oilandmiles-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oilandmiles-context.jsonld
- group: design
  href: https://artifacts.apis.io/oilandmiles/vocabulary/oilandmiles-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oilandmiles-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oilandmiles/data-model/oilandmiles-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oilandmiles-data-model.yml
- group: design
  href: https://artifacts.apis.io/oilandmiles/conformance/oilandmiles-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oilandmiles-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oilandmiles/llms/oilandmiles-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oilandmiles-llms.txt
- group: other
  href: https://artifacts.apis.io/oilandmiles/hosts/oilandmiles-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oilandmiles-hosts.yml
- group: other
  href: https://artifacts.apis.io/oilandmiles/vendors/oilandmiles-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oilandmiles-vendors.yml
- group: auth
  href: https://artifacts.apis.io/oilandmiles/security/oilandmiles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oilandmiles-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oilandmiles.com
- group: docs
  title: ''
  type: Documentation
  url: https://oilandmiles.com/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://oilandmiles.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://oilandmiles.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://oilandmiles.com/about
- group: operate
  title: ''
  type: Support
  url: https://oilandmiles.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oilandmiles.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oilandmiles.com/terms
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://oilandmiles.com/api/mcp
  - status: 200
    url: https://oilandmiles.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: 'Oil & Miles is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://oilandmiles.com/assets/img/og/home.jpg
json_schemas:
- name: GetApiV1CodesCodeJsonResponse
  property_count: 4
  slug: oilandmiles-get-api-v1-codes-code-json-response
- name: GetApiV1CoolantJsonResponse
  property_count: 4
  slug: oilandmiles-get-api-v1-coolant-json-response
- name: GetApiV1CoolantMakeModelYearJsonResponse
  property_count: 4
  slug: oilandmiles-get-api-v1-coolant-make-model-year-json-response
- name: GetApiV1CostsJobJsonResponse
  property_count: 4
  slug: oilandmiles-get-api-v1-costs-job-json-response
- name: GetApiV1CostsJsonResponse
  property_count: 4
  slug: oilandmiles-get-api-v1-costs-json-response
- name: GetApiV1CoverageMakeModelYearJsonResponse
  property_count: 4
  slug: oilandmiles-get-api-v1-coverage-make-model-year-json-response
jsonld:
- class_count: 8
  name: Oilandmiles Context
  property_count: 7
  slug: oilandmiles-context
layout: provider
modified: '2026-11-25'
name: Oil & Miles
nav: Providers
network: true
overview: 'Oil & Miles is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Data, Car Repair, and Maintenance.


  The Oil & Miles catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oil & Miles'' developer surface includes documentation, API reference, getting-started guide, support, and 13 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Oil & Miles API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: oilandmiles-rules
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 25.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.46
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 25.4
    developer_ergonomics: 41.9
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.5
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oil & Miles Domain Security
  slug: oilandmiles-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: oilandmiles
tags:
- Automotive
- Data
- Car Repair
- Maintenance
website: https://oilandmiles.com
---
