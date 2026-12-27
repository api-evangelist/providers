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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Upflow Agentic Access
  operation_count: 49
  slug: upflow-agentic-access
  summary_line: 49 operations · 28 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server that lets whitelisted AI clients (Claude, ChatGPT, Notion AI, Cloudflare) query Upflow data such as debtors, collected amounts, contacts, invoices and payments. Re
  name: Upflow MCP Server
  slug: upflow-mcp-server
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Manage actions.
  name: Upflow Actions API
  slug: upflow-actions-api
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Manage users assigned to customers (Account Managers).
  name: Upflow Assigned Users API
  slug: upflow-assigned-users-api
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Manage bank accounts.
  name: Upflow Bank Accounts API
  slug: upflow-bank-accounts-api
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Manage customer contacts.
  name: Upflow Contacts API
  slug: upflow-contacts-api
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Manage credit notes.
  name: Upflow Credit Notes API
  slug: upflow-credit-notes-api
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Manage custom fields definitions.
  name: Upflow Custom Fields API
  slug: upflow-custom-fields-api
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Manage customers. Handles `external ids` on `customer` level.
  name: Upflow Customers API
  slug: upflow-customers-api
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Retrieve dunning plans (also known as workflows).
  name: Upflow Dunning Plans API
  slug: upflow-dunning-plans-api
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Manage invoices.
  name: Upflow Invoices API
  slug: upflow-invoices-api
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Retrieve notes.
  name: Upflow Notes API
  slug: upflow-notes-api
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Perform general operations like reconciliation.
  name: Upflow Operations API
  slug: upflow-operations-api
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Manage payments.
  name: Upflow Payments API
  slug: upflow-payments-api
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Manage refunds.
  name: Upflow Refunds API
  slug: upflow-refunds-api
- baseURL: https://api.upflow.io/v1
  baseurl_source: declared
  description: Retrieve user information.
  name: Upflow Users API
  slug: upflow-users-api
artifact_total: 37
common:
- group: agent
  href: https://artifacts.apis.io/upflow/mcp/upflow-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/upflow-mcp.yml
- group: agent
  href: https://artifacts.apis.io/upflow/agentic-access/upflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upflow-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/upflow/rate-limits/upflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/upflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/upflow/plans/upflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upflow-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/upflow/rules/upflow-rules.yml
  title: ''
  type: Spectral
  url: rules/upflow-rules.yml
- group: design
  href: https://artifacts.apis.io/upflow/json-ld/upflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/upflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/upflow/vocabulary/upflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/upflow-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/upflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/upflow/data-model/upflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upflow-data-model.yml
- group: operate
  href: https://artifacts.apis.io/upflow/changelog/upflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/upflow-changelog.yml
- group: design
  href: https://artifacts.apis.io/upflow/conventions/upflow-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/upflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/upflow/conventions/upflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/upflow-conventions.yml
- group: start
  href: https://artifacts.apis.io/upflow/sandbox/upflow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/upflow-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.upflow.io/
- group: auth
  href: https://artifacts.apis.io/upflow/security/upflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/upflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/upflow/scopes/upflow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/upflow-scopes.yml
- group: design
  href: https://artifacts.apis.io/upflow/lifecycle/upflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/upflow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/upflow/errors/upflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/upflow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/upflow/conformance/upflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/upflow/llms/upflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upflow-llms.txt
- group: other
  href: https://artifacts.apis.io/upflow/a2a/upflow-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/upflow-a2a.yml
- group: agent
  href: https://artifacts.apis.io/upflow/well-known/upflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/upflow/hosts/upflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/upflow-hosts.yml
- group: build
  href: https://artifacts.apis.io/upflow/integrations/upflow-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/upflow-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/upflow/vendors/upflow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/upflow-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.upflow.io/sign-in?returnPath=%2Finbox
- group: auth
  title: ''
  type: Security
  url: https://upflow.io/security
