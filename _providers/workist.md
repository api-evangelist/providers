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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: Workist Agentic Access
  operation_count: 63
  slug: workist-agentic-access
  summary_line: 63 operations · 47 acting
api_count: 1
apis:
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Delivery Notes API from Workist — 5 operation(s) for delivery notes.
  name: Workist Delivery Notes API
  phrasing_intents:
  - id: delivery_notes_list
    intent: List delivery note processing records
    question: Which delivery notes have been processed for a given channel?
  - id: delivery_notes_create
    intent: Process a new delivery note
    question: How do I upload a delivery note for data extraction?
  - id: delivery_notes_retrieve
    intent: Get a delivery note processing record
    question: What data was extracted from a specific delivery note?
  - id: delivery_notes_destroy
    intent: Delete a delivery note processing record
    question: How do I delete a delivery note record I no longer need?
  - id: delivery_notes_assign_user_update
    intent: Assign a user to a delivery note
    question: How do I assign a user to a delivery note for review?
  - id: delivery_notes_mark_imported_update
    intent: Mark a delivery note as imported
    question: How do I mark a delivery note as imported into the target system?
  - id: delivery_notes_meta_partial_update
    intent: Update a delivery note's sender and subject
    question: How do I correct the sender or subject of a delivery note?
  phrasing_ops: 7
  slug: workist-delivery-notes-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Invoices API from Workist — 5 operation(s) for invoices.
  name: Workist Invoices API
  phrasing_intents:
  - id: invoices_list
    intent: List invoice processing records
    question: Which invoices have been processed in a given channel?
  - id: invoices_create
    intent: Process a new invoice file
    question: How do I upload a scanned invoice for data extraction?
  - id: invoices_retrieve
    intent: Get an invoice processing record
    question: What data was extracted from a specific invoice?
  - id: invoices_destroy
    intent: Delete an invoice processing record
    question: Can I delete an invoice processing record I no longer need?
  - id: invoices_assign_user_update
    intent: Assign a user to an invoice
    question: How do I assign an invoice to a specific user for review?
  - id: invoices_mark_imported_update
    intent: Mark an invoice as imported
    question: How do I mark an invoice as imported into my accounting system?
  - id: invoices_meta_partial_update
    intent: Update an invoice's sender and subject
    question: Can I correct the sender or subject of an invoice?
  phrasing_ops: 7
  slug: workist-invoices-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The List Of Services API from Workist — 6 operation(s) for list of services.
  name: Workist List Of Services API
  phrasing_intents:
  - id: list_of_services_list
    intent: List processing records for a document type
    question: Which processing records were created for a document type in a date range?
  - id: list_of_services_create
    intent: Create a processing record for a document type
    question: How do I start processing a new document for a document type?
  - id: list_of_services_retrieve
    intent: Get a processing record for a document type
    question: What fields were extracted from a specific document type record?
  - id: list_of_services_destroy
    intent: Delete a processing record for a document type
    question: How do I delete a processing record for a document type?
  - id: list_of_services_assign_user_update
    intent: Assign a user to a document type record
    question: How do I assign a user to a document type processing record?
  - id: list_of_services_generate_x94_create
    intent: Generate a list of services from a record
    question: How do I generate a list of services from a document type record?
  - id: list_of_services_mark_imported_update
    intent: Mark a document type record as imported
    question: How do I mark a document type record as imported into a system?
  - id: list_of_services_meta_partial_update
    intent: Update meta on a document type record
    question: How do I update the sender or subject on a document type record?
  phrasing_ops: 8
  slug: workist-list-of-services-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Master Data API from Workist — 12 operation(s) for master data.
  name: Workist Master Data API
  phrasing_intents:
  - id: addresses_imports_create
    intent: Import address master data
    question: How do I bulk import a list of addresses into Workist?
  - id: articles_imports_create
    intent: Import article master data
    question: How do I import a batch of articles into Workist?
  - id: clients_imports_create
    intent: Import client master data
    question: How do I import a list of clients into Workist?
  - id: contacts_imports_create
    intent: Import contact master data
    question: How do I import a batch of contacts into Workist?
  - id: conversion_factors_imports_create
    intent: Import conversion factor master data
    question: How do I import conversion factors for my units of measure?
  - id: framework_contracts_imports_create
    intent: Import framework contract master data
    question: How do I import framework contracts into Workist?
  - id: imports_list
    intent: List all master data import runs
    question: Which master data imports have I run?
  - id: imports_create
    intent: Import master data
    question: How do I import customer or product data into Workist?
  phrasing_ops: 13
  slug: workist-master-data-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Order Confirmations API from Workist — 5 operation(s) for order confirmations.
  name: Workist Order Confirmations API
  phrasing_intents:
  - id: order_confirmations_list
    intent: List order confirmation processing records
    question: Which order confirmations were processed in a given channel?
  - id: order_confirmations_create
    intent: Create an order confirmation processing record
    question: How do I upload an order confirmation for processing?
  - id: order_confirmations_retrieve
    intent: Get an order confirmation processing record
    question: What data was extracted from a specific order confirmation?
  - id: order_confirmations_destroy
    intent: Delete an order confirmation processing record
    question: Can I delete an order confirmation record I uploaded by mistake?
  - id: order_confirmations_assign_user_update
    intent: Assign a user to an order confirmation
    question: How do I assign a user to an order confirmation record?
  - id: order_confirmations_mark_imported_update
    intent: Mark an order confirmation as imported
    question: How do I mark an order confirmation as imported into my system?
  - id: order_confirmations_meta_partial_update
    intent: Update meta on an order confirmation
    question: Can I change the sender or subject on an order confirmation record?
  phrasing_ops: 7
  slug: workist-order-confirmations-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Orders API from Workist — 5 operation(s) for orders.
  name: Workist Orders API
  phrasing_intents:
  - id: orders_list
    intent: List document processing records
    question: Which documents have been processed in a given channel?
  - id: orders_create
    intent: Submit a document for processing
    question: How do I send a file to be extracted into a processing record?
  - id: orders_retrieve
    intent: Get a document processing record
    question: What fields were extracted from a specific document?
  - id: orders_destroy
    intent: Delete a document processing record
    question: How do I remove a processing record I no longer need?
  - id: orders_assign_user_update
    intent: Assign a user to a processing record
    question: How do I assign a user to a document processing record?
  - id: orders_mark_imported_update
    intent: Mark a processing record as imported
    question: How do I mark a processed record as imported into my system?
  - id: orders_meta_partial_update
    intent: Update a processing record's meta fields
    question: How do I change the sender or subject on a processing record?
  phrasing_ops: 7
  slug: workist-orders-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Property Bills API from Workist — 5 operation(s) for property bills.
  name: Workist Property Bills API
  phrasing_intents:
  - id: property_bills_list
    intent: List property bill processing records
    question: Which property bill records have been processed in a given channel?
  - id: property_bills_create
    intent: Process a property bill file
    question: How do I extract data from a property bill file?
  - id: property_bills_retrieve
    intent: Get a property bill processing record
    question: What data was extracted from a specific property bill?
  - id: property_bills_destroy
    intent: Delete a property bill record
    question: How do I delete a property bill processing record?
  - id: property_bills_assign_user_update
    intent: Assign a user to a property bill record
    question: How do I assign a user to a property bill record?
  - id: property_bills_mark_imported_update
    intent: Mark a property bill record as imported
    question: How do I mark a property bill record as imported into my accounting system?
  - id: property_bills_meta_partial_update
    intent: Update a property bill record's meta
    question: How do I change the sender or subject on a property bill record?
  phrasing_ops: 7
  slug: workist-property-bills-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Rfq API from Workist — 5 operation(s) for rfq.
  name: Workist Rfq API
  phrasing_intents:
  - id: rfq_list
    intent: List processing records for a document type
    question: Which processing records exist for a given document type?
  - id: rfq_create
    intent: Create a processing record for a document
    question: How do I start extracting data from a new document?
  - id: rfq_retrieve
    intent: Get a processing record for a document
    question: What data was extracted from a specific document?
  - id: rfq_destroy
    intent: Delete a processing record
    question: How do I remove a processing record?
  - id: rfq_assign_user_update
    intent: Assign a user to a processing record
    question: How do I assign a user to a document extraction record?
  - id: rfq_mark_imported_update
    intent: Mark a processing record as imported
    question: How do I mark a document extraction record as imported?
  - id: rfq_meta_partial_update
    intent: Update a processing record's sender and subject
    question: How do I correct the sender or subject of a document extraction record?
  phrasing_ops: 7
  slug: workist-rfq-api
