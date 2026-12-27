---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 180
  human_in_the_loop: 2
  name: Saldor Agentic Access
  operation_count: 276
  slug: saldor-agentic-access
  summary_line: 276 operations · 180 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Saldor''s remote MCP server lets Claude Code, Claude or ChatGPT operate Saldor procurement as the signed-in user: search and read records, list open work, act on approvals, create, update and submit re'
  name: Saldor MCP Server
  slug: saldor-mcp-server
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Addresses API from Saldor, for addresses.
  name: Saldor Addresses API
  slug: saldor-addresses-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Bills API from Saldor, for bills.
  name: Saldor Bills API
  slug: saldor-bills-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The BOMs API from Saldor, for boms.
  name: Saldor BOMs API
  slug: saldor-boms-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Budgeting API from Saldor, for budgeting.
  name: Saldor Budgeting API
  slug: saldor-budgeting-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Calendar API from Saldor, for calendar.
  name: Saldor Calendar API
  slug: saldor-calendar-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: 'Conversation logs across procurement. Every commentable object — procurement requests, purchase orders, item receipts, invoices, sourcing events — shares one flat resource: address a thread by `subjec'
  name: Saldor Comments API
  slug: saldor-comments-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Contracts API from Saldor, for contracts.
  name: Saldor Contracts API
  slug: saldor-contracts-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The org's append-only activity log. One immutable event is emitted for every meaningful change across procurement — POs, invoices, receipts, teams, workflows — so the feed doubles as an audit trail. E
  name: Saldor Events API
  slug: saldor-events-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Exceptions API from Saldor, for exceptions.
  name: Saldor Exceptions API
  slug: saldor-exceptions-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Integrations API from Saldor, for integrations.
  name: Saldor Integrations API
  slug: saldor-integrations-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Inventory API from Saldor, for inventory.
  name: Saldor Inventory API
  slug: saldor-inventory-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Item Receipts API from Saldor, for item receipts.
  name: Saldor Item Receipts API
  slug: saldor-item-receipts-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Organization API from Saldor, for organization.
  name: Saldor Organization API
  slug: saldor-organization-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Purchases API from Saldor, for purchases.
  name: Saldor Purchases API
  slug: saldor-purchases-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Quotes API from Saldor, for quotes.
  name: Saldor Quotes API
  slug: saldor-quotes-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Search API from Saldor, for search.
  name: Saldor Search API
  slug: saldor-search-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: 'Org-level configuration for how the engine behaves: the three-way matching policy, the fallback owner for unassignable exceptions, and the ordered exception-routing rules. Each is an org-singleton doc'
  name: Saldor Settings API
  slug: saldor-settings-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Sourcing API from Saldor, for sourcing.
  name: Saldor Sourcing API
  slug: saldor-sourcing-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: Where the money went, and the limits drawn on it. One report groups spend by supplier or team for a period, and carries each group's budget inline — a budget is a limit annotated on a row of that repo
  name: Saldor Spend API
  slug: saldor-spend-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Tasks API from Saldor, for tasks.
  name: Saldor Tasks API
  slug: saldor-tasks-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Teams API from Saldor, for teams.
  name: Saldor Teams API
  slug: saldor-teams-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Three-Way Match API from Saldor, for three-way match.
  name: Saldor Three-Way Match API
  slug: saldor-three-way-match-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The org's people. Members with an account sign in through an invitation; placeholder members (`is_placeholder`) have none — an admin added them so work could be routed to, or tried against, someone wh
  name: Saldor Users API
  slug: saldor-users-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Vendor Onboarding API from Saldor, for vendor onboarding.
  name: Saldor Vendor Onboarding API
  slug: saldor-vendor-onboarding-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: The Vendors API from Saldor, for vendors.
  name: Saldor Vendors API
  slug: saldor-vendors-api
- baseURL: https://console.saldor.com
  baseurl_source: declared
  description: Approval workflows, in three layers. A **template** is the org's reusable approval graph — exactly one per type (procurement_request, vendor_approval, vendor_edit, bom_revision). When a document needs
  name: Saldor Workflows API
  slug: saldor-workflows-api
artifact_total: 41
common:
- group: agent
  href: https://artifacts.apis.io/saldor/mcp/saldor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/saldor-mcp.yml
