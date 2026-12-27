---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Zoho Invoice Agentic Access
  operation_count: 28
  slug: zoho-invoice-agentic-access
  summary_line: 28 operations · 18 acting
api_count: 1
apis:
- description: REST API for managing organizations, contacts, items, invoices, estimates, credit notes, recurring invoices, expenses, projects, time entries, and customer payments. Authentication is OAuth 2.0 with O
  name: Zoho Invoice API
  slug: api
- baseURL: https://www.zohoapis.com/invoice/v3
  baseurl_source: declared
  description: The Contacts API from Zoho Invoice — 3 operation(s) for contacts.
  name: Zoho Invoice Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: Who are my customers and vendors in Zoho Invoice?
  - id: createContact
    intent: Create a contact
    question: How do I add a new customer or vendor?
  - id: getContact
    intent: Retrieve a contact
    question: What details are stored for one contact?
  - id: updateContact
    intent: Update a contact
    question: Can I edit a customer's email or address?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a customer or vendor?
  - id: enableContactPortal
    intent: Give a contact portal access
    question: Can a customer view their invoices online?
  phrasing_ops: 6
  slug: zoho-invoice-contacts-api
- baseURL: https://www.zohoapis.com/invoice/v3
  baseurl_source: declared
  description: The Credit Notes API from Zoho Invoice — 2 operation(s) for credit notes.
  name: Zoho Invoice Credit Notes API
  phrasing_intents:
  - id: listCreditNotes
    intent: List credit notes
    question: Which credit notes have I issued?
  - id: createCreditNote
    intent: Issue a credit note
    question: How do I issue a credit note to a customer?
  - id: getCreditNote
    intent: Retrieve a credit note
    question: What are the details of one credit note?
  - id: updateCreditNote
    intent: Update a credit note
    question: Can I edit a credit note I already issued?
  - id: deleteCreditNote
    intent: Delete a credit note
    question: Can I delete a credit note?
  phrasing_ops: 5
  slug: zoho-invoice-credit-notes-api
- baseURL: https://www.zohoapis.com/invoice/v3
  baseurl_source: declared
  description: The Estimates API from Zoho Invoice — 2 operation(s) for estimates.
  name: Zoho Invoice Estimates API
  phrasing_intents:
  - id: listEstimates
    intent: List estimates
    question: Which estimates have I sent out?
  - id: createEstimate
    intent: Create an estimate
    question: How do I send a quote to a customer?
  - id: getEstimate
    intent: Retrieve an estimate
    question: What are the line items on a specific estimate?
  - id: updateEstimate
    intent: Update an estimate
    question: Can I change the line items on an estimate?
  - id: deleteEstimate
    intent: Delete an estimate
    question: Can I delete an estimate I sent by mistake?
  phrasing_ops: 5
  slug: zoho-invoice-estimates-api
- baseURL: https://www.zohoapis.com/invoice/v3
  baseurl_source: declared
  description: The Invoices API from Zoho Invoice — 6 operation(s) for invoices.
  name: Zoho Invoice Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: What invoices have I sent out?
  - id: createInvoice
    intent: Create an invoice
    question: How do I create a new invoice for a customer?
  - id: getInvoice
    intent: Retrieve an invoice
    question: How do I look up one invoice by its ID?
  - id: updateInvoice
    intent: Update an invoice
    question: Can I edit an invoice after creating it?
  - id: deleteInvoice
    intent: Delete an invoice
    question: Can I permanently delete an invoice?
  - id: markInvoiceSent
    intent: Mark an invoice as sent
    question: How do I mark an invoice as sent?
  - id: voidInvoice
    intent: Void an invoice
    question: Can I void an invoice I already sent?
  - id: emailInvoice
    intent: Email an invoice to a customer
    question: How do I email an invoice to a customer?
  phrasing_ops: 10
  slug: zoho-invoice-invoices-api
- baseURL: https://www.zohoapis.com/invoice/v3
  baseurl_source: declared
  description: The Organizations API from Zoho Invoice — 1 operation(s) for organizations.
  name: Zoho Invoice Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List my organizations
    question: Which organizations do I have access to in Zoho Invoice?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  phrasing_ops: 2
  slug: zoho-invoice-organizations-api
artifact_total: 19
collections:
- collection_type: open
  name: Zoho Invoice Contacts API
  slug: open-zoho-invoice-contacts-api
- collection_type: open
  name: Zoho Invoice Credit Notes API
  slug: open-zoho-invoice-credit-notes-api
- collection_type: open
  name: Zoho Invoice Estimates API
  slug: open-zoho-invoice-estimates-api
- collection_type: open
  name: Zoho Invoice Invoices API
  slug: open-zoho-invoice-invoices-api
- collection_type: open
  name: Zoho Invoice Organizations API
  slug: open-zoho-invoice-organizations-api
