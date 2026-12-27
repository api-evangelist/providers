---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 7
  name: Qargo Agentic Access
  operation_count: 114
  slug: qargo-agentic-access
  summary_line: 114 operations · 64 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: Fleet dispatch and subcontractor-specific endpoints for transportation management.
  name: Qargo Subcontractor API
  slug: qargo-subcontractor-api
- description: Customer portal endpoints for order tracking, status monitoring and customer-facing operations.
  name: Qargo Customer API
  slug: qargo-customer-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Accounting API from Qargo — 33 operation(s) for api / accounting.
  name: Qargo API / Accounting API
  phrasing_intents:
  - id: List_accounts_v1_accounting_accounts_get
    intent: List accounting codes
    question: What chart of accounts codes are set up for my tenant?
  - id: Retrieve_account_v1_accounting_accounts__id__get
    intent: Get an accounting code
    question: What are the details of one accounting code?
  - id: Create_an_exchange_rate_v1_accounting_exchange_rate_post
    intent: Create an exchange rate
    question: How do I set a new exchange rate for a currency pair?
  - id: List_exchange_rates_v1_accounting_exchange_rate_get
    intent: List exchange rates
    question: What exchange rates are set up for a currency pair?
  - id: Retrieve_purchase_credit_note_v1_accounting_purchase_credit_note__id__get
    intent: Get a purchase credit note
    question: What are the details of a supplier credit note?
  - id: Update_purchase_credit_note_v1_accounting_purchase_credit_note__id__patch
    intent: Update a purchase credit note
    question: Can I change the custom fields on a purchase credit note?
  - id: Retrieve_purchase_credit_note_documents_v1_accounting_purchase_credit_note__id__documents_get
    intent: Get documents for a purchase credit note
    question: Where can I download the documents attached to a supplier credit note?
  - id: Report_refund_status_for_purchase_credit_note_v1_accounting_purchase_credit_note__id__refund_update_status_post
    intent: Report a refund on a purchase credit note
    question: How do I tell Qargo that a supplier credit note was refunded?
  phrasing_ops: 45
  slug: qargo-api-accounting-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Authentication API from Qargo — 1 operation(s) for api / authentication.
  name: Qargo API / Authentication API
  phrasing_intents:
  - id: generate_token_v1_auth_token_post
    intent: Generate an API token
    question: How do I get an API token to call the Qargo TMS API?
  phrasing_ops: 1
  slug: qargo-api-authentication-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Company API from Qargo — 6 operation(s) for api / company.
  name: Qargo API / Company API
  phrasing_intents:
  - id: list_companies_v1_companies_company_get
    intent: List companies
    question: Which companies are set up in Qargo?
  - id: create_company_v1_companies_company_post
    intent: Create a company
    question: How do I add a new customer or supplier company?
  - id: get_company_documents_v1_companies_company__company_id__documents_get
    intent: List a company's documents
    question: What documents are on file for a company?
  - id: create_company_document_v1_companies_company__company_id__documents_post
    intent: Upload a document to a company
    question: How do I upload a certificate to a company?
  - id: List_company_validities_v1_companies_company__company_id__validity_get
    intent: List a company's validities
    question: Which validities are set up for a company?
  - id: Create_company_validity_request_v1_companies_company__company_id__validity_post
    intent: Request a validity for a company
    question: How do I request a validity for a company?
  - id: Get_company_validity_v1_companies_company__company_id__validity__id__get
    intent: Get a company's validity
    question: What is the status of a specific validity on a company?
  - id: Update_company_validity_v1_companies_company__company_id__validity__id__put
    intent: Replace a company validity
    question: How do I replace a validity on a company?
  phrasing_ops: 14
  slug: qargo-api-company-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Document API from Qargo — 2 operation(s) for api / document.
  name: Qargo API / Document API
  phrasing_intents:
  - id: download_document_v1_documents_document__id__download_get
    intent: Download a document
    question: How do I download a document by its ID?
  - id: Upload_document_content_v1_documents_document_upload_content_post
    intent: Upload document content
    question: How do I upload the content of a document?
  phrasing_ops: 2
  slug: qargo-api-document-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Order API from Qargo — 8 operation(s) for api / order.
  name: Qargo API / Order API
  phrasing_intents:
  - id: import_order_v1_orders_order_upload_post
    intent: Create or update transport orders
    question: How do I import a new freight order from my system?
  - id: get_order_import_status_v1_orders_order_upload__upload_id__get
    intent: Check an order import's status
    question: Has my order import finished processing?
  - id: get_order_details_v1_orders_order__order_id__get
    intent: Get a transport order's details
    question: What are the consignments and stops on a freight order?
  - id: List_Order_Charges_v1_orders_order__order_id__charges_get
    intent: List charges on an order
    question: What charges are listed on a freight order?
  - id: Approve_Order_Charges_v1_orders_order__order_id__charges_approval_post
    intent: Approve or reject order charges
    question: How do I approve the charges on a freight order?
  - id: list_order_documents_v1_orders_order__order_id__documents_get
    intent: List documents attached to an order
    question: Where can I find the documents attached to a freight order?
  - id: order_export_v1_orders_order__order_id__export_get
    intent: Export an order as a blueprint
    question: Can I export an order as a blueprint for a new order?
  - id: order_status_v1_orders_order__order_id__status_get
    intent: Get an order's status
    question: What is the current status of a freight order?
  phrasing_ops: 8
  slug: qargo-api-order-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Resource API from Qargo — 8 operation(s) for api / resource.
  name: Qargo API / Resource API
  phrasing_intents:
  - id: Create_resource_v1_resources_resource_post
    intent: Create a resource
    question: How do I create a new truck driver as a resource?
  - id: List_resources_v1_resources_resource_get
    intent: List resources
    question: What resources are registered in Qargo?
  - id: Update_resource_v1_resources_resource__resource_id__put
    intent: Replace a resource's details
    question: How do I overwrite all fields of an existing resource?
  - id: Patch_resource_v1_resources_resource__resource_id__patch
    intent: Partially update a resource
    question: Can I change just a resource's note or custom fields?
  - id: Archive_resource_v1_resources_resource__resource_id__delete
    intent: Archive a resource
    question: How do I archive a resource that is no longer used?
  - id: Get_resource_v1_resources_resource__resource_id__get
    intent: Get a resource
    question: What are the details of a specific resource?
  - id: List_resource_unavailabilities_v1_resources_resource__resource_id__unavailability_get
    intent: List a resource's unavailabilities
    question: When is a particular resource unavailable?
  - id: Create_resource_unavailabilities_v1_resources_resource__resource_id__unavailability_post
    intent: Add an unavailability to a resource
    question: How do I mark a resource as unavailable for a period?
  phrasing_ops: 18
  slug: qargo-api-resource-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Task API from Qargo — 3 operation(s) for api / task.
  name: Qargo API / Task API
  phrasing_intents:
  - id: list_available_tasks_v1_tasks_available_tasks_get
    intent: List tasks available to me
    question: Which tasks are available for me to pick up?
  - id: get_task_detail_v1_tasks_task__id__get
    intent: Get a task's details
    question: What are the details of a specific task?
  - id: update_task_status_v1_tasks_task__id__update_status_post
    intent: Update a task's status
    question: How do I mark a task as completed?
  phrasing_ops: 3
  slug: qargo-api-task-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Trip API from Qargo — 3 operation(s) for api / trip.
  name: Qargo API / Trip API
  phrasing_intents:
  - id: get_trip_by_id_v1_trips_trip__trip_id__get
    intent: Get a trip
    question: How do I look up a trip by its ID?
  - id: get_trip_costs_v1_trips_trip__trip_id__costs_get
    intent: Get a trip's costs
    question: What charges are on a freight trip?
  - id: get_trip_documents_v1_trips_trip__trip_id__documents_get
    intent: Get a trip's documents
    question: Where are the order and consignment documents for a trip?
  phrasing_ops: 3
  slug: qargo-api-trip-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The System API from Qargo — 1 operation(s) for system.
  name: Qargo System API
  phrasing_intents:
  - id: who_am_i_me_get
    intent: Check which user I am authenticated as
    question: Which user is my API key authenticated as?
  phrasing_ops: 1
  slug: qargo-system-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required role: `API_ACCOUNTING`. See [Accounting](/docs/section/accounting) for more information.'
  name: Qargo Use case / Accounting API
  phrasing_intents:
  - id: billing-document-update-webhook
    intent: Push invoice or credit note status changes back to Qargo
    question: How do I tell Qargo that an invoice was paid in my accounting system?
  phrasing_ops: 1
  slug: qargo-use-case-accounting-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'This section provides an overview of all available methods to import documents into Qargo. ![Document import paths overview](/docs/static/document_import_overview.svg) ### Document import methods Ther'
  name: Qargo Use case / Document import API
  phrasing_intents:
  - id: document-import-webhook
    intent: Import a document into an order
    question: How do I attach a scanned invoice to an existing order?
  phrasing_ops: 1
  slug: qargo-use-case-document-import-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required api role: not applicable Purpose: This interface allows an external party to send e-invoices in a structured format. A [webhook](/docs/use-case-e-invoicing/e-invoicing-webhook) can be used to'
  name: Qargo Use case / E-invoicing API
  phrasing_intents:
  - id: e-invoicing-webhook
    intent: Receive an e-invoice as a webhook
    question: How do I receive an e-invoice from my supplier over a webhook?
  phrasing_ops: 1
  slug: qargo-use-case-e-invoicing-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required api role: not applicable (push/push) Purpose: This interface allows an external party to integrate with driver apps and on board computer systems. The fleet dispatch uses a push/push model: Q'
  name: Qargo Use case / Fleet dispatch API
  phrasing_intents:
  - id: fleet-document-upload-webhook
    intent: Upload a document to a fleet stop
    question: How do I upload a CMR or POD to a fleet stop from my app?
  - id: fleet-status-update-webhook
    intent: Update fleet stop status and ETA
    question: How do I send an ETA update for a fleet stop from my app?
  - id: fleet-dispatch-payload
    intent: Send a fleet dispatch via external endpoint
    question: How do I dispatch a fleet route to an external endpoint?
  phrasing_ops: 3
  slug: qargo-use-case-fleet-dispatch-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Note: this is currently only a specification meant as a preview. Implementation is still pending.'
  name: Qargo Use case / Intermodal [partner] API
  phrasing_intents:
  - id: intermodal-booking-status-webhook
    intent: Receive intermodal booking status updates
    question: How does the intermodal booking system notify us of status changes?
  - id: Intermodal_booking_payloadhttps____intermodal_booking_receiving_payload__post
    intent: Send intermodal bookings to the external system
    question: How do I send intermodal bookings to the external booking system?
  phrasing_ops: 2
  slug: qargo-use-case-intermodal-partner-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required api role: not applicable (push/push) Purpose: This interface allows an external party to integrate with warehouse management systems and location booking platforms. The location booking uses '
  name: Qargo Use case / Location booking API
  phrasing_intents:
  - id: location-booking-update-webhook
    intent: Receive location booking updates from external systems
    question: How do I get external systems to send location booking updates to Qargo?
  - id: location-dispatch-payload
    intent: Send a location booking dispatch
    question: How do I push a location booking dispatch to a receiving endpoint?
  phrasing_ops: 2
  slug: qargo-use-case-location-booking-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required api role: `API_ORDER` All endpoints related to order creation and status retrieval/subscription. ### Getting started See [this section](/docs/section/transport-order-creation-and-status) to g'
  name: Qargo Use case / Order API
  phrasing_intents:
  - id: order-import-webhook
    intent: Create, update or cancel transport orders
    question: How do I push a new transport order from my system into Qargo?
  - id: partial-order-update
    intent: Partially update existing transport orders
    question: Can I change just the consignee on an order I already sent?
  phrasing_ops: 2
  slug: qargo-use-case-order-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required api role: not applicable (push/push) Purpose: This interface allows an external party to integrate with 3rd party transport management systems for subcontracting. The subcontractor dispatch u'
  name: Qargo Use case / Subcontractor dispatch API
  phrasing_intents:
  - id: subcontractor-document-upload-webhook
    intent: Upload a subcontractor document to a stop
    question: How do I upload a CMR or POD to a subcontracted stop?
  - id: subcontractor-status-update-webhook
    intent: Update subcontractor stop status and ETA
    question: How do I send a subcontractor's ETA and status for a stop?
  - id: subcontractor-dispatch-payload
    intent: Dispatch a trip to a subcontractor endpoint
    question: How do I send a trip dispatch to an external subcontractor endpoint?
  phrasing_ops: 3
  slug: qargo-use-case-subcontractor-dispatch-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The Use case / Tracking API from Qargo — 1 operation(s) for use case / tracking.
  name: Qargo Use case / Tracking API
  phrasing_intents:
  - id: tracking-update
    intent: Receive tracking updates over a webhook
    question: How do I push tracking updates to the tracking update webhook?
  phrasing_ops: 1
  slug: qargo-use-case-tracking-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required api role: `API_TRIP` Purpose: This interface allows an external system (e.g. a route optimisation tool) to send fully planned trips into Qargo. When a trip payload arrives, Qargo creates or u'
  name: Qargo Use case / Trip import API
  phrasing_intents:
  - id: trip-import-webhook
    intent: Import a trip with stops and resources
    question: How do I plan stops and assign resources to a trip?
  phrasing_ops: 1
  slug: qargo-use-case-trip-import-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The Use case / Visibility API from Qargo — 2 operation(s) for use case / visibility.
  name: Qargo Use case / Visibility API
  phrasing_intents:
  - id: Accounting_visibility_eventhttps____accounting_visibility_event_receiving_payload__post
    intent: Receive accounting updates for orders and trips
    question: How do I get invoice and credit note status changes pushed to my accounting system?
  - id: operational_visibility_event_webhook_post
    intent: Receive operational updates for orders and trips
    question: How do I get order and trip status changes pushed to my system?
  phrasing_ops: 2
  slug: qargo-use-case-visibility-api
