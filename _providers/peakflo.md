---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 0
  name: Peakflo Agentic Access
  operation_count: 79
  slug: peakflo-agentic-access
  summary_line: 79 operations · 62 acting
api_count: 4
apis:
- description: Spaces by Peakflo is a hosted remote Model Context Protocol server (Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration) that lets Claude, ChatGPT, Gemini, Cursor, VS Code and other M
  name: Spaces by Peakflo MCP Server
  slug: spaces-mcp
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Authenticated account information
  name: Peakflo Account API
  slug: peakflo-account-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Vendor Bill Payments
  name: Peakflo Bill Payments API
  slug: peakflo-bill-payments-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Vendor bills
  name: Peakflo Bills API
  slug: peakflo-bills-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Dunning cadences (collection workflows) and their action steps
  name: Peakflo Collection Workflows API
  slug: peakflo-collection-workflows-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: The customers contact
  name: Peakflo Contacts API
  slug: peakflo-contacts-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: The customers credit notes
  name: Peakflo Credit Notes API
  slug: peakflo-credit-notes-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Currency exchange rate configurations
  name: Peakflo Currency Exchange Rates API
  slug: peakflo-currency-exchange-rates-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Custom field configurations
  name: Peakflo Custom Fields API
  slug: peakflo-custom-fields-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: The customer
  name: Peakflo Customers API
  slug: peakflo-customers-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Employee master data pushed by client integrations
  name: Peakflo Employees API
  slug: peakflo-employees-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: General Ledger Accounts
  name: Peakflo G/L Accounts API
  slug: peakflo-g-l-accounts-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: The customers invoices
  name: Peakflo Invoices API
  slug: peakflo-invoices-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: The Items API from Peakflo, for items.
  name: Peakflo Items API
  slug: peakflo-items-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Send ad-hoc messages to customers across any channel
  name: Peakflo Messages API
  slug: peakflo-messages-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: The customers payments
  name: Peakflo Payments API
  slug: peakflo-payments-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Internal tasks assigned to users, optionally linked to invoices
  name: Peakflo Tasks API
  slug: peakflo-tasks-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Tax configurations
  name: Peakflo Taxes API
  slug: peakflo-taxes-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: The vendor contacts
  name: Peakflo Vendor Contacts API
  slug: peakflo-vendor-contacts-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Vendor Credit Notes
  name: Peakflo Vendor Credit Notes API
  slug: peakflo-vendor-credit-notes-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Vendor Purchase Orders
  name: Peakflo Vendor Purchase Orders API
  slug: peakflo-vendor-purchase-orders-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Vendor Receipt Notes
  name: Peakflo Vendor Receipt Notes API
  slug: peakflo-vendor-receipt-notes-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: The vendor
  name: Peakflo Vendors API
  slug: peakflo-vendors-api
- baseURL: https://api.peakflo.co/v1
  baseurl_source: declared
  description: Meta-approved WhatsApp Business templates registered for the tenant
  name: Peakflo WhatsApp Templates API
  slug: peakflo-whatsapp-templates-api
artifact_total: 49
asyncapis:
- description: ''
  name: Peakflo Webhooks
  slug: peakflo-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.peakflo.co/
- group: agent
  href: https://artifacts.apis.io/peakflo/agentic-access/peakflo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peakflo-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/peakflo/rate-limits/peakflo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peakflo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/peakflo/rules/peakflo-rules.yml
  title: ''
  type: Spectral
  url: rules/peakflo-rules.yml
- group: design
  href: https://artifacts.apis.io/peakflo/json-ld/peakflo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peakflo-context.jsonld
- group: design
  href: https://artifacts.apis.io/peakflo/vocabulary/peakflo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peakflo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peakflo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/peakflo/asyncapi/peakflo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/peakflo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/peakflo/data-model/peakflo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peakflo-data-model.yml
- group: design
  href: https://artifacts.apis.io/peakflo/conventions/peakflo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peakflo-conventions.yml
- group: auth
  href: https://artifacts.apis.io/peakflo/scopes/peakflo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/peakflo-scopes.yml
- group: design
  href: https://artifacts.apis.io/peakflo/lifecycle/peakflo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/peakflo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/peakflo/errors/peakflo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peakflo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peakflo/conformance/peakflo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peakflo-conformance.yml
- group: other
  href: https://artifacts.apis.io/peakflo/overlays/peakflo-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/peakflo-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/peakflo/llms/peakflo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peakflo-llms.txt
- group: build
  href: https://artifacts.apis.io/peakflo/mcp/peakflo-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/peakflo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/peakflo/mcp/peakflo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peakflo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/peakflo/well-known/peakflo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peakflo-well-known.yml
- group: other
  href: https://artifacts.apis.io/peakflo/hosts/peakflo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peakflo-hosts.yml
- group: build
  href: https://artifacts.apis.io/peakflo/integrations/peakflo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/peakflo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/peakflo/vendors/peakflo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peakflo-vendors.yml
- group: build
  href: https://artifacts.apis.io/peakflo/packages/peakflo-packages.yml
  title: ''
  type: SDKs
  url: packages/peakflo-packages.yml
- group: build
  href: https://artifacts.apis.io/peakflo/packages/peakflo-packages.yml
  title: ''
  type: Packages
  url: packages/peakflo-packages.yml
