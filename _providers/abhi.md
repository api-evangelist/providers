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
    pagination_ratio: paginated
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Abhi Open API provides endpoints for employee management, payroll, and earned wage access.
  name: Abhi Open API
  slug: abhi-open-api
- description: Abhi API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: Abhi API
  slug: abhi-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/abhi/rules/abhi-rules.yml
  title: ''
  type: Spectral
  url: rules/abhi-rules.yml
- group: design
  href: https://artifacts.apis.io/abhi/json-ld/abhi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/abhi-context.jsonld
- group: design
  href: https://artifacts.apis.io/abhi/vocabulary/abhi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/abhi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/abhi/data-model/abhi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abhi-data-model.yml
- group: design
  href: https://artifacts.apis.io/abhi/conformance/abhi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abhi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/abhi/llms/abhi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abhi-llms.txt
- group: other
  href: https://artifacts.apis.io/abhi/hosts/abhi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abhi-hosts.yml
- group: other
  href: https://artifacts.apis.io/abhi/vendors/abhi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abhi-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://abhi.com.pk/news/
- group: auth
  href: https://artifacts.apis.io/abhi/security/abhi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abhi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abhi.com.pk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://abhi.com.pk/developer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://abhi.com.pk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://abhi.com.pk/privacy
created: '2026-12-06'
description: Abhi is a fintech platform that redefines financial wellness for businesses and their employees. It offers earned wage access, payroll services, and a micro‑finance bank, serving millions of employees worldwide. The solution aims to improve financial health, provide salary advances, and integrate with corporate payroll systems, helping companies attract and retain talent while fostering employee financial stability.
json_schemas:
- name: GetUatOpenApiBanksResponse
  property_count: 4
  slug: abhi-get-uat-open-api-banks-response
- name: GetUatOpenApiBusinessResponse
  property_count: 4
  slug: abhi-get-uat-open-api-business-response
- name: GetUatOpenApiEmployeesResponse
  property_count: 13
  slug: abhi-get-uat-open-api-employees-response
- name: GetUatOpenApiOrganizationsResponse
  property_count: 2
  slug: abhi-get-uat-open-api-organizations-response
- name: GetUatOpenApiTransactionEmployeeBalanceResponse
  property_count: 4
  slug: abhi-get-uat-open-api-transaction-employee-balance-response
- name: GetUatOpenApiTransactionEmployeeHistoryResponse
  property_count: 2
  slug: abhi-get-uat-open-api-transaction-employee-history-response
jsonld:
- class_count: 18
  name: Abhi Context
  property_count: 27
  slug: abhi-context
layout: provider
modified: '2026-12-06'
name: Abhi
nav: Providers
network: true
overview: 'Abhi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payroll, Earned Wage Access, Employee Benefits, and Financial Wellness.


  The Abhi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Abhi API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: abhi-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.86
      facet: regulatory
      mean: 18.8
      score: 13.1
      weight: 0.15
    base: 20.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.82
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 19.8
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
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abhi/abhi-2026-12-08T090825.png
security:
- kind: domain-security
  name: Abhi Domain Security
  slug: abhi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: abhi
tags:
- Fintech
- Payroll
- Earned Wage Access
- Employee Benefits
- Financial Wellness
website: https://abhi.com.pk
---
