---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 0
  name: Tabula Agentic Access
  operation_count: 77
  slug: tabula-agentic-access
  summary_line: 77 operations · 55 acting
api_count: 1
apis:
- baseURL: https://api.tabula.de
  baseurl_source: declared
  description: The Auth API from Tabula, for auth.
  name: Tabula Auth API
  slug: tabula-auth-api
- baseURL: https://api.tabula.de
  baseurl_source: declared
  description: The Cash books API from Tabula, for cash books.
  name: Tabula Cash books API
  slug: tabula-cash-books-api
- baseURL: https://api.tabula.de
  baseurl_source: declared
  description: The Customer invoices API from Tabula, for customer invoices.
  name: Tabula Customer invoices API
  slug: tabula-customer-invoices-api
- baseURL: https://api.tabula.de
  baseurl_source: declared
  description: The Documents API from Tabula, for documents.
  name: Tabula Documents API
  slug: tabula-documents-api
- baseURL: https://api.tabula.de
  baseurl_source: declared
  description: The Invoice settings API from Tabula, for invoice settings.
  name: Tabula Invoice settings API
  slug: tabula-invoice-settings-api
- baseURL: https://api.tabula.de
  baseurl_source: declared
  description: The Payment reminders API from Tabula, for payment reminders.
  name: Tabula Payment reminders API
  slug: tabula-payment-reminders-api
- baseURL: https://api.tabula.de
  baseurl_source: declared
  description: The Products API from Tabula, for products.
  name: Tabula Products API
  slug: tabula-products-api
- baseURL: https://api.tabula.de
  baseurl_source: declared
  description: The Recurring invoices API from Tabula, for recurring invoices.
  name: Tabula Recurring invoices API
  slug: tabula-recurring-invoices-api
- baseURL: https://api.tabula.de
  baseurl_source: declared
  description: The Sales documents API from Tabula, for sales documents.
  name: Tabula Sales documents API
  slug: tabula-sales-documents-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/tabula/mcp/tabula-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tabula-mcp.yml
- group: build
  href: https://artifacts.apis.io/tabula/integrations/tabula-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tabula-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/tabula/agentic-access/tabula-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tabula-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tabula/rate-limits/tabula-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tabula-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tabula/plans/tabula-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tabula-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tabula/rules/tabula-rules.yml
  title: ''
  type: Spectral
  url: rules/tabula-rules.yml
- group: design
  href: https://artifacts.apis.io/tabula/json-ld/tabula-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tabula-context.jsonld
- group: design
  href: https://artifacts.apis.io/tabula/vocabulary/tabula-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tabula-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tabula/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tabula/data-model/tabula-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tabula-data-model.yml
- group: design
  href: https://artifacts.apis.io/tabula/conventions/tabula-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tabula-conventions.yml
- group: design
  href: https://artifacts.apis.io/tabula/conventions/tabula-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tabula-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tabula/scopes/tabula-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tabula-scopes.yml
- group: design
  href: https://artifacts.apis.io/tabula/lifecycle/tabula-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tabula-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tabula/errors/tabula-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tabula-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tabula/errors/tabula-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tabula-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tabula/conformance/tabula-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tabula-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tabula/well-known/tabula-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tabula-support-security.txt
- group: agent
  href: https://artifacts.apis.io/tabula/well-known/tabula-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tabula-well-known.yml
- group: other
  href: https://artifacts.apis.io/tabula/hosts/tabula-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tabula-hosts.yml
- group: other
  href: https://artifacts.apis.io/tabula/vendors/tabula-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tabula-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tabula/authentication/tabula-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tabula-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tabula.de
- group: auth
  href: https://artifacts.apis.io/tabula/security/tabula-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tabula-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tabula.de/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tabula.de/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tabula.de/docs
- group: operate
  title: ''
  type: Support
  url: https://tabula.de/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.tabula.de
- group: start
  title: ''
  type: Login
  url: https://app.tabula.de
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tabula.de/datenschutz
- group: commercial
  title: ''
  type: Pricing
  url: https://tabula.de/e-rechnung
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tabula-accounting
- group: company
  title: ''
  type: Impressum
  url: https://tabula.de/impressum
- group: company
  title: ''
  type: Careers
  url: https://tabula.de/jobs
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tabula.de/datenschutz
created: '2026-12-23'
description: Tabula is a Berlin-based (Tabula GmbH) Y Combinator-backed AI accounting platform for German tax advisory firms (Steuerkanzleien) and their client companies. It automates bookkeeping with high confidence, handles receipts, bank transactions and e-invoicing, enables collaboration between accountants and clients, and integrates with DATEV. The Tabula API (early access) lets a company's own systems upload documents, manage folders and cash books, and create, issue and send customer invoices, sales documents, payment reminders, recurring invoices and products.
image: https://tabula.de/assets/metadatacover.png
jsonld:
- class_count: 2
  name: Tabula Context
  property_count: 6
  slug: tabula-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tabula.de requiring OAuth.
  name: Tabula MCP
  slug: tabula-mcp
modified: '2026-12-24'
name: Tabula
nav: Providers
network: true
overview: 'Tabula publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Auth API, Cash books API, Customer invoices API, and 6 more. Tagged areas include Company, Accounting, Bookkeeping, E-Invoicing, and Invoicing.


  The Tabula catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tabula''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 30 more developer resources.'
plans:
- name: Tabula Plans Pricing
  plan_count: 2
  slug: tabula-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Tabula Rate Limits
  slug: tabula-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Tabula API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 4
  slug: tabula-rules
scopes:
- name: Tabula Scopes
  scope_count: 14
  slug: tabula-scopes
  summary_line: 14 scopes
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.31
  coverage:
    artifact_dirs: 24
    catalog_earned: 63.8
    catalog_earned_first_party: 16.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 45.9
    discoverability: 78.3
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tabula Authentication
  slug: tabula-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Tabula Domain Security
  slug: tabula-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: tabula-cancel-or-credit-invoice
  slug: tabula-cancel-or-credit-invoice
  url: https://artifacts.apis.io/tabula/skills/tabula-cancel-or-credit-invoice.md
- name: tabula-issue-customer-invoice
  slug: tabula-issue-customer-invoice
  url: https://artifacts.apis.io/tabula/skills/tabula-issue-customer-invoice.md
- name: tabula-upload-documents
  slug: tabula-upload-documents
  url: https://artifacts.apis.io/tabula/skills/tabula-upload-documents.md
slug: tabula
tags:
- Company
- Accounting
- Bookkeeping
- E-Invoicing
- Invoicing
- Tax
- Artificial Intelligence
- Germany
- DATEV
website: https://www.tabula.de
---