artifact_total: 57
asyncapis:
- description: ''
  name: Qargo Webhooks
  slug: qargo-webhooks
collections:
- collection_type: open
  name: Qargo TMS API / Accounting API
  slug: open-qargo-api-accounting-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Authentication API
  slug: open-qargo-api-authentication-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Company API
  slug: open-qargo-api-company-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Document API
  slug: open-qargo-api-document-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Order API
  slug: open-qargo-api-order-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Resource API
  slug: open-qargo-api-resource-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Task API
  slug: open-qargo-api-task-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Trip API
  slug: open-qargo-api-trip-api
- collection_type: open
  name: Qargo TMS API / Accounting System API
  slug: open-qargo-system-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Accounting API
  slug: open-qargo-use-case-accounting-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Customer portal API
  slug: open-qargo-use-case-customer-portal-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Document import API
  slug: open-qargo-use-case-document-import-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / E-invoicing API
  slug: open-qargo-use-case-e-invoicing-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Fleet dispatch API
  slug: open-qargo-use-case-fleet-dispatch-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Intermodal [partner] API
  slug: open-qargo-use-case-intermodal-partner-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Location booking API
  slug: open-qargo-use-case-location-booking-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Master data sync API
  slug: open-qargo-use-case-master-data-sync-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Order API
  slug: open-qargo-use-case-order-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Subcontractor dispatch API
  slug: open-qargo-use-case-subcontractor-dispatch-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Tracking API
  slug: open-qargo-use-case-tracking-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Trip import API
  slug: open-qargo-use-case-trip-import-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Visibility API
  slug: open-qargo-use-case-visibility-api
