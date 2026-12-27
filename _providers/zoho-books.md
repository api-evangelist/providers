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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Zoho Books Agentic Access
  operation_count: 21
  slug: zoho-books-agentic-access
  summary_line: 21 operations · 14 acting
api_count: 1
apis:
- baseURL: https://www.zohoapis.com/books/v3
  baseurl_source: declared
  description: The Contacts API from Zoho Books — 4 operation(s) for contacts.
  name: Zoho Books Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: Who are all my customers and vendors?
  - id: createContact
    intent: Create a contact
    question: How do I add a new customer to Zoho Books?
  - id: getContact
    intent: Retrieve a contact
    question: What are the details of one customer?
  - id: updateContact
    intent: Update a contact
    question: How do I change a customer's email address?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a customer from my books?
  - id: markContactActive
    intent: Reactivate a contact
    question: How do I bring back a customer I deactivated?
  - id: markContactInactive
    intent: Deactivate a contact
    question: How do I hide a customer from my books?
  phrasing_ops: 7
  slug: zoho-books-contacts-api
- baseURL: https://www.zohoapis.com/books/v3
  baseurl_source: declared
  description: The Invoices API from Zoho Books — 5 operation(s) for invoices.
  name: Zoho Books Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have I sent out?
  - id: createInvoice
    intent: Create an invoice
    question: How do I create an invoice for a customer?
  - id: getInvoice
    intent: Retrieve an invoice
    question: What are the details of a specific invoice?
  - id: updateInvoice
    intent: Update an invoice
    question: Can I change the amount or due date on an invoice?
  - id: deleteInvoice
    intent: Delete an invoice
    question: Can I delete an invoice I sent by mistake?
  - id: emailInvoice
    intent: Email an invoice to a customer
    question: How do I email an invoice to a customer?
  - id: markInvoiceSent
    intent: Mark an invoice as sent
    question: Can I mark an invoice as sent without emailing it?
  - id: voidInvoice
    intent: Void an invoice
    question: How do I void an invoice I sent by mistake?
  phrasing_ops: 8
  slug: zoho-books-invoices-api
- baseURL: https://www.zohoapis.com/books/v3
  baseurl_source: declared
  description: The Items API from Zoho Books — 2 operation(s) for items.
  name: Zoho Books Items API
  phrasing_intents:
  - id: listItems
    intent: List items
    question: What items are set up in my Zoho Books account?
  - id: createItem
    intent: Create an item
    question: How do I add a new product or service to Zoho Books?
  - id: getItem
    intent: Retrieve an item
    question: How do I look up one item by ID?
  - id: updateItem
    intent: Update an item
    question: How do I change an existing item's details?
  - id: deleteItem
    intent: Delete an item
    question: How do I remove an item I no longer sell?
  phrasing_ops: 5
  slug: zoho-books-items-api
- baseURL: https://www.zohoapis.com/books/v3
  baseurl_source: declared
  description: The Organizations API from Zoho Books — 1 operation(s) for organizations.
  name: Zoho Books Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations
    question: Which organizations are set up in Zoho Books?
  phrasing_ops: 1
  slug: zoho-books-organizations-api
- description: Zoho's hosted remote MCP server for Zoho Books (OAuth-protected), exposing invoicing, bills, banking, journals, projects, items, taxes and settings as agent tools; published by Zoho in its zohobooks-a
  name: Zoho Books MCP Server
  slug: zoho-books-mcp-server
artifact_total: 23
collections:
- collection_type: open
  name: Zoho Books Contacts API
  slug: open-zoho-books-contacts-api
- collection_type: open
  name: Zoho Books Invoices API
  slug: open-zoho-books-invoices-api
- collection_type: open
  name: Zoho Books Items API
  slug: open-zoho-books-items-api
- collection_type: open
  name: Zoho Books Organizations API
  slug: open-zoho-books-organizations-api
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.zoho.com/portal/en/kb/mail/getting-started-with-zoho-mail/articles/zoho-mail-as-imap-in-iphone-ipad-apple-client
- group: agent
  href: https://artifacts.apis.io/zoho-books/agentic-access/zoho-books-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-books-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-books/finops/zoho-books-finops.yml
  title: ''
  type: FinOps
  url: finops/zoho-books-finops.yml
- group: operate
  href: https://artifacts.apis.io/zoho-books/rate-limits/zoho-books-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-books-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zoho-books/rules/zoho-books-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-books-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-books/vocabulary/zoho-books-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-books-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zoho-books/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zoho-books/conventions/zoho-books-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-books-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: auth
  href: https://artifacts.apis.io/zoho-books/scopes/zoho-books-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-books-scopes.yml
- group: design
  href: https://artifacts.apis.io/zoho-books/errors/zoho-books-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-books-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoho-books/conformance/zoho-books-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-books-conformance.yml
