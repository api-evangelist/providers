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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: LeadChange Data API provides US compliance data including minimum wage rates, payroll taxes, paid leave policies, and payroll dates.
  name: LeadChange Data API
  slug: leadchange-data-api
- baseURL: https://leadchangegroup.com
  baseurl_source: declared
  description: LeadChange Group API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: LeadChange Group API
  slug: leadchangegroup-com-api
artifact_total: 10
asyncapis:
- description: ''
  name: Leadchangegroup Com Webhooks
  slug: leadchangegroup-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/rules/leadchangegroup-com-rules.yml
  title: ''
  type: Spectral
  url: rules/leadchangegroup-com-rules.yml
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/json-ld/leadchangegroup-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadchangegroup-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/vocabulary/leadchangegroup-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadchangegroup-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/asyncapi/leadchangegroup-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/leadchangegroup-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/data-model/leadchangegroup-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadchangegroup-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/leadchangegroup-com/changelog/leadchangegroup-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/leadchangegroup-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://leadchangegroup.com/security/
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/conformance/leadchangegroup-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadchangegroup-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadchangegroup-com/llms/leadchangegroup-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadchangegroup-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/leadchangegroup-com/well-known/leadchangegroup-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leadchangegroup-com-security.txt
- group: agent
  href: https://artifacts.apis.io/leadchangegroup-com/well-known/leadchangegroup-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadchangegroup-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadchangegroup-com/hosts/leadchangegroup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadchangegroup-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadchangegroup-com/vendors/leadchangegroup-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadchangegroup-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://leadchangegroup.com/data/api/webhooks/
- group: operate
  title: ''
  type: ChangeLog
  url: https://leadchangegroup.com/data/api/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://leadchangegroup.com/onboarding-software/
- group: auth
  href: https://artifacts.apis.io/leadchangegroup-com/security/leadchangegroup-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leadchangegroup-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leadchangegroup-com/security/leadchangegroup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadchangegroup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadchangegroup.com/data/api/
- group: docs
  title: ''
  type: Documentation
  url: https://leadchangegroup.com/data/api/reference/
coverage:
  checked: '2026-12-09'
  detail: OpenAPI spec at /api/compliance/v1/openapi.json returns 401, requiring an API key.
  evidence:
  - status: 401
    url: https://leadchangegroup.com/api/compliance/v1/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-09'
description: LeadChange Data API provides US compliance data including minimum wage rates, payroll taxes, paid leave policies, and payroll dates. The data is sourced from official government publications, verified with source URLs and verification timestamps for each record. Users can retrieve the information as JSON for any date, with free tier access and paid plans for higher usage. The service aims to simplify compliance reporting for businesses across all states and cities.
json_schemas:
- name: GetV1ChangesResponse
  property_count: 13
  slug: leadchangegroup-com-get-v1-changes-response
- name: GetV1MinimumWageResponse
  property_count: 12
  slug: leadchangegroup-com-get-v1-minimum-wage-response
- name: GetV1PayrollCalendarResponse
  property_count: 12
  slug: leadchangegroup-com-get-v1-payroll-calendar-response
jsonld:
- class_count: 3
  name: Leadchangegroup Com Context
  property_count: 30
  slug: leadchangegroup-com-context
layout: provider
modified: '2026-12-09'
name: LeadChange Group
nav: Providers
network: true
overview: 'LeadChange Group is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, US Compliance, Payroll, Minimum Wage, and Data API.


  The LeadChange Group catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LeadChange Group''s developer surface includes changelog, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: LeadChange Group API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: leadchangegroup-com-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.85
      facet: regulatory
      mean: 18.8
      score: 24.5
      weight: 0.15
    base: 28.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.13
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 31.0
    developer_ergonomics: 20.9
    discoverability: 80.4
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 24.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LeadChange Group Domain Security
  slug: leadchangegroup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LeadChange Group Vulnerability Disclosure
  slug: leadchangegroup-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: leadchangegroup-com
tags:
- Company
- US Compliance
- Payroll
- Minimum Wage
- Data API
website: https://leadchangegroup.com/data/api/
---
