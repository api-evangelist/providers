---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Bujeti Agentic Access
  operation_count: 31
  slug: bujeti-agentic-access
  summary_line: 31 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.bujeti.com/v1
  baseurl_source: declared
  description: Attachments (signed URLs)
  name: Bujeti Assets API
  slug: bujeti-assets-api
- baseURL: https://api.bujeti.com/v1
  baseurl_source: declared
  description: Company balances
  name: Bujeti Balances API
  slug: bujeti-balances-api
- baseURL: https://api.bujeti.com/v1
  baseurl_source: declared
  description: Employee payees
  name: Bujeti Beneficiaries API
  slug: bujeti-beneficiaries-api
- baseURL: https://api.bujeti.com/v1
  baseurl_source: declared
  description: Spend budgets
  name: Bujeti Budgets API
  slug: bujeti-budgets-api
- baseURL: https://api.bujeti.com/v1
  baseurl_source: declared
  description: Card issuance requests
  name: Bujeti Card Requests API
  slug: bujeti-card-requests-api
- baseURL: https://api.bujeti.com/v1
  baseurl_source: declared
  description: Cards (last_4 only)
  name: Bujeti Cards API
  slug: bujeti-cards-api
- baseURL: https://api.bujeti.com/v1
  baseurl_source: declared
  description: Expense categories
  name: Bujeti Categories API
  slug: bujeti-categories-api
- baseURL: https://api.bujeti.com/v1
  baseurl_source: declared
  description: Customer invoices
  name: Bujeti Invoices API
  slug: bujeti-invoices-api
- baseURL: https://api.bujeti.com/v1
  baseurl_source: declared
  description: Quotes / estimates
  name: Bujeti Quotes API
  slug: bujeti-quotes-api
- baseURL: https://api.bujeti.com/v1
  baseurl_source: declared
  description: Fund requests
  name: Bujeti Requests API
  slug: bujeti-requests-api
- baseURL: https://api.bujeti.com/v1
  baseurl_source: declared
  description: Payments & expenses
  name: Bujeti Transactions API
  slug: bujeti-transactions-api
- baseURL: https://api.bujeti.com/v1
  baseurl_source: declared
  description: Suppliers / payees
  name: Bujeti Vendors API
  slug: bujeti-vendors-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/bujeti/agentic-access/bujeti-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bujeti-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/bujeti/plans/bujeti-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bujeti-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bujeti/rules/bujeti-rules.yml
  title: ''
  type: Spectral
  url: rules/bujeti-rules.yml
- group: design
  href: https://artifacts.apis.io/bujeti/json-ld/bujeti-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bujeti-context.jsonld
- group: design
  href: https://artifacts.apis.io/bujeti/vocabulary/bujeti-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bujeti-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bujeti/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bujeti/data-model/bujeti-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bujeti-data-model.yml
- group: design
  href: https://artifacts.apis.io/bujeti/errors/bujeti-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bujeti-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bujeti/conformance/bujeti-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bujeti-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bujeti/llms/bujeti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bujeti-llms.txt
- group: auth
  href: https://artifacts.apis.io/bujeti/well-known/bujeti-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bujeti-help-security.txt
- group: agent
  href: https://artifacts.apis.io/bujeti/well-known/bujeti-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bujeti-well-known.yml
- group: other
  href: https://artifacts.apis.io/bujeti/hosts/bujeti-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bujeti-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bujeti.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.bujeti.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bujeti.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bujeti.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://booking.bujeti.com/team/sales/website-demo
- group: company
  title: ''
  type: Blog
  url: https://www.bujeti.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.bujeti.com/en/articles/10354830-accepted-proof-of-address-documents-for-bujeti-onboarding
- group: docs
  title: ''
  type: APIReference
  url: https://developers.bujeti.com/
- group: auth
  href: https://artifacts.apis.io/bujeti/authentication/bujeti-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bujeti-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bujeti/security/bujeti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bujeti-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bujeti.com
created: '2026-12-13'
description: Bujeti is the finance control centre for African businesses. It provides tools to manage expenses, automate payments, and issue corporate cards, giving total control and visibility over financial operations. The platform helps companies streamline cash flow, enforce spending policies, and gain real‑time insights into their finances, supporting growth across the continent.
image: https://framerusercontent.com/images/hLHMQx741A1zrq2513LVsBv5Ggk.jpg
json_schemas:
- name: CardRequest
  property_count: 18
  slug: bujeti-card-request
- name: Card
  property_count: 19
  slug: bujeti-card
- name: CreateInvoice
  property_count: 13
  slug: bujeti-create-invoice
- name: FundRequest
  property_count: 18
  slug: bujeti-fund-request
- name: Invoice
  property_count: 18
  slug: bujeti-invoice
- name: Transaction
  property_count: 15
  slug: bujeti-transaction
jsonld:
- class_count: 28
  name: Bujeti Context
  property_count: 91
  slug: bujeti-context
layout: provider
modified: '2026-12-13'
name: Bujeti
nav: Providers
network: true
overview: 'Bujeti publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Assets API, Balances API, Beneficiaries API, and 9 more. Tagged areas include Company, Finance, African Business, Expense Management, and Corporate Cards.


  The Bujeti catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bujeti''s developer surface includes support, pricing, engineering blog, getting-started guide, API reference, authentication, and 18 more developer resources.'
plans:
- name: Bujeti Plans Pricing
  plan_count: 4
  slug: bujeti-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Bujeti API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: bujeti-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 19.5
      score: 25.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.49
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 73.1
    developer_ergonomics: 39.0
    discoverability: 85.7
    operational_transparency: 9.5
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bujeti Authentication
  slug: bujeti-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bujeti Domain Security
  slug: bujeti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: bujeti-card-request-create-and-retrieve
  slug: bujeti-card-request-create-and-retrieve
  url: https://artifacts.apis.io/bujeti/skills/bujeti-card-request-create-and-retrieve.md
- name: bujeti-create-and-get-request
  slug: bujeti-create-and-get-request
  url: https://artifacts.apis.io/bujeti/skills/bujeti-create-and-get-request.md
- name: bujeti-invoice-workflow
  slug: bujeti-invoice-workflow
  url: https://artifacts.apis.io/bujeti/skills/bujeti-invoice-workflow.md
- name: bujeti-vendor-management
  slug: bujeti-vendor-management
  url: https://artifacts.apis.io/bujeti/skills/bujeti-vendor-management.md
slug: bujeti
tags:
- Company
- Finance
- African Business
- Expense Management
- Corporate Cards
website: https://www.bujeti.com
---
