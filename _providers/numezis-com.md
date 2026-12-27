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
- description: API for Numezis platform, documented at the developer hub.
  name: Numezis API
  slug: numezis-api
- description: 'Numezis API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Numezis API
  slug: numezis-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/numezis-com/plans/numezis-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/numezis-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/numezis-com/rules/numezis-com-rules.yml
  title: ''
  type: Spectral
  url: rules/numezis-com-rules.yml
- group: design
  href: https://artifacts.apis.io/numezis-com/json-ld/numezis-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/numezis-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/numezis-com/vocabulary/numezis-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/numezis-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/numezis-com/data-model/numezis-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/numezis-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/numezis-com/authentication/numezis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/numezis-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/numezis-com/conformance/numezis-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/numezis-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/numezis-com/llms/numezis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/numezis-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/numezis-com/well-known/numezis-com-advisory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/numezis-com-advisory-security.txt
- group: agent
  href: https://artifacts.apis.io/numezis-com/well-known/numezis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/numezis-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/numezis-com/hosts/numezis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/numezis-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.numezis.com/en/terms
- group: auth
  title: ''
  type: Security
  url: https://www.numezis.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.numezis.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.numezis.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://www.numezis.com/en/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.numezis.com/en/platform/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.numezis.com/en/docs/changelog/2026-06
- group: company
  title: ''
  type: Blog
  url: https://www.numezis.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.numezis.com/en/docs/getting-started/connect-bank
- group: docs
  title: ''
  type: Documentation
  url: https://docs.numezis.com/
- group: auth
  href: https://artifacts.apis.io/numezis-com/security/numezis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numezis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://numezis.com/
coverage:
  checked: '2026-11-19'
  detail: Documentation is available but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract could be found.
  evidence:
  - status: 0
    url: https://api.numezis.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Numezis provides an autonomous AI‑driven business administration platform for Swiss small and medium‑sized enterprises. The service tracks documents, invoices, payments, approvals and payroll, and integrates with existing ERP systems such as bexio, Abacus and Odoo, as well as cloud storage and banks. All actions are subject to Swiss compliance rules and require user approval before affecting the accounting records.
image: https://www.numezis.com/og-image.png
json_schemas:
- name: PostV1InvoicesResponse
  property_count: 7
  slug: numezis-com-post-v1-invoices-response
jsonld:
- class_count: 1
  name: Numezis Com Context
  property_count: 7
  slug: numezis-com-context
layout: provider
modified: '2026-11-19'
name: Numezis
nav: Providers
network: true
overview: 'Numezis is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, AI Agents, Swiss SMEs, ERP Integration, and Payroll.


  The Numezis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Numezis'' developer surface includes authentication, pricing, changelog, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Numezis Plans Pricing
  plan_count: 4
  slug: numezis-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Numezis API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: numezis-com-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 18.8
      score: 27.6
      weight: 0.15
    base: 40.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.97
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 18.4
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 42.0
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Numezis Authentication
  slug: numezis-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Numezis Domain Security
  slug: numezis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: numezis-com
tags:
- Accounting
- AI Agents
- Swiss SMEs
- ERP Integration
- Payroll
- VAT
- Invoicing
website: https://numezis.com/
---