- group: auth
  href: https://artifacts.apis.io/peakflo/authentication/peakflo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peakflo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://peakflo.co
- group: docs
  title: ''
  type: Documentation
  url: https://peakflo-public-api.stoplight.io/docs/peakflo-public-api/72b66de24898e-getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://peakflo-public-api.stoplight.io/docs/peakflo-public-api/72b66de24898e-getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.peakflo.co/
- group: company
  title: ''
  type: Blog
  url: https://blog.peakflo.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/peakflo
- group: commercial
  title: ''
  type: Pricing
  url: https://peakflo.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://signup.peakflo.co/
- group: start
  title: ''
  type: Login
  url: https://app.peakflo.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.peakflo.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.peakflo.co/peakflo-privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://peakflo.co/new-releases
- group: build
  title: ''
  type: Integrations
  url: https://peakflo.co/integrations
- group: auth
  href: https://artifacts.apis.io/peakflo/security/peakflo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peakflo-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://peakflo-public-api.stoplight.io/docs/peakflo-public-api/50b3062bf4259-peakflo-api-v1
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://help.peakflo.co/peakflo-privacy-policy
created: '2026-12-23'
description: Peakflo is a Singapore-founded, Y Combinator-backed finance operations platform that automates accounts payable, accounts receivable, collections, vendor onboarding, bill and invoice processing, payments, reconciliation and travel and expense management with AI agents and agentic workflows, and integrates with ERP and accounting systems such as Xero, NetSuite, QuickBooks, SAP and Microsoft Dynamics 365 Business Central. It publishes a REST Public API (v1 and v2) for syncing customers, invoices, payments, credit notes, vendors, bills, purchase orders and related ledger data, outbound webhooks for bill and credit note status changes, and Spaces by Peakflo, a hosted remote MCP server for handing finance and operations work to cloud agents.
image: https://imagedelivery.net/Rq0cqKaKVdzScXvHdp5x6A/c48cdab7-e2be-44c6-3430-fbaa9a63e300/highres
json_schemas:
- name: BillPayment
  property_count: 24
  slug: peakflo-bill-payment
- name: BillPayment-Update
  property_count: 17
  slug: peakflo-bill-payment-update
- name: Bill
  property_count: 30
  slug: peakflo-bill
- name: CollectionWorkflowActionCreate
  property_count: 12
  slug: peakflo-collection-workflow-action-create
- name: CollectionWorkflowAction
  property_count: 12
  slug: peakflo-collection-workflow-action
- name: CollectionWorkflowActionUpdate
  property_count: 11
  slug: peakflo-collection-workflow-action-update
- name: CustomField-Create
  property_count: 26
  slug: peakflo-custom-field-create
- name: CustomField
  property_count: 12
  slug: peakflo-custom-field
- name: CustomField-Update
  property_count: 25
  slug: peakflo-custom-field-update
- name: PurchaseOrder
  property_count: 28
  slug: peakflo-purchase-order
- name: SendMessageInput
  property_count: 11
  slug: peakflo-send-message-input
- name: Vendor
  property_count: 16
  slug: peakflo-vendor
jsonld:
- class_count: 62
  name: Peakflo Context
  property_count: 230
  slug: peakflo-context
layout: provider
mcp_servers:
- description: Spaces by Peakflo is a hosted (remote) MCP server for finance and operations teams. Transport is Streamable HTTP; auth is OAuth 2.1 with PKCE (S256) with dynamic client registration or a client ID met
  name: Spaces by Peakflo MCP server
  slug: spaces-by-peakflo-mcp-server
modified: '2026-12-23'
name: Peakflo
nav: Providers
network: true
overview: 'Peakflo publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Account API, Bill Payments API, Bills API, and 21 more. Tagged areas include Company, Finance Automation, Accounts Payable, Accounts Receivable, and Invoicing.


  The Peakflo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Peakflo''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Peakflo Plans Pricing
  plan_count: 0
  slug: peakflo-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Peakflo Rate Limits
  slug: peakflo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Peakflo API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 12
  slug: peakflo-rules
scopes:
- name: Peakflo Scopes
  scope_count: 1
  slug: peakflo-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 19.5
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 55.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.23
  coverage:
    artifact_dirs: 28
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 64.5
    discoverability: 80.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Peakflo Authentication
  slug: peakflo-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Peakflo Domain Security
  slug: peakflo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: peakflo-create-bill-with-po
  slug: peakflo-create-bill-with-po
  url: https://artifacts.apis.io/peakflo/skills/peakflo-create-bill-with-po.md
- name: peakflo-read-bills-changed
  slug: peakflo-read-bills-changed
  url: https://artifacts.apis.io/peakflo/skills/peakflo-read-bills-changed.md
- name: peakflo-sync-customer-invoice
  slug: peakflo-sync-customer-invoice
  url: https://artifacts.apis.io/peakflo/skills/peakflo-sync-customer-invoice.md
slug: peakflo
tags:
- Company
- Finance Automation
- Accounts Payable
- Accounts Receivable
- Invoicing
- Payments
- Procurement
- Expense Management
- AI Agents
- MCP
website: https://peakflo.co
---
