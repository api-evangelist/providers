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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides REST API for Norwegian company information, including corporate structures, ownership, and financial data.
  name: Firmaradar API
  slug: firmaradar-api
- baseURL: https://firmaradar.no
  baseurl_source: declared
  description: 'Firmaradar API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Firmaradar API
  slug: firmaradar-no-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/firmaradar-no/capabilities/firmaradar-no-capability-edges.yml
  title: Firmaradar Business Capability Map
  type: CapabilityMap
  url: capabilities/firmaradar-no-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/firmaradar-no/rules/firmaradar-no-rules.yml
  title: ''
  type: Spectral
  url: rules/firmaradar-no-rules.yml
- group: design
  href: https://artifacts.apis.io/firmaradar-no/json-ld/firmaradar-no-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/firmaradar-no-context.jsonld
- group: design
  href: https://artifacts.apis.io/firmaradar-no/vocabulary/firmaradar-no-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/firmaradar-no-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/firmaradar-no/data-model/firmaradar-no-data-model.yml
  title: ''
  type: DataModel
  url: data-model/firmaradar-no-data-model.yml
- group: design
  href: https://artifacts.apis.io/firmaradar-no/conformance/firmaradar-no-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firmaradar-no-conformance.yml
- group: agent
  href: https://artifacts.apis.io/firmaradar-no/well-known/firmaradar-no-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firmaradar-no-well-known.yml
- group: other
  href: https://artifacts.apis.io/firmaradar-no/hosts/firmaradar-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firmaradar-no-hosts.yml
- group: other
  href: https://artifacts.apis.io/firmaradar-no/vendors/firmaradar-no-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firmaradar-no-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://firmaradar.no/status
- group: auth
  href: https://artifacts.apis.io/firmaradar-no/security/firmaradar-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firmaradar-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firmaradar.no/
- group: docs
  title: ''
  type: Documentation
  url: https://firmaradar.no/dokumentasjon
- group: commercial
  title: ''
  type: Pricing
  url: https://firmaradar.no/prising
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firmaradar.no/bruksvilkaar
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firmaradar.no/personvern
- group: operate
  title: ''
  type: Support
  url: https://firmaradar.no/logg-inn
coverage:
  checked: '2026-11-08'
  detail: API documentation is served as a JavaScript-rendered page without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://apidocs.firmaradar.no/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Firmaradar.no provides structured access to Norwegian company information, including corporate structures, ownership, and financial data. Designed for AI agents and automation, it offers a REST API, web portal, and event‑driven webhooks. Data is sourced directly from Brønnøysundregistrene and updated nightly, ensuring up‑to‑date records for KYC, AML, credit assessments, and sales intelligence.
image: https://firmaradar.no/static/img/og.jpg
json_schemas:
- name: GetApiV1AmlReportReportidResponse
  property_count: 2
  slug: firmaradar-no-get-api-v1-aml-report-reportid-response
- name: GetApiV1RisikoscoringDisclaimerResponse
  property_count: 6
  slug: firmaradar-no-get-api-v1-risikoscoring-disclaimer-response
- name: GetCompanyOrgnrResponse
  property_count: 2
  slug: firmaradar-no-get-company-orgnr-response
- name: PostApiV1NaceSubscriptionsRequest
  property_count: 4
  slug: firmaradar-no-post-api-v1-nace-subscriptions-request
- name: PostApiV1RisikoscoringConfirmDisclaimerRequest
  property_count: 2
  slug: firmaradar-no-post-api-v1-risikoscoring-confirm-disclaimer-request
- name: PostFirmaradarWebhookRequest
  property_count: 4
  slug: firmaradar-no-post-firmaradar-webhook-request
jsonld:
- class_count: 8
  name: Firmaradar No Context
  property_count: 15
  slug: firmaradar-no-context
layout: provider
modified: '2026-11-08'
name: Firmaradar
nav: Providers
network: true
overview: 'Firmaradar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, KYC, AML, and Credit.


  The Firmaradar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Firmaradar''s developer surface includes documentation, pricing, support, and 14 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Firmaradar API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: firmaradar-no-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 25.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.2
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 26.2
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Firmaradar Domain Security
  slug: firmaradar-no-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: firmaradar-no
tags:
- Company
- Data
- KYC
- AML
- Credit
website: https://firmaradar.no/
---
