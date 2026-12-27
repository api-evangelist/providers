---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Exact Online Agentic Access
  operation_count: 26
  slug: exact-online-agentic-access
  summary_line: 26 operations · 13 acting
api_count: 1
apis:
- description: REST and OData API (v1) for Exact Online covering financials, sales, purchasing, inventory, HRM, CRM, project management, and master data. Authentication is OAuth 2.0; applications register in the Exa
  name: Exact Online REST / OData API
  slug: rest-api
- baseURL: https://start.exactonline.nl/api/v1
  baseurl_source: declared
  description: The CRM API from Exact Online — 4 operation(s) for crm.
  name: Exact Online CRM API
  phrasing_intents:
  - id: listAccounts
    intent: List CRM accounts
    question: Which customers are set up in my CRM division?
  - id: createAccount
    intent: Create a CRM account
    question: How do I add a new customer account to the CRM?
  - id: getAccount
    intent: Get a CRM account
    question: What are the details of one customer account?
  - id: updateAccount
    intent: Update a CRM account
    question: How do I change an existing customer account's email or phone?
  - id: deleteAccount
    intent: Delete a CRM account
    question: How do I remove a customer account from the CRM?
  - id: listContacts
    intent: List contacts
    question: Which contacts are stored in the CRM?
  - id: createContact
    intent: Create a contact
    question: How do I add a new contact to a customer account?
  - id: getContact
    intent: Get a contact
    question: What are the details of one contact?
  phrasing_ops: 10
  slug: exact-online-crm-api
- baseURL: https://start.exactonline.nl/api/v1
  baseurl_source: declared
  description: The Financial API from Exact Online — 1 operation(s) for financial.
  name: Exact Online Financial API
  phrasing_intents:
  - id: listGLAccounts
    intent: List general-ledger accounts
    question: Which general-ledger accounts exist in my division?
  - id: createGLAccount
    intent: Create a general-ledger account
    question: How do I add a new general-ledger account?
  phrasing_ops: 2
  slug: exact-online-financial-api
- baseURL: https://start.exactonline.nl/api/v1
  baseurl_source: declared
  description: The Logistics API from Exact Online — 1 operation(s) for logistics.
  name: Exact Online Logistics API
  phrasing_intents:
  - id: listItems
    intent: List logistics items
    question: What items are available in my logistics division?
  - id: createItem
    intent: Create a logistics item
    question: How do I add a new item to logistics?
  phrasing_ops: 2
  slug: exact-online-logistics-api
- baseURL: https://start.exactonline.nl/api/v1
  baseurl_source: declared
  description: The Purchase API from Exact Online — 1 operation(s) for purchase.
  name: Exact Online Purchase API
  phrasing_intents:
  - id: listPurchaseOrders
    intent: List purchase orders
    question: Which purchase orders have I created?
  - id: createPurchaseOrder
    intent: Create a purchase order
    question: How do I create a purchase order for a supplier?
  phrasing_ops: 2
  slug: exact-online-purchase-api
- baseURL: https://start.exactonline.nl/api/v1
  baseurl_source: declared
  description: The Sales API from Exact Online — 3 operation(s) for sales.
  name: Exact Online Sales API
  phrasing_intents:
  - id: listSalesInvoices
    intent: List sales invoices
    question: Which sales invoices have been issued in a division?
  - id: createSalesInvoice
    intent: Create a sales invoice
    question: How do I issue a new sales invoice to a customer?
  - id: getSalesInvoice
    intent: Get a sales invoice
    question: What are the details of one sales invoice?
  - id: updateSalesInvoice
    intent: Update a sales invoice
    question: Can I change the amount or status of an existing sales invoice?
  - id: deleteSalesInvoice
    intent: Delete a sales invoice
    question: How do I delete a sales invoice?
  - id: listSalesOrders
    intent: List sales orders
    question: Which sales orders exist in a division?
  - id: createSalesOrder
    intent: Create a sales order
    question: How do I create a new sales order?
  phrasing_ops: 7
  slug: exact-online-sales-api