common:
- group: agent
  href: https://artifacts.apis.io/zoho-invoice/agentic-access/zoho-invoice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-invoice-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/zoho-invoice/rate-limits/zoho-invoice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-invoice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-invoice/plans/zoho-invoice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-invoice-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zoho-invoice/rules/zoho-invoice-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-invoice-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-invoice/vocabulary/zoho-invoice-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-invoice-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: auth
  href: https://artifacts.apis.io/zoho-invoice/scopes/zoho-invoice-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-invoice-scopes.yml
- group: design
  href: https://artifacts.apis.io/zoho-invoice/errors/zoho-invoice-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-invoice-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoho-invoice/conformance/zoho-invoice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-invoice-conformance.yml
- group: other
  href: https://artifacts.apis.io/zoho-invoice/overlays/zoho-invoice-contacts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zoho-invoice-contacts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zoho-invoice/llms/zoho-invoice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-invoice-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoho-invoice/well-known/zoho-invoice-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-invoice-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-invoice/well-known/zoho-invoice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-invoice-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-invoice/hosts/zoho-invoice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-invoice-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-invoice/integrations/zoho-invoice-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-invoice-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-invoice/vendors/zoho-invoice-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-invoice-vendors.yml
- group: build
  href: https://artifacts.apis.io/zoho-invoice/packages/zoho-invoice-packages.yml
  title: ''
  type: SDKs
  url: packages/zoho-invoice-packages.yml
- group: build
  href: https://artifacts.apis.io/zoho-invoice/packages/zoho-invoice-packages.yml
  title: ''
  type: Packages
  url: packages/zoho-invoice-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/home
- group: start
  title: ''
  type: SignUp
  url: https://accounts.zoho.com/signin?servicename=ZohoInvoice&signupurl=https://www.zoho.com/us/invoice/signup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.zoho.com/portal/en/kb/mail/getting-started-with-zoho-mail/articles/zoho-mail-as-imap-in-iphone-ipad-apple-client
- group: auth
  href: https://artifacts.apis.io/zoho-invoice/authentication/zoho-invoice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-invoice-authentication.yml
- group: other
  href: https://artifacts.apis.io/zoho-invoice/capabilities/zoho-invoice-capability-edges.yml
  title: Zoho Invoice Business Capability Map
  type: CapabilityMap
  url: capabilities/zoho-invoice-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/zoho-invoice/security/zoho-invoice-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-invoice-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-invoice/security/zoho-invoice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-invoice-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zoho
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/invoice
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/invoice/api/v3
- group: start
  title: ''
  type: Signup
  url: https://www.zoho.com/invoice/signup
- group: start
  title: ''
  type: Console
  url: https://api-console.zoho.com
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/invoice/blog/feed/
created: '2026-05-11'
description: Zoho Invoice is a cloud-based invoicing application for small businesses and freelancers that supports customer management, estimates, invoices, recurring billing, expense tracking, time tracking, and online payment collection. The Zoho Invoice REST API provides full CRUD access to organizations, contacts, items, invoices, estimates, credit notes, expenses, projects, time entries, and customer payments. Authentication uses OAuth 2.0 with region-specific data center domains (.com, .eu, .in, .com.au, .jp, .ca, .com.cn, .sa).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-invoice.png
layout: provider
modified: '2026-05-11'
name: Zoho Invoice
nav: Providers
network: true
overview: 'Zoho Invoice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Contacts API, Credit Notes API, Estimates API, and 3 more. Tagged areas include Invoicing, Accounting, Small Business, Billing, and Expense Tracking.


  The Zoho Invoice catalog on APIs.io includes 1 Spectral governance ruleset.


  Zoho Invoice''s developer surface includes support, signup flow, getting-started guide, authentication, documentation, developer console, engineering blog, and 27 more developer resources.'
plans:
- name: Zoho Invoice Plans Pricing
  plan_count: 1
  slug: zoho-invoice-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: Zoho Invoice Rate Limits
  slug: zoho-invoice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Zoho Invoice API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: zoho-invoice-rules
scopes:
- name: Zoho Invoice Scopes
  scope_count: 33
  slug: zoho-invoice-scopes
  summary_line: 33 scopes
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.43
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 52.4
    developer_ergonomics: 62.8
    discoverability: 83.9
    operational_transparency: 42.9
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zoho-invoice/zoho-invoice-2026-06-20T201940.png
security:
- kind: authentication
  name: Zoho Invoice Authentication
  slug: zoho-invoice-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zoho Invoice Domain Security
  slug: zoho-invoice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Invoice Vulnerability Disclosure
  slug: zoho-invoice-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zoho-invoice
tags:
- Invoicing
- Accounting
- Small Business
- Billing
- Expense Tracking
- Software-as-a-Service
website: https://www.zoho.com/invoice
---