- collection_type: open
  name: Qargo TMS API / Accounting Webhooks / Inbound API
  slug: open-qargo-webhooks-inbound-api
- collection_type: open
  name: Qargo TMS API / Accounting Webhooks / Outbound API
  slug: open-qargo-webhooks-outbound-api
common:
- group: commercial
  href: https://artifacts.apis.io/qargo/plans/qargo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qargo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/qargo/capabilities/qargo-capability-edges.yml
  title: Qargo Business Capability Map
  type: CapabilityMap
  url: capabilities/qargo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/qargo/overlays/qargo-tms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qargo-tms-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.qargo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.qargo.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.qargo.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.qargo.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.qargo.com/docs/section/authentication/the-api-call-to-request-tokens
- group: auth
  href: https://artifacts.apis.io/qargo/authentication/qargo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qargo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qargo/authentication/qargo-authentication.yml
  title: ''
  type: OAuthScopes
  url: authentication/qargo-authentication.yml
- group: design
  href: https://artifacts.apis.io/qargo/conventions/qargo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qargo-conventions.yml
- group: design
  href: https://artifacts.apis.io/qargo/errors/qargo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qargo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qargo/lifecycle/qargo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qargo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/qargo/lifecycle/qargo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/qargo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/qargo/changelog/qargo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qargo-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://api-docs.qargo.com/docs/section/changelog
