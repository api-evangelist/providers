---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 666
  human_in_the_loop: 8
  name: Flowtly Agentic Access
  operation_count: 1223
  slug: flowtly-fr-agentic-access
  summary_line: 1223 operations · 666 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.flowtly.eu
  baseurl_source: declared
  description: 'REST API over the Flowtly ERP: projects, resources, invoicing, budgets, CRM, HR, time and attendance, recruiting, property, contracts, documents, webhooks and accounting exports. JSON-LD or JSON, merg'
  name: Flowtly API
  slug: flowtly-api
- description: Remote Model Context Protocol server connecting AI tools to Flowtly data, exposing tools for agreements, projects, invoices, leads, people, schedules and more.
  name: Flowtly MCP Server
  slug: flowtly-mcp
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/flowtly-fr/agentic-access/flowtly-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flowtly-fr-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/flowtly-fr/rate-limits/flowtly-fr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flowtly-fr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flowtly-fr/plans/flowtly-fr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowtly-fr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flowtly-fr/rules/flowtly-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/flowtly-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/flowtly-fr/json-ld/flowtly-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flowtly-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/flowtly-fr/vocabulary/flowtly-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flowtly-fr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flowtly-fr/data-model/flowtly-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flowtly-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/flowtly-fr/conventions/flowtly-fr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flowtly-fr-conventions.yml
- group: start
  href: https://artifacts.apis.io/flowtly-fr/sandbox/flowtly-fr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/flowtly-fr-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://flowtly.fr/securite
- group: design
  href: https://artifacts.apis.io/flowtly-fr/lifecycle/flowtly-fr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flowtly-fr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flowtly-fr/errors/flowtly-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flowtly-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flowtly-fr/conformance/flowtly-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowtly-fr-conformance.yml
- group: build
  href: https://artifacts.apis.io/flowtly-fr/mcp/flowtly-fr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/flowtly-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flowtly-fr/well-known/flowtly-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowtly-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowtly-fr/hosts/flowtly-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowtly-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/flowtly-fr/vendors/flowtly-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowtly-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flowtly-fr/authentication/flowtly-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowtly-fr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flowtly-fr/security/flowtly-fr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flowtly-fr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flowtly-fr/security/flowtly-fr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flowtly-fr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flowtly-fr/security/flowtly-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowtly-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowtly.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://flowtly.fr/plateforme-developpeur/api
- group: company
  title: ''
  type: Blog
  url: https://flowtly.fr/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowtly.fr/politique-de-confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flowtly.fr/conditions-generales-utilisation
- group: commercial
  title: ''
  type: Pricing
  url: https://flowtly.fr/prix
- group: operate
  title: ''
  type: Roadmap
  url: https://flowtly.fr/feuille-de-route
- group: operate
  title: ''
  type: ChangeLog
  url: https://flowtly.fr/notes-de-version
- group: operate
  title: ''
  type: HelpCenter
  url: https://flowtly.fr/base-de-connaissances
- group: build
  title: ''
  type: Integrations
  url: https://flowtly.fr/integrations
- group: auth
  title: ''
  type: Security
  url: https://flowtly.fr/securite
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flowtly.eu/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flowtly
- group: design
  title: ''
  type: Webhooks
  url: https://flowtly.fr/plateforme-developpeur/api/webhooks
created: '2026-11-27'
description: Flowtly (Flowtly P.S.A., Warsaw, Poland) is an AI-ready ERP for service businesses and SMEs covering invoicing and finance, budgets and costs, HR, leave, time tracking, projects, resource planning, CRM, contracts and bookings. It publishes an unversioned REST API at api.flowtly.eu described by an OpenAPI 3.1 document, authenticated with personal access tokens plus an organisation instance header, and a remote MCP server at mcp.flowtly.eu.
image: https://flowtly.eu/og-default.png
json_schemas:
- name: Contract-contract.read
  property_count: 53
  slug: flowtly-fr-contract-contract-read
- name: Contract.jsonld-contract.read
  property_count: 56
  slug: flowtly-fr-contract-jsonld-contract-read
- name: Invoice.jsonld-invoice.read_invoice_row.read_invoice_transaction.read_transaction.read_storage.read_invoice.contract_clauses_invoice.manual_send_invoice.status_history_invoice.work_time_reports_invoice.amount_due
  property_count: 54
  slug: flowtly-fr-invoice-jsonld-invoice-read-invoice-row-read-invoice-transaction-read-transaction-read-storage-read-invoice-contract-clauses-invoice-manual-send-invoice-status-history-invoice-work-time-reports-invoice-amount-due
- name: OverdueUnchasedInvoiceResource.Invoice.jsonld-invoice.read_invoice_row.read_invoice_transaction.read_invoice.amount_due
  property_count: 52
  slug: flowtly-fr-overdue-unchased-invoice-resource-invoice-jsonld-invoice-read-invoice-row-read-invoice-transaction-read-invoice-amount-due
- name: TransactionAttachment.jsonld-transaction_attachment.read_storage.read
  property_count: 76
  slug: flowtly-fr-transaction-attachment-jsonld-transaction-attachment-read-storage-read
- name: TransactionAttachment-transaction_attachment.read_storage.read
  property_count: 73
  slug: flowtly-fr-transaction-attachment-transaction-attachment-read-storage-read
jsonld:
- class_count: 120
  name: Flowtly Fr Context
  property_count: 151
  slug: flowtly-fr-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.flowtly.eu over streamable HTTP requiring an API key; 199 tools listed.
  name: Flowtly MCP Server
  slug: flowtly-mcp-server
modified: '2026-11-27'
name: Flowtly
nav: Providers
network: true
overview: 'Flowtly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, ERP, Invoicing, Human Resources, and Time Tracking.


  The Flowtly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flowtly''s developer surface includes sandbox, authentication, documentation, engineering blog, pricing, changelog, and 29 more developer resources.'
plans:
- name: Flowtly Plans Pricing
  plan_count: 3
  slug: flowtly-fr-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Flowtly Rate Limits
  slug: flowtly-fr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Flowtly API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 7
  slug: flowtly-fr-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 18.8
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.77
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/flowtly-fr/flowtly-fr-2026-12-08T210106.png
security:
- kind: authentication
  name: Flowtly Authentication
  slug: flowtly-fr-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Flowtly Domain Security
  slug: flowtly-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flowtly Vulnerability Disclosure
  slug: flowtly-fr-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Flowtly Trust Center
  slug: flowtly-fr-trust-center
  summary_line: SOC 2, ISO 27001
slug: flowtly-fr
tags:
- Company
- ERP
- Invoicing
- Human Resources
- Time Tracking
- Project Management
- CRM
- MCP
website: https://flowtly.fr/
---