- group: other
  href: https://artifacts.apis.io/zoho-books/overlays/zoho-books-contacts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zoho-books-contacts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zoho-books/llms/zoho-books-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-books-llms.txt
- group: build
  href: https://artifacts.apis.io/zoho-books/mcp/zoho-books-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/zoho-books-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zoho-books/mcp/zoho-books-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zoho-books-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zoho-books/well-known/zoho-books-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-books-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-books/well-known/zoho-books-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-books-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-books/hosts/zoho-books-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-books-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-books/integrations/zoho-books-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-books-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-books/vendors/zoho-books-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-books-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zoho-books/authentication/zoho-books-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-books-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-books/plans/zoho-books-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-books-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/zoho-books/capabilities/zoho-books-capability-edges.yml
  title: Zoho Books Business Capability Map
  type: CapabilityMap
  url: capabilities/zoho-books-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/zoho-books/security/zoho-books-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-books-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-books/security/zoho-books-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-books-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zoho
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/zoho-books
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/books/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/books/api/v3/introduction/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/books/pricing/
- group: start
  title: ''
  type: Signup
  url: https://www.zoho.com/books/signup/
- group: start
  title: ''
  type: Login
  url: https://books.zoho.com/app/login
- group: operate
  title: ''
  type: Support
  url: https://www.zoho.com/books/support/
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/books/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zoho.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: start
  title: ''
  type: Console
  url: https://api-console.zoho.com/
- group: commercial
  href: https://artifacts.apis.io/zoho-books/terms/zoho-books-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zoho-books-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zoho-books/privacy/zoho-books-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zoho-books-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zoho-books/eligibility/zoho-books-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zoho-books-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-books/data-license/zoho-books-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zoho-books-data-license.yml
created: '2026-05-11'
description: Zoho Books is online accounting software for small and growing businesses that handles invoicing, expenses, banking, projects, inventory, vendor bills, reporting, and end-to-end GST/VAT compliance. It is part of the Zoho Finance suite and integrates with the rest of the Zoho One platform alongside payment gateways, banks, and tax authorities. The Zoho Books REST API exposes the full accounting data model — contacts, invoices, estimates, expenses, bills, banking, items, taxes, and reports — using OAuth 2.0 (Zoho-oauthtoken) for authentication and per-region data center base URLs.
finops:
- has_sources: true
  method: derived
  name: Zoho Books Finops
  primary_unit: price/org/month
  service_category: ''
  slug: zoho-books-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-books.png
layout: provider
mcp_servers:
- description: Remote MCP server at books.zohomcp.com requiring OAuth; 706 tools listed.
  name: Zoho Books MCP Server
  slug: zoho-books-mcp-server
modified: '2026-11-25'
name: Zoho Books
nav: Providers
network: true
overview: 'Zoho Books publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Contacts API, Invoices API, Items API, and 2 more. Tagged areas include Accounting, Bookkeeping, Invoicing, Expenses, and Banking.


  The Zoho Books catalog on APIs.io includes 1 Spectral governance ruleset.


  Zoho Books'' developer surface includes getting-started guide, authentication, documentation, pricing, signup flow, support, engineering blog, and 37 more developer resources.'
plans:
- name: Zoho Books Plans Pricing
  plan_count: 17
  slug: zoho-books-plans-pricing
- name: Zoho Books Price Estimates
  plan_count: 0
  slug: zoho-books-price-estimates
random_paper: 35
rate_limits:
- limit_count: 9
  name: Zoho Books Rate Limits
  slug: zoho-books-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Zoho Books API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: zoho-books-rules
scopes:
- name: Zoho Books Scopes
  scope_count: 78
  slug: zoho-books-scopes
  summary_line: 78 scopes
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 20.4
      score: 33.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.25
  coverage:
    artifact_dirs: 38
    catalog_earned: 69.8
    catalog_earned_first_party: 24.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 52.4
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 61.9
  previous_composite: 61.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zoho-books/zoho-books-2026-06-20T201932.png
security:
- kind: authentication
  name: Zoho Books Authentication
  slug: zoho-books-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zoho Books Domain Security
  slug: zoho-books-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Books Vulnerability Disclosure
  slug: zoho-books-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: zoho-books-create-and-send-invoice
  slug: zoho-books-create-and-send-invoice
  url: https://artifacts.apis.io/zoho-books/skills/zoho-books-create-and-send-invoice.md
- name: zoho-books-maintain-items
  slug: zoho-books-maintain-items
  url: https://artifacts.apis.io/zoho-books/skills/zoho-books-maintain-items.md
- name: zoho-books-manage-contacts
  slug: zoho-books-manage-contacts
  url: https://artifacts.apis.io/zoho-books/skills/zoho-books-manage-contacts.md
slug: zoho-books
tags:
- Accounting
- Bookkeeping
- Invoicing
- Expenses
- Banking
- Small Business
- GST
- VAT
- Zoho
website: https://www.zoho.com/books/
---