- group: agent
  href: https://artifacts.apis.io/saldor/agentic-access/saldor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saldor-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/saldor/rules/saldor-rules.yml
  title: ''
  type: Spectral
  url: rules/saldor-rules.yml
- group: design
  href: https://artifacts.apis.io/saldor/json-ld/saldor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saldor-context.jsonld
- group: design
  href: https://artifacts.apis.io/saldor/vocabulary/saldor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saldor-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/saldor/data-model/saldor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saldor-data-model.yml
- group: design
  href: https://artifacts.apis.io/saldor/conventions/saldor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/saldor-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.saldor.com/
- group: design
  href: https://artifacts.apis.io/saldor/lifecycle/saldor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/saldor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/saldor/errors/saldor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saldor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saldor/conformance/saldor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saldor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saldor/llms/saldor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saldor-llms.txt
- group: agent
  href: https://artifacts.apis.io/saldor/well-known/saldor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saldor-well-known.yml
- group: other
  href: https://artifacts.apis.io/saldor/hosts/saldor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/saldor-hosts.yml
- group: build
  href: https://artifacts.apis.io/saldor/integrations/saldor-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/saldor-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/saldor/vendors/saldor-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/saldor-vendors.yml
- group: build
  href: https://artifacts.apis.io/saldor/packages/saldor-packages.yml
  title: ''
  type: SDKs
  url: packages/saldor-packages.yml
- group: build
  href: https://artifacts.apis.io/saldor/packages/saldor-packages.yml
  title: ''
  type: Packages
  url: packages/saldor-packages.yml
- group: auth
  href: https://artifacts.apis.io/saldor/authentication/saldor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saldor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/saldor/security/saldor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saldor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saldor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.saldor.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.saldor.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.saldor.com/api
- group: start
  title: ''
  type: Login
  url: https://console.saldor.com/
- group: company
  title: ''
  type: Blog
  url: https://saldor.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saldor-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saldor.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saldor.com/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://saldor.com/privacy/
created: '2026-12-23'
description: 'Saldor, Inc. (San Francisco; backed by Y Combinator) builds an AI procure-to-pay platform that helps companies approve, order and reconcile everything they buy: purchase requests and approval workflows, AI-assisted sourcing events and RFQs, purchase orders, item receipts, vendor bills, automatic three-way matching with exception handling, vendor onboarding, contracts and renewals, budgeting and spend. It publishes a REST API with an OpenAPI document, a remote MCP server for Claude and ChatGPT, a Slack assistant, and integrations with Gmail, Brex, QuickBooks, Xero and NetSuite.'
json_schemas:
- name: InvoiceListItem
  property_count: 38
  slug: saldor-invoice-list-item
- name: ProcurementRequest
  property_count: 46
  slug: saldor-procurement-request
- name: PurchaseOrder
  property_count: 37
  slug: saldor-purchase-order
- name: PurchaseOrderWithMatch
  property_count: 38
  slug: saldor-purchase-order-with-match
- name: PurchasePatch
  property_count: 26
  slug: saldor-purchase-patch
- name: Purchase
  property_count: 31
  slug: saldor-purchase
jsonld:
- class_count: 120
  name: Saldor Context
  property_count: 184
  slug: saldor-context
layout: provider
mcp_servers:
- description: Remote MCP server at console.saldor.com requiring OAuth.
  name: Saldor MCP server
  slug: saldor-mcp-server
modified: '2026-12-23'
name: Saldor
nav: Providers
network: true
overview: 'Saldor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Addresses API, Bills API, BOMs API, and 24 more. Tagged areas include Procurement, Artificial Intelligence, Purchase Order, Procure-to-Pay, and Accounts Payable.


  The Saldor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Saldor''s developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, and 25 more developer resources.'
plans:
- name: Saldor Plans Pricing
  plan_count: 0
  slug: saldor-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Saldor Rate Limits
  slug: saldor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Saldor API Rules
  rule_count: 49
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 8
  slug: saldor-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 48.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.7
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 83.4
    developer_ergonomics: 48.8
    discoverability: 71.7
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 26
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Saldor Authentication
  slug: saldor-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Saldor Domain Security
  slug: saldor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: saldor
tags:
- Procurement
- Artificial Intelligence
- Purchase Order
- Procure-to-Pay
- Accounts Payable
- Three-Way Matching
- Vendor Management
- Spend Management
- MCP
website: https://saldor.com/
---
