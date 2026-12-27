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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: Stubben Edge Agentic Access
  operation_count: 80
  slug: stubben-edge-agentic-access
  summary_line: 80 operations · 44 acting
api_count: 1
apis:
- baseURL: https://finance-document-generator.finance.stubbenedge.com
  baseurl_source: declared
  description: The Credit Notes API from Stubben Edge, for credit notes.
  name: Stubben Edge Credit Notes API
  slug: stubben-edge-credit-notes-api
- baseURL: https://finance-document-generator.finance.stubbenedge.com
  baseurl_source: declared
  description: The Entities API from Stubben Edge, for entities.
  name: Stubben Edge Entities API
  slug: stubben-edge-entities-api
- baseURL: https://finance-document-generator.finance.stubbenedge.com
  baseurl_source: declared
  description: The Entity Bank Accounts API from Stubben Edge, for entity bank accounts.
  name: Stubben Edge Entity Bank Accounts API
  slug: stubben-edge-entity-bank-accounts-api
- baseURL: https://finance-document-generator.finance.stubbenedge.com
  baseurl_source: declared
  description: The Finance Document Generator API API from Stubben Edge, for finance document generator api.
  name: Stubben Edge Finance Document Generator API
  slug: stubben-edge-finance-document-generator-api-api
- baseURL: https://finance-document-generator.finance.stubbenedge.com
  baseurl_source: declared
  description: The Health API from Stubben Edge, for health.
  name: Stubben Edge Health API
  slug: stubben-edge-health-api
- baseURL: https://finance-document-generator.finance.stubbenedge.com
  baseurl_source: declared
  description: The Invoices API from Stubben Edge, for invoices.
  name: Stubben Edge Invoices API
  slug: stubben-edge-invoices-api
- baseURL: https://finance-document-generator.finance.stubbenedge.com
  baseurl_source: declared
  description: The Statements API from Stubben Edge, for statements.
  name: Stubben Edge Statements API
  slug: stubben-edge-statements-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/stubben-edge/agentic-access/stubben-edge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stubben-edge-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stubben-edge/plans/stubben-edge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stubben-edge-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stubben-edge/rules/stubben-edge-rules.yml
  title: ''
  type: Spectral
  url: rules/stubben-edge-rules.yml
- group: design
  href: https://artifacts.apis.io/stubben-edge/json-ld/stubben-edge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stubben-edge-context.jsonld
- group: design
  href: https://artifacts.apis.io/stubben-edge/vocabulary/stubben-edge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stubben-edge-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stubben-edge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stubben-edge/data-model/stubben-edge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stubben-edge-data-model.yml
- group: design
  href: https://artifacts.apis.io/stubben-edge/errors/stubben-edge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stubben-edge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stubben-edge/conformance/stubben-edge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stubben-edge-conformance.yml
- group: other
  href: https://artifacts.apis.io/stubben-edge/hosts/stubben-edge-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stubben-edge-hosts.yml
- group: other
  href: https://artifacts.apis.io/stubben-edge/vendors/stubben-edge-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stubben-edge-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stubbenedge.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.stubbenedge.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stubbenedge.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stubbenedge.com/style-guide/sections/pricing
- group: auth
  href: https://artifacts.apis.io/stubben-edge/authentication/stubben-edge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stubben-edge-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stubben-edge/security/stubben-edge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stubben-edge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stubbenedge.com/
created: '2026-12-22'
description: Stubben Edge provides a cloud‑based marketplace platform that connects insurance and financial services providers with brokers, retailers and other intermediaries. Their solution simplifies product access, commission management and onboarding through a single, scalable platform, enabling partners to white‑label the service and focus on client relationships rather than paperwork. The company emphasizes speed, smarter insights and higher earnings for users of its ecosystem.
image: https://cdn.prod.website-files.com/67ea7b5a94bb7cd202310288/6827103f9a124f8072833059_8a82f8ef834cb1726f847bb7b1f679b0_Stubben%20Edge%20-%20Open%20graph.png
json_schemas:
- name: CreditNoteCreate
  property_count: 14
  slug: stubben-edge-credit-note-create
- name: CreditNoteRead
  property_count: 21
  slug: stubben-edge-credit-note-read
- name: EntityBankAccountCreate
  property_count: 13
  slug: stubben-edge-entity-bank-account-create
- name: EntityBankAccountRead
  property_count: 19
  slug: stubben-edge-entity-bank-account-read
- name: InvoiceCreate
  property_count: 16
  slug: stubben-edge-invoice-create
- name: InvoiceRead
  property_count: 25
  slug: stubben-edge-invoice-read
jsonld:
- class_count: 43
  name: Stubben Edge Context
  property_count: 106
  slug: stubben-edge-context
layout: provider
modified: '2026-12-22'
name: Stubben Edge
nav: Providers
network: true
overview: 'Stubben Edge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Credit Notes API, Entities API, Entity Bank Accounts API, and 4 more. Tagged areas include Marketplace, Insurance, Savings, Investment, and Brokerage.


  The Stubben Edge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stubben Edge''s developer surface includes support, pricing, authentication, and 15 more developer resources.'
plans:
- name: Stubben Edge Plans Pricing
  plan_count: 4
  slug: stubben-edge-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Stubben Edge API Rules
  rule_count: 46
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 12
  slug: stubben-edge-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 16.6
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.79
  coverage:
    artifact_dirs: 19
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 18.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stubben Edge Authentication
  slug: stubben-edge-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Stubben Edge Domain Security
  slug: stubben-edge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: stubben-edge-create-and-list-bank-accounts
  slug: stubben-edge-create-and-list-bank-accounts
  url: https://artifacts.apis.io/stubben-edge/skills/stubben-edge-create-and-list-bank-accounts.md
- name: stubben-edge-create-entity-with-logo
  slug: stubben-edge-create-entity-with-logo
  url: https://artifacts.apis.io/stubben-edge/skills/stubben-edge-create-entity-with-logo.md
- name: stubben-edge-create-statement-with-line-items
  slug: stubben-edge-create-statement-with-line-items
  url: https://artifacts.apis.io/stubben-edge/skills/stubben-edge-create-statement-with-line-items.md
- name: stubben-edge-credit-note-create-and-retrieve
  slug: stubben-edge-credit-note-create-and-retrieve
  url: https://artifacts.apis.io/stubben-edge/skills/stubben-edge-credit-note-create-and-retrieve.md
slug: stubben-edge
tags:
- Marketplace
- Insurance
- Savings
- Investment
- Brokerage
- Financial Services
website: https://www.stubbenedge.com/
---