- baseURL: https://start.exactonline.nl/api/v1
  baseurl_source: declared
  description: The System API from Exact Online — 3 operation(s) for system.
  name: Exact Online System API
  phrasing_intents:
  - id: getCurrentMe
    intent: Get the current user and division
    question: Which division am I logged in to?
  - id: listDivisions
    intent: List divisions the user can access
    question: Which divisions can I access in this division?
  - id: listAllDivisions
    intent: List all licensed divisions
    question: Which divisions does our organization license across all divisions?
  phrasing_ops: 3
  slug: exact-online-system-api
artifact_total: 21
collections:
- collection_type: open
  name: Exact Online REST / OData CRM API
  slug: open-exact-online-crm-api
- collection_type: open
  name: Exact Online REST / OData CRM Financial API
  slug: open-exact-online-financial-api
- collection_type: open
  name: Exact Online REST / OData CRM Logistics API
  slug: open-exact-online-logistics-api
- collection_type: open
  name: Exact Online REST / OData CRM Purchase API
  slug: open-exact-online-purchase-api
- collection_type: open
  name: Exact Online REST / OData CRM Sales API
  slug: open-exact-online-sales-api
- collection_type: open
  name: Exact Online REST / OData CRM System API
  slug: open-exact-online-system-api
- collection_type: open
  name: Exact Online REST / OData API
  slug: open-exact-online
common:
- group: other
  href: https://artifacts.apis.io/exact-online/capabilities/exact-online-capability-edges.yml
  title: Exact Online Business Capability Map
  type: CapabilityMap
  url: capabilities/exact-online-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/exact-online/agentic-access/exact-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exact-online-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/exact-online/security/exact-online-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/exact-online-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/exact-online/security/exact-online-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exact-online-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exact-online/security/exact-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exact-online-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/exact-online/authentication/exact-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exact-online-authentication.yml
- group: auth
  href: https://artifacts.apis.io/exact-online/scopes/exact-online-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/exact-online-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exact
- group: company
  title: ''
  type: Website
  url: https://www.exact.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.exactonline.com/community/s/knowledge-base
- group: docs
  title: ''
  type: API Documentation
  url: https://start.exactonline.nl/docs/HlpRestAPIResources.aspx
- group: commercial
  title: ''
  type: Pricing
  url: https://www.exact.com/nl/software/prijs
- group: start
  title: ''
  type: Signup
  url: https://www.exact.com/nl/probeer-gratis
- group: other
  title: ''
  type: App Center
  url: https://apps.exactonline.com
- group: company
  title: ''
  type: Blog
  url: https://www.exact.com/nl/blog?format=feed&type=rss
- group: other
  href: https://artifacts.apis.io/exact-online/compliance/exact-online-compliance.yml
  title: ''
  type: Attestations
  url: compliance/exact-online-compliance.yml
created: '2026-05-11'
description: Exact Online is a Dutch cloud business software suite from Exact (Delft, NL) serving SMEs and accountants with accounting, ERP, invoicing, CRM, project management, and AI-driven automation, used by more than 675,000 companies. The platform exposes a comprehensive REST and OData API covering financial, HRM, logistics, CRM, and project data across regional deployments (start.exactonline.nl, .co.uk, .be, .de, .fr, .es, .com). Authentication is via OAuth 2.0 with regional authorization and token endpoints.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/exact-online.png
layout: provider
modified: '2026-05-11'
name: Exact Online
nav: Providers
network: true
overview: 'Exact Online publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including CRM API, Financial API, Logistics API, and 4 more. Tagged areas include Accounting, ERP, Invoicing, Business Software, and CRM.


  The Exact Online catalog on APIs.io includes 1 Spectral governance ruleset.


  Exact Online''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 11 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Exact Online API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: exact-online-rules
scopes:
- name: Exact Online Scopes
  scope_count: 0
  slug: exact-online-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.07
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/exact-online/exact-online-2026-06-20T180917.png
security:
- kind: authentication
  name: Exact Online Authentication
  slug: exact-online-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Exact Online Domain Security
  slug: exact-online-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Exact Online Vulnerability Disclosure
  slug: exact-online-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
- kind: trust-center
  name: Exact Online Trust Center
  slug: exact-online-trust-center
  summary_line: GDPR
slug: exact-online
tags:
- Accounting
- ERP
- Invoicing
- Business Software
- CRM
- Financial Software
- Small Business
website: https://www.exact.com
---