artifact_total: 24
collections:
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes API
  slug: open-workist-delivery-notes-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes Invoices API
  slug: open-workist-invoices-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes List Of Services API
  slug: open-workist-list-of-services-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes Master Data API
  slug: open-workist-master-data-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes Order Confirmations API
  slug: open-workist-order-confirmations-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes Orders API
  slug: open-workist-orders-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes Property Bills API
  slug: open-workist-property-bills-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes Rfq API
  slug: open-workist-rfq-api
common:
- group: commercial
  href: https://artifacts.apis.io/workist/plans/workist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workist-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/workist/capabilities/workist-capability-edges.yml
  title: Workist Business Capability Map
  type: CapabilityMap
  url: capabilities/workist-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workist/agentic-access/workist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workist-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workist/security/workist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workist-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workist/authentication/workist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workist-authentication.yml
- group: agent
  href: https://artifacts.apis.io/workist/llms/workist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workist-llms.txt
- group: agent
  href: https://artifacts.apis.io/workist/well-known/workist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workist-well-known.yml
- group: agent
  href: https://artifacts.apis.io/workist/mcp/workist-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/workist-mcp.yml
- group: other
  href: https://artifacts.apis.io/workist/overlays/workist-integrations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workist-integrations-overlay.yaml
- group: design
  href: https://artifacts.apis.io/workist/conformance/workist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workist-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.workist.com/en