- group: auth
  href: https://artifacts.apis.io/upflow/authentication/upflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upflow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/upflow/security/upflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/upflow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/upflow/security/upflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upflow.io/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.upflow.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.upflow.io/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://developer.upflow.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.upflow.io/en-us/technical-documentation/api/integrating-with-the-upflow-api
- group: company
  title: ''
  type: Blog
  url: https://upflow.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.upflow.io/en-us/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://upflow.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.upflow.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.upflow.io/en-us/legal-and-security/contractual-documents/upflow-master-service-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.upflow.io/en-us/legal-and-security/contractual-documents/upflow-privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upflowhq
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upflow.io
- group: build
  title: ''
  type: Integrations
  url: https://upflow.io/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.upflow.io/en-us/legal-and-security/contractual-documents/upflow-privacy-policy
created: '2026-12-24'
description: Upflow is a financial relationship management and accounts-receivable automation platform for B2B finance teams, covering collections workflows and dunning, branded customer payment portals, online payments, cash application and AR analytics, with AI collection, call and cash-application agents. It offers a REST API (with a sandbox) for importing customers, invoices, payments, credit notes and refunds from any billing or accounting system, and a read-only, OAuth-protected remote MCP server for querying Upflow data from AI clients.
image: https://upflow.io/images/og-default.png
json_schemas:
- name: Action
  property_count: 15
  slug: upflow-action
- name: BankAccount
  property_count: 12
  slug: upflow-bank-account
- name: CustomerAttribs
  property_count: 11
  slug: upflow-customer-attribs
- name: Customer
  property_count: 28
  slug: upflow-customer
- name: InvoiceCommonAttribsNoPDF
  property_count: 12
  slug: upflow-invoice-common-attribs-no-pdf
- name: Invoice
  property_count: 22
  slug: upflow-invoice
jsonld:
- class_count: 75
  name: Upflow Context
  property_count: 125
  slug: upflow-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.upflow.io over streamable HTTP requiring OAuth.
  name: Upflow MCP Server
  slug: upflow-mcp-server
modified: '2026-12-24'
name: Upflow
nav: Providers
network: true
overview: 'Upflow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Actions API, Assigned Users API, Bank Accounts API, and 12 more. Tagged areas include Company, Accounts Receivable, Collection, Invoicing, and Payments.


  The Upflow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Upflow''s developer surface includes changelog, sandbox, support, authentication, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: Upflow Plans Pricing
  plan_count: 6
  slug: upflow-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Upflow Rate Limits
  slug: upflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Upflow API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 5
  slug: upflow-rules
scopes:
- name: Upflow Scopes
  scope_count: 3
  slug: upflow-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 74.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.89
      facet: regulatory
      mean: 19.5
      score: 45.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 67.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.95
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 81.5
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 45.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Upflow Authentication
  slug: upflow-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Upflow Domain Security
  slug: upflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Upflow Vulnerability Disclosure
  slug: upflow-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Upflow Trust Center
  slug: upflow-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 5
skills:
- name: upflow-import-and-get-customer
  slug: upflow-import-and-get-customer
  url: https://artifacts.apis.io/upflow/skills/upflow-import-and-get-customer.md
- name: upflow-import-and-retrieve-payment
  slug: upflow-import-and-retrieve-payment
  url: https://artifacts.apis.io/upflow/skills/upflow-import-and-retrieve-payment.md
- name: upflow-import-credit-note-with-pdf
  slug: upflow-import-credit-note-with-pdf
  url: https://artifacts.apis.io/upflow/skills/upflow-import-credit-note-with-pdf.md
- name: upflow-invoice-import-and-retrieve
  slug: upflow-invoice-import-and-retrieve
  url: https://artifacts.apis.io/upflow/skills/upflow-invoice-import-and-retrieve.md
- name: upflow-refund-import-and-retrieve
  slug: upflow-refund-import-and-retrieve
  url: https://artifacts.apis.io/upflow/skills/upflow-refund-import-and-retrieve.md
slug: upflow
tags:
- Company
- Accounts Receivable
- Collection
- Invoicing
- Payments
- Finance
- Cash Application
- MCP
website: https://upflow.io/en/
---