- group: agent
  href: https://artifacts.apis.io/qargo/mcp/qargo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qargo-mcp.yml
- group: design
  href: https://artifacts.apis.io/qargo/asyncapi/qargo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qargo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/qargo/agentic-access/qargo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qargo-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/qargo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qargo/data-model/qargo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qargo-data-model.yml
- group: design
  href: https://artifacts.apis.io/qargo/conformance/qargo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qargo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/qargo/security/qargo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qargo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/qargo/well-known/qargo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qargo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/qargo/llms/qargo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qargo-llms.txt
- group: build
  href: https://artifacts.apis.io/qargo/postman/qargo-postman.json
  title: ''
  type: Postman
  url: postman/qargo-postman.json
- group: operate
  title: ''
  type: Support
  url: https://help.qargo.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.qargo.com/resources/news-and-blogs/
- group: start
  title: ''
  type: Login
  url: https://app.qargo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qargo.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qargo.com/privacy-notice/
- group: other
  href: https://artifacts.apis.io/qargo/privacy/qargo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qargo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qargo/eligibility/qargo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qargo-eligibility.yml
created: '2026-07-17'
description: Qargo is an intelligent transport management platform (TMS) for road carriers, freight forwarders and 3PLs, using AI to automate operational and administrative work across planning, execution, tracking and accounting. Qargo publishes a public Qargo TMS API (OpenAPI 3.1, v1.2.0, base https://api.qargo.com) exposing tenant-level integration and operational endpoints for orders, trips, companies, resources, documents, tasks and accounting, plus inbound and outbound webhooks and separate Subcontractor and Customer APIs. Service-to-service authentication uses OAuth2 client-credentials (JWT); webhooks use HTTP Basic. Qargo is a Balderton Capital portfolio company.
finops:
- has_sources: true
  method: derived
  name: Qargo Finops
  primary_unit: ''
  service_category: ''
  slug: qargo-finops
  template: true
image: https://app.qargo.com/assets/Qargo_Icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at api-docs.qargo.com over HTTP; 6 tools listed.
  name: Qargo API documentation
  slug: qargo-api-documentation
modified: '2026-07-20'
name: Qargo
nav: Providers
network: true
overview: 'Qargo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including API / Accounting API, API / Authentication API, API / Company API, and 19 more. Tagged areas include Company, Transport Management, Logistics, Supply Chain, and Freight.


  The Qargo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Qargo''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 26 more developer resources.'
plans:
- name: Qargo Plans Pricing
  plan_count: 1
  slug: qargo-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Qargo API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 13
  slug: qargo-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.62
  coverage:
    artifact_dirs: 34
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 64.1
    developer_ergonomics: 58.7
    discoverability: 71.7
    operational_transparency: 28.6
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qargo/qargo-2026-08-17T081412.png
security:
- kind: authentication
  name: Qargo Authentication
  slug: qargo-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Qargo Domain Security
  slug: qargo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Create and reconcile a Qargo sales invoice
  slug: qargo-create-sales-invoice
  url: https://artifacts.apis.io/qargo/skills/qargo-create-sales-invoice.md
- name: Import an order into Qargo and track its status
  slug: qargo-import-order
  url: https://artifacts.apis.io/qargo/skills/qargo-import-order.md
- name: Sync master data (companies and resources) into Qargo
  slug: qargo-sync-master-data
  url: https://artifacts.apis.io/qargo/skills/qargo-sync-master-data.md
slug: qargo
tags:
- Company
- Transport Management
- Logistics
- Supply Chain
- Freight
- TMS
- Accounting
- Webhook
website: https://www.qargo.com/
---