- group: design
  href: https://artifacts.apis.io/workist/errors/workist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workist-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workist/lifecycle/workist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workist-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/workist/conventions/workist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workist-conventions.yml
- group: design
  href: https://artifacts.apis.io/workist/data-model/workist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workist-data-model.yml
- group: agent
  href: https://artifacts.apis.io/workist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.workist.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.workist.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.workist.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://api.workist.com/v1/swagger/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.workist.com/en/docs/api-documentation/quickstart/
- group: start
  title: ''
  type: Login
  url: https://wb.workist.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.workist.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.workist.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.workist.com/en/docs/faq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workist
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workist.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workist.com/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workist.com/en/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/workist/terms/workist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workist/privacy/workist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workist/compliance/workist-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workist-compliance.yml
- group: other
  href: https://artifacts.apis.io/workist/eligibility/workist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workist-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/workist/ai-preferences/workist-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/workist-ai-preferences.yml
created: '2026-07-17'
description: Workist is a Berlin-based AI document-automation company whose WorKI system automates B2B order entry and inquiry handling — extracting data from emails and PDFs, validating it against ERP master data, and writing structured transactions back into 20+ ERP systems such as SAP S/4HANA, Microsoft Dynamics 365, Oracle NetSuite, and Sage. The Workist Integrations & Developer API is a bearer-token REST API for uploading documents (orders, invoices, delivery notes, order confirmations, RFQs, property bills, lists of services), retrieving processed results, and importing ERP master data in batches.
finops:
- has_sources: true
  method: derived
  name: Workist Finops
  primary_unit: ''
  service_category: ''
  slug: workist-finops
  template: true
image: https://docs.workist.com/img/workist_icon.svg
layout: provider
modified: '2026-07-21'
name: Workist
nav: Providers
network: true
overview: 'Workist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Delivery Notes API, Invoices API, List Of Services API, and 5 more. Tagged areas include Documents, Document Processing, Artificial Intelligence, Automation, and Order.


  The Workist catalog on APIs.io includes 1 Spectral governance ruleset.


  Workist''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 27 more developer resources.'
plans:
- name: Workist Plans Pricing
  plan_count: 6
  slug: workist-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Workist API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 2
  slug: workist-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.44
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 59.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workist/workist-2026-08-17T082941.png
security:
- kind: authentication
  name: Workist Authentication
  slug: workist-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Workist Domain Security
  slug: workist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Import ERP master data into Workist
  slug: workist-import-master-data
  url: https://artifacts.apis.io/workist/skills/workist-import-master-data.md
- name: Process orders through Workist
  slug: workist-process-orders
  url: https://artifacts.apis.io/workist/skills/workist-process-orders.md
slug: workist
tags:
- Documents
- Document Processing
- Artificial Intelligence
- Automation
- Order
- Invoices
- ERP
- B2B
- Master Data
website: https://www.workist.com
---
