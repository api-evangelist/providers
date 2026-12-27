---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Schoolable Agentic Access
  operation_count: 68
  slug: schoolable-agentic-access
  summary_line: 68 operations · 33 acting
api_count: 2
apis:
- baseURL: https://api.schoolablesandbox.com
  baseurl_source: declared
  description: The Auth API from Schoolable, for auth.
  name: Schoolable Auth API
  slug: schoolable-auth-api
- baseURL: https://api.schoolablesandbox.com
  baseurl_source: declared
  description: The Core API from Schoolable, for core.
  name: Schoolable Core API
  slug: schoolable-core-api
- baseURL: https://api.schoolablesandbox.com
  baseurl_source: declared
  description: The Finance API from Schoolable, for finance.
  name: Schoolable Finance API
  slug: schoolable-finance-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/schoolable/agentic-access/schoolable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/schoolable-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/schoolable/rules/schoolable-rules.yml
  title: ''
  type: Spectral
  url: rules/schoolable-rules.yml
- group: design
  href: https://artifacts.apis.io/schoolable/json-ld/schoolable-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/schoolable-context.jsonld
- group: design
  href: https://artifacts.apis.io/schoolable/vocabulary/schoolable-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/schoolable-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/schoolable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/schoolable/data-model/schoolable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/schoolable-data-model.yml
- group: design
  href: https://artifacts.apis.io/schoolable/conventions/schoolable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/schoolable-conventions.yml
- group: design
  href: https://artifacts.apis.io/schoolable/lifecycle/schoolable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/schoolable-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/schoolable/errors/schoolable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/schoolable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/schoolable/conformance/schoolable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/schoolable-conformance.yml
- group: other
  href: https://artifacts.apis.io/schoolable/hosts/schoolable-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/schoolable-hosts.yml
- group: build
  href: https://artifacts.apis.io/schoolable/integrations/schoolable-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/schoolable-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/schoolable/vendors/schoolable-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/schoolable-vendors.yml
- group: auth
  href: https://artifacts.apis.io/schoolable/authentication/schoolable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/schoolable-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://schoolable.co
- group: auth
  href: https://artifacts.apis.io/schoolable/security/schoolable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schoolable-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/schoolable
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/schoolable/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/schoolable/docs/blob/main/home/quickstart.mdx
created: '2026-12-23'
description: Schoolable is a Lagos, Nigeria school-finance company backed by Y Combinator that helps schools collect fees, run payroll, issue student cash cards and wallets, and keep every naira accounted for. Its website currently serves a 'Coming soon' page. The Schoolable Gateway REST API, published as an OpenAPI document in the company's public GitHub docs repository, covers authentication, wallets, cards and NFC ePOS transactions, savings, invoices, payroll beneficiaries, orders, attendance and organization membership; companion GraphQL services were documented on an Apollo endpoint in the same sandbox.
json_schemas:
- name: Card
  property_count: 14
  slug: schoolable-card
- name: CreateEposOrderRequestPayload
  property_count: 10
  slug: schoolable-create-epos-order-request-payload
- name: GetStudentsRecordResponse
  property_count: 7
  slug: schoolable-get-students-record-response
- name: ReadycashCallbackResponseDto
  property_count: 6
  slug: schoolable-readycash-callback-response-dto
- name: RestCreateOrganizationPayload
  property_count: 11
  slug: schoolable-rest-create-organization-payload
- name: WalletTransactionStatementPayload
  property_count: 6
  slug: schoolable-wallet-transaction-statement-payload
jsonld:
- class_count: 107
  name: Schoolable Context
  property_count: 167
  slug: schoolable-context
layout: provider
modified: '2026-12-23'
name: Schoolable
nav: Providers
network: true
overview: 'Schoolable publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Auth API, Core API, and Finance API. Tagged areas include Company, Education, Fintech, Payments, and Payroll.


  The Schoolable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Schoolable''s developer surface includes authentication, documentation, getting-started guide, and 16 more developer resources.'
plans:
- name: Schoolable Plans Pricing
  plan_count: 0
  slug: schoolable-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Schoolable Rate Limits
  slug: schoolable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Schoolable API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 5
  slug: schoolable-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 19.5
      score: 9.3
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 26.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.13
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 40.4
    developer_ergonomics: 34.3
    discoverability: 62.5
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Schoolable Authentication
  slug: schoolable-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Schoolable Domain Security
  slug: schoolable-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: manage-student-card
  slug: schoolable-manage-student-card
  url: https://artifacts.apis.io/schoolable/skills/schoolable-manage-student-card.md
- name: student-savings
  slug: schoolable-student-savings
  url: https://artifacts.apis.io/schoolable/skills/schoolable-student-savings.md
slug: schoolable
tags:
- Company
- Education
- Fintech
- Payments
- Payroll
- Schools
- Wallets
- Nigeria
website: https://schoolable.co
---
