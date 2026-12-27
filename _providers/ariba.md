---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  - '{''url'': ''https://www.ariba.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.sap.com/products/spend-management.html?src=ariba — a different registrable domain (ariba.com -> sap.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Ariba Agentic Access
  operation_count: 19
  slug: ariba-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 6
apis:
- description: Provides synchronous and asynchronous access to operational procurement data including requisitions, purchase orders, receipts, and invoices for reporting and analytics purposes.
  name: Operational Reporting API for Procurement
  slug: operational-reporting-api-for-procurement
- description: Enables extraction of operational sourcing data including sourcing projects, events, bids, and awards for reporting and business intelligence.
  name: Operational Reporting API for Strategic Sourcing
  slug: operational-reporting-api-for-strategic-sourcing
- description: Enables client applications to extract reportable data from reporting facts and dimensions for strategic procurement and operational procurement analytics.
  name: Analytical Reporting API for Strategic and Operational Procurement
  slug: analytical-reporting-api-for-strategic-and-operational-procurement
- description: Retrieves supplier data from SAP Ariba Supplier Lifecycle and Performance including supplier names, addresses, registration, qualification, preferred statuses, and questionnaire details with paginatio
  name: Supplier Data API with Pagination
  slug: supplier-data-api-with-pagination
- description: Provides access to supplier data from SAP Ariba Supplier Lifecycle and Performance or SAP Ariba Supplier Information and Performance Management solutions.
  name: Supplier Data API
  slug: supplier-data-api
- description: Extracts supplier information and data for integration with external systems and reporting tools.
  name: Supplier Data Extraction API
  slug: supplier-data-extraction-api
- description: Provides access to detailed supplier information including company profiles, certifications, and classifications.
  name: Supplier Information API
  slug: supplier-information-api
- description: Enables programmatic invitation of suppliers to register and participate on the SAP Ariba platform.
  name: Supplier Invite API
  slug: supplier-invite-api
- description: Manages supplier profile information on the Ariba Network including company details, capabilities, and certifications.
  name: Ariba Network Supplier Profile API
  slug: ariba-network-supplier-profile-api
- description: Enables creation and modification of procurement contract workspaces and their header information, as well as creation and retrieval of contract terms and contract requests.
  name: Contract Workspace Management APIs
  slug: contract-workspace-management-apis
- description: Retrieves contract workspace data and metadata for reporting and integration purposes.
  name: Contract Workspace Retrieval API
  slug: contract-workspace-retrieval-api
- description: Manages contract terms including creation, modification, and retrieval of contract term details within contract workspaces.
  name: Contract Terms Management API
  slug: contract-terms-management-api
- description: Provides access to contract compliance data to monitor and ensure adherence to contract terms and conditions.
  name: Contract Compliance API
  slug: contract-compliance-api
- description: Retrieves information about invoice and requisition changes and pending approvables in SAP Ariba for workflow automation.
  name: Document Approval API
  slug: document-approval-api
- description: Manages purchase order documents on the Ariba Network for buyers and suppliers including creation, retrieval, and status tracking.
  name: Ariba Network Purchase Orders API
  slug: ariba-network-purchase-orders-api
- description: Enables suppliers to manage and respond to purchase orders received through the Ariba Network.
  name: Purchase Orders Supplier API
  slug: purchase-orders-supplier-api
- description: Allows buyers to create and manage purchase order change requests on the Ariba Network.
  name: Order Change Requests API for Buyers
  slug: order-change-requests-api-for-buyers
- description: Allows suppliers to create and manage purchase order change requests on the Ariba Network.
  name: Order Change Requests API for Suppliers
  slug: order-change-requests-api-for-suppliers
- description: Extracts invoice header data from the Ariba Network for reporting, reconciliation, and integration with financial systems.
  name: Ariba Network Invoice Header Data Extraction API
  slug: ariba-network-invoice-header-data-extraction-api
- description: Enables buyers to retrieve and manage advance ship notices (ASNs) received from suppliers on the Ariba Network.
  name: Ship Notice API for Buyers
  slug: ship-notice-api-for-buyers
- description: Enables suppliers to create and manage advance ship notices (ASNs) for orders on the Ariba Network.
  name: Ship Notice API for Suppliers
  slug: ship-notice-api-for-suppliers
- description: Manages sourcing projects including creation, configuration, and lifecycle management of sourcing events.
  name: Sourcing Project Management API
  slug: sourcing-project-management-api
- description: Enables submission of surrogate bids on behalf of suppliers in sourcing events.
  name: Surrogate Bid API
  slug: surrogate-bid-api
- description: Publishes RFx events from SAP Ariba to external marketplaces for broader supplier participation.
  name: Discovery RFx Publication TO External Marketplace API
  slug: discovery-rfx-publication-to-external-marketplace-api
- description: Publishes RFx events from an external marketplace into SAP Ariba Discovery for sourcing activities.
  name: Discovery RFx Publication FROM External Marketplace API
  slug: discovery-rfx-publication-from-external-marketplace-api
- description: Integrates external approval workflows with SAP Ariba sourcing and supplier management processes.
  name: External Approval API for Sourcing and Supplier Management
  slug: external-approval-api-for-sourcing-and-supplier-management
- description: Enriches processes and documents including purchase orders, invoices, ASNs, order confirmations, and receipts in Ariba Network with external data.
  name: Flow Extension API
  slug: flow-extension-api
- description: Manages catalog content including creation, updates, and maintenance of product and service catalogs.
  name: SAP Ariba Catalog Content API
  slug: sap-ariba-catalog-content-api
- description: Enables connectivity to external catalog systems for punchout and roundtrip catalog integration.
  name: Catalog Connectivity Service API
  slug: catalog-connectivity-service-api
- description: Provides access to internal catalog shopping functionality for procurement users to browse and select items.
  name: Internal Catalogs Shop API
  slug: internal-catalogs-shop-api
- description: Provides access to public catalog shopping functionality for browsing and selecting items from public supplier catalogs.
  name: Public Catalogs Shop API
  slug: public-catalogs-shop-api
- description: Manages catalogs on the Ariba Network including catalog subscriptions, publishing, and lifecycle management.
  name: Network Catalog Management API
  slug: network-catalog-management-api
- description: Looks up content data and references within SAP Ariba for integration and validation purposes.
  name: Content Lookup API
  slug: content-lookup-api
- description: Enables programmatic creation of procurement workspaces for managing procurement projects and activities.
  name: Create Procurement Workspace API
  slug: create-procurement-workspace-api
- description: Manages dynamic lookup tables used for validation, mapping, and custom data references in procurement workflows.
  name: Dynamic Lookup Table API
  slug: dynamic-lookup-table-api
- description: Provides access to supplier risk exposure data including risk scores, assessments, and risk indicators.
  name: Risk Exposure API
  slug: risk-exposure-api
- description: Retrieves risk category information used to classify and assess supplier risk exposure levels.
  name: Risk Category Information API for Supplier Risk Exposure
  slug: risk-category-information-api-for-supplier-risk-exposure
- description: Manages supplier risk engagement processes including risk assessments and mitigation activities.
  name: Supplier Risk Engagements API
  slug: supplier-risk-engagements-api
- description: Imports external risk assessment responses into SAP Ariba for supplier risk engagement evaluations.
  name: Engagement Risk Assessment External Response Import API
  slug: engagement-risk-assessment-external-response-import-api
- description: Integrates finding and event collaboration data for supplier risk management across systems.
  name: Finding and Event Collaboration Integration API for Supplier Risk
  slug: finding-and-event-collaboration-integration-api-for-supplier-risk
- description: Extracts pricing data for product sourcing including price benchmarks and market pricing information.
  name: Pricing API for Product Sourcing Price Information
  slug: pricing-api-for-product-sourcing-price-information
- description: Provides audit trail search capabilities for tracking changes and actions across SAP Ariba processes.
  name: Audit Search API
  slug: audit-search-api
- description: Retrieves master data used in operational procurement processes including commodity codes, units of measure, and accounting information.
  name: Master Data Retrieval API for Procurement
  slug: master-data-retrieval-api-for-procurement
- description: Retrieves master data used in strategic sourcing processes including commodity codes, regions, and organizational structures.
  name: Master Data Retrieval API for Sourcing
  slug: master-data-retrieval-api-for-sourcing
- description: Monitors the status of master data integration jobs for operational procurement data synchronization.
  name: Master Data Integration Job Status API for Operational Procurement
  slug: master-data-integration-job-status-api-for-operational-procurement
- description: Enables buyers to manage proof of service documents for service-based procurement and receipt confirmations.
  name: Proof of Service API for Buyers
  slug: proof-of-service-api-for-buyers
- description: Enables suppliers to submit and manage proof of service documents for service delivery confirmation.
  name: Proof of Service API for Suppliers
  slug: proof-of-service-api-for-suppliers
- description: Manages asset-related data within SAP Ariba for tracking and maintaining procurement-related assets.
  name: Asset Management API
  slug: asset-management-api
- description: Imports bill of materials data into SAP Ariba for use in sourcing projects and procurement activities.
  name: Bill of Materials Import API
  slug: bill-of-materials-import-api
- description: Manages material classifications and bill of materials tags for organizing and categorizing procurement items.
  name: Materials and BOM Tag Management API
  slug: materials-and-bom-tag-management-api
- description: Imports item volume data into SAP Ariba for sourcing analysis and demand aggregation.
  name: Item Volume Import API
  slug: item-volume-import-api
- description: Manages product category hierarchies used for organizing and classifying procurement items and spend categories.
  name: Product Hierarchy Management API
  slug: product-hierarchy-management-api
- description: Manages user qualifications and permissions within SAP Ariba for access control and role management.
  name: User Qualification API
  slug: user-qualification-api
- description: Enables creation and management of custom forms for extending procurement and sourcing processes with additional data capture.
  name: SAP Ariba Custom Forms API
  slug: sap-ariba-custom-forms-api
- description: Implements the System for Cross-domain Identity Management standard for user provisioning and identity management in SAP Ariba.
  name: SAP Ariba SCIM API
  slug: sap-ariba-scim-api
- description: Manages events and event-driven processes within SAP Ariba for tracking procurement and sourcing activities.
  name: Event Management API
  slug: event-management-api
- description: Queries integration event data for monitoring and troubleshooting procurement integration processes.
  name: Integration Event Monitoring Query API for Procurement
  slug: integration-event-monitoring-query-api-for-procurement
- description: Monitors integration processes and data flows for procurement operations between SAP Ariba and connected systems.
  name: Integration Monitoring API for Procurement
  slug: integration-monitoring-api-for-procurement
- description: Monitors integration processes and data flows for strategic sourcing operations between SAP Ariba and connected systems.
  name: Integration Monitoring API for Strategic Sourcing
  slug: integration-monitoring-api-for-strategic-sourcing
- description: Monitors transaction processing status and details across SAP Ariba procurement and sourcing workflows.
  name: Transaction Monitoring API
  slug: transaction-monitoring-api
- description: Manages asynchronous API request jobs including submission, status tracking, and result retrieval for long-running operations.
  name: Asynchronous Requests Management API
  slug: asynchronous-requests-management-api
- description: Reviews and retrieves configuration parameters for SAP Ariba solutions to support administration and integration.
  name: Configuration Parameter Review API
  slug: configuration-parameter-review-api
- description: Monitors data replication status across multi-ERP configurations connected to SAP Ariba.
  name: Data Replication Status for Multi-ERP Configurations
  slug: data-replication-status-for-multi-erp-configurations
- description: Manages trading partner profile certifications on the Ariba Network for partner validation and compliance.
  name: Trading Partner Profile Certification API
  slug: trading-partner-profile-certification-api
- description: Extracts cost breakdown and cost analysis data from sourcing events and projects for spend visibility.
  name: Cost Breakdown Data Extraction API
  slug: cost-breakdown-data-extraction-api
- description: Exports non-disclosure agreement data from SAP Ariba for compliance tracking and legal management.
  name: NDA Data Export API
  slug: nda-data-export-api
- description: Exports public procurement notices for publishing tender opportunities to external portals and regulatory systems.
  name: Public Procurement Notices Export API
  slug: public-procurement-notices-export-api
- description: Manages functional documents within the SAP Ariba Guided Buying experience for streamlined procurement.
  name: Guided Buying Functional Documents API
  slug: guided-buying-functional-documents-api
- description: Enables buyers to manage planning collaboration processes including demand forecasts and supply plans with trading partners.
  name: Planning Collaboration Buyer API
  slug: planning-collaboration-buyer-api
- description: Enables suppliers to participate in planning collaboration processes including responding to demand forecasts and sharing supply commitments.
  name: Planning Collaboration Supplier API
  slug: planning-collaboration-supplier-api
- description: Manages project documents within SAP Ariba sourcing and procurement projects including upload, retrieval, and version control.
  name: Project Document Management API
  slug: project-document-management-api
- description: Manages electronic tendering notices for public sector and regulated procurement processes.
  name: ETendering Notice Management API
  slug: etendering-notice-management-api
- description: Provides content delivery and management for SAP Build Work Zone integration with SAP Ariba sourcing capabilities.
  name: SAP Build Work Zone CDM Content API for Sourcing
  slug: sap-build-work-zone-cdm-content-api-for-sourcing
- description: Provides content delivery and management for SAP Build Work Zone integration with SAP Ariba procurement capabilities.
  name: SAP Build Work Zone CDM Content API for Procurement
  slug: sap-build-work-zone-cdm-content-api-for-procurement
- description: Allows buyers to create, manage, and track purchase orders across the SAP Ariba Network.
  name: Ariba Network Purchase Orders Buyer API
  slug: network-purchase-orders-buyer
- description: Enables suppliers to retrieve purchase order and line item information from buyers on the SAP Business Network.
  name: Ariba Network Purchase Orders Supplier API
  slug: network-purchase-orders-supplier
- description: Provides risk classification and category details for supplier risk exposure analysis.
  name: Ariba Risk Category Information API
  slug: risk-category-information
- description: Enables applications to manage catalog content and get faceted catalog data based on specific attributes.
  name: Ariba Catalog Content API
  slug: catalog-content
- description: Extracts and manages pricing data for product sourcing price information.
  name: Ariba Pricing API for Product Sourcing
  slug: pricing-for-product-sourcing
- description: Implements System for Cross-domain Identity Management for user provisioning and management.
  name: Ariba SCIM API
  slug: scim
- description: Creates and manages custom form definitions for procurement and sourcing workflows.
  name: Ariba Custom Forms API
  slug: custom-forms
- description: Monitors data replication status across multi-ERP configurations.
  name: Ariba Data Replication Status API
  slug: data-replication-status
- description: Tracks master data synchronization job status for operational procurement.
  name: Ariba Master Data Integration Job Status API
  slug: master-data-integration-job-status
- baseURL: https://openapi.ariba.com/api/approval
  baseurl_source: declared
  description: Process and manage invoices including creation, approval workflows, status tracking, and payment reconciliation.
  name: Ariba Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have been received from a supplier?
  - id: createInvoice
    intent: Create an invoice
    question: How do I submit an invoice from a supplier to Ariba?
  - id: getInvoice
    intent: Get an invoice
    question: What are the line items and tax details on a specific invoice?
  - id: approveInvoice
    intent: Approve an invoice for payment
    question: How do I approve an invoice so it can be paid?
  - id: rejectInvoice
    intent: Reject an invoice
    question: How do I return an invoice to a supplier with a reason?
  phrasing_ops: 5
  slug: ariba-invoices-api
- baseURL: https://openapi.ariba.com/api/approval
  baseurl_source: declared
  description: Manage individual line items within purchase orders including quantities, pricing, delivery schedules, and accounting assignments.
  name: Ariba Purchase Order Line Items API
  phrasing_intents:
  - id: listPurchaseOrderLineItems
    intent: List a purchase order's line items
    question: What line items are on a purchase order?
  - id: getPurchaseOrderLineItem
    intent: Get one line item on a purchase order
    question: How do I look up a single line item on a purchase order?
  phrasing_ops: 2
  slug: ariba-purchase-order-line-items-api
- baseURL: https://openapi.ariba.com/api/approval
  baseurl_source: declared
  description: Create, retrieve, update, and manage purchase orders across the SAP Ariba Network. Supports standard and service purchase orders including new, change, cancel, and close operations.
  name: Ariba Purchase Orders API
  phrasing_intents:
  - id: listPurchaseOrders
    intent: List purchase orders
    question: Which purchase orders have been sent to a supplier?
  - id: createPurchaseOrder
    intent: Create a purchase order
    question: How do I create a purchase order for a supplier?
  - id: getPurchaseOrder
    intent: Get a purchase order
    question: What are the line items and shipping address on a purchase order?
  - id: updatePurchaseOrder
    intent: Change a purchase order
    question: How do I change the quantity or price on an existing purchase order?
  - id: cancelPurchaseOrder
    intent: Cancel a purchase order
    question: Can I cancel a purchase order that has already been confirmed?
  phrasing_ops: 5
  slug: ariba-purchase-orders-api
- baseURL: https://openapi.ariba.com/api/approval
  baseurl_source: declared
  description: Record goods receipts and service confirmations against purchase orders to support three-way matching.
  name: Ariba Receipts API
  phrasing_intents:
  - id: listReceipts
    intent: List receipts for a purchase order
    question: Which goods receipts or service confirmations have been recorded against a purchase order?
  - id: createReceipt
    intent: Record a goods receipt or service confirmation
    question: How do I record that I received the goods on a purchase order?
  phrasing_ops: 2
  slug: ariba-receipts-api
- baseURL: https://openapi.ariba.com/api/approval
  baseurl_source: declared
  description: Create and manage purchase requisitions that initiate the procurement process and flow into purchase orders upon approval.
  name: Ariba Requisitions API
  phrasing_intents:
  - id: listRequisitions
    intent: List purchase requisitions
    question: Which purchase requisitions have I created?
  - id: createRequisition
    intent: Create a purchase requisition
    question: How do I start a new purchase requisition?
  - id: getRequisition
    intent: Get a requisition
    question: What is the approval status of a requisition?
  phrasing_ops: 3
  slug: ariba-requisitions-api
- baseURL: https://openapi.ariba.com/api/approval
  baseurl_source: declared
  description: Access and manage supplier profiles, onboarding, qualifications, performance, and risk assessments on the SAP Ariba Network.
  name: Ariba Suppliers API
  phrasing_intents:
  - id: listSuppliers
    intent: List suppliers on the Ariba Network
    question: Which suppliers are qualified to sell a given commodity code?
  - id: getSupplier
    intent: Get a supplier profile
    question: What certifications and addresses are on file for a supplier?
  phrasing_ops: 2
  slug: ariba-suppliers-api
artifact_total: 102
asyncapis:
- description: ''
  name: Ariba Event Surface
  slug: ariba-event-surface
common:
- group: agent
  href: https://artifacts.apis.io/ariba/agentic-access/ariba-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ariba-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ariba/rules/ariba-rules.yml
  title: ''
  type: Spectral
  url: rules/ariba-rules.yml
- group: design
  href: https://artifacts.apis.io/ariba/json-ld/ariba-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ariba-context.jsonld
- group: design
  href: https://artifacts.apis.io/ariba/vocabulary/ariba-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ariba-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ariba/errors/ariba-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ariba-problem-types.yml
- group: other
  href: https://artifacts.apis.io/ariba/overlays/ariba-invoices-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ariba-invoices-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ariba/hosts/ariba-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ariba-hosts.yml
- group: other
  href: https://artifacts.apis.io/ariba/vendors/ariba-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ariba-vendors.yml
- group: build
  href: https://artifacts.apis.io/ariba/packages/ariba-packages.yml
  title: ''
  type: SDKs
  url: packages/ariba-packages.yml
- group: commercial
  href: https://artifacts.apis.io/ariba/finops/ariba-finops.yml
  title: ''
  type: FinOps
  url: finops/ariba-finops.yml
- group: other
  href: https://artifacts.apis.io/ariba/capabilities/ariba-capability-edges.yml
  title: Ariba Business Capability Map
  type: CapabilityMap
  url: capabilities/ariba-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.ariba.com/
- group: auth
  href: https://artifacts.apis.io/ariba/security/ariba-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ariba-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ariba/security/ariba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ariba-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ariba
- group: other
  title: ''
  type: SAP Business Accelerator Hub
  url: https://api.sap.com/products/SAPAriba
- group: build
  title: ''
  type: SAP Ariba Open APIs Package
  url: https://api.sap.com/package/SAPAribaOpenAPIs/overview
- group: other
  title: ''
  type: SAP Ariba REST APIs
  url: https://api.sap.com/package/SAPAribaOpenAPIs/rest
- group: docs
  title: ''
  type: SAP Ariba API Documentation
  url: https://api.sap.com/package/SAPAribaOpenAPIs/documents
- group: start
  title: ''
  type: SAP Help Portal - API Reference
  url: https://help.sap.com/docs/ariba-apis
- group: start
  title: ''
  type: Developer Portal Help
  url: https://help.sap.com/docs/ariba-apis/help-for-sap-ariba-developer-portal/help-for-sap-ariba-developer-portal
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/ariba-apis/help-for-sap-ariba-developer-portal/sap-ariba-developer-portal-quick-start-guide-for-developers
- group: other
  title: ''
  type: SAP Ariba Web Services (SOAP)
  url: https://api.sap.com/package/SAPAribaWebServices
- group: operate
  title: ''
  type: SAP Community
  url: https://community.sap.com/t5/c-khhcw49343/SAP+Ariba+Procurement/pd-p/73554900100700001921
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/SAP-samples/ariba-extensibility-samples
- group: company
  title: ''
  type: Blog
  url: https://community.sap.com/t5/spend-management-blog-posts-by-sap/sap-ariba-api-faq-and-best-practice-on-developer-portal-and-gateway/ba-p/13512565
- group: other
  title: ''
  type: Central Invoice Management
  url: https://api.sap.com/package/CentralInvoiceManagement
- group: build
  title: ''
  type: Contracts Integration
  url: https://api.sap.com/package/SAPAribaContractsIntegration
- group: commercial
  title: ''
  type: Procurement Planning
  url: https://api.sap.com/package/ProcurementPlanning/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ariba.com/api/home
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/ariba-apis
- group: docs
  title: ''
  type: APIReference
  url: https://api.sap.com/package/SAPAribaOpenAPIs/overview
- group: operate
  title: ''
  type: Support
  url: https://help.ariba.com/
- group: start
  title: ''
  type: SignUp
  url: https://developer.ariba.com/api/registration
- group: start
  title: ''
  type: Login
  url: https://developer.ariba.com/api/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.ariba.com/api/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.ariba.com/api/privacystatement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP-samples
- group: agent
  href: https://artifacts.apis.io/ariba/well-known/ariba-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ariba-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ariba/well-known/ariba-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ariba-security.txt
- group: auth
  href: https://artifacts.apis.io/ariba/security/ariba-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ariba-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/ariba/packages/ariba-packages.yml
  title: ''
  type: Packages
  url: packages/ariba-packages.yml
- group: design
  href: https://artifacts.apis.io/ariba/conformance/ariba-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ariba-conformance.yml
- group: design
  href: https://artifacts.apis.io/ariba/errors/ariba-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ariba-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ariba/lifecycle/ariba-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ariba-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ariba/lifecycle/ariba-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ariba-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/ariba/authentication/ariba-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ariba-authentication.yml
- group: start
  href: https://artifacts.apis.io/ariba/sandbox/ariba-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ariba-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ariba/conventions/ariba-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ariba-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ariba/changelog/ariba-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ariba-changelog.yml
- group: design
  href: https://artifacts.apis.io/ariba/data-model/ariba-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ariba-data-model.yml
- group: design
  href: https://artifacts.apis.io/ariba/asyncapi/ariba-event-surface.yml
  title: ''
  type: Webhooks
  url: asyncapi/ariba-event-surface.yml
- group: commercial
  href: https://artifacts.apis.io/ariba/plans/ariba-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ariba-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ariba/rate-limits/ariba-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ariba-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/ariba/wsdl/ariba-soap-services.yml
  title: ''
  type: WebServiceCatalog
  url: wsdl/ariba-soap-services.yml
- group: other
  href: https://artifacts.apis.io/ariba/catalog/ariba-api-catalog.yml
  title: ''
  type: ProviderAPIInventory
  url: catalog/ariba-api-catalog.yml
- group: commercial
  href: https://artifacts.apis.io/ariba/terms/ariba-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ariba-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ariba/privacy/ariba-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ariba-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ariba/eligibility/ariba-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ariba-eligibility.yml
coverage:
  checked: '2026-11-25'
  detail: SAP Ariba's 114 REST APIs are listed anonymously on the SAP Business Accelerator Hub, but spec downloads redirect to SAP ID login and the openapi.ariba.com gateway (including /mcp) answers 403 without OAuth client credentials, an application key and a realm grant.
  evidence:
  - status: 403
    url: https://openapi.ariba.com/mcp
  - status: 403
    url: https://www.ariba.com/
  reason: auth-required
  state: gated
created: '2024-01-01'
description: 'SAP Ariba is the procurement and supply-chain collaboration business of SAP: strategic sourcing, contract management, procure-to-pay, supplier lifecycle and performance, supplier risk, catalog management, and the SAP Business Network that connects buyers and suppliers. Its API surface is one of the largest enterprise contract estates in the catalog - 114 REST APIs published in the SAP Business Accelerator Hub package SAPAribaOpenAPIs, plus 144 SOAP web services - all routed through the openapi.ariba.com gateway behind OAuth 2.0 client credentials, an application key, and a per-realm authorization grant. Ariba also authored cXML, the Commerce XML interchange standard the wider procurement market still runs on. The catalog metadata is anonymously readable; the specifications themselves are not - every OpenAPI download redirects to an SAP ID login.'
finops:
- has_sources: true
  method: derived
  name: Ariba Finops
  primary_unit: ''
  service_category: ''
  slug: ariba-finops
  template: true
image: http://www.sap.com/dam/application/shared/logos/sap_logo_rgb_onwhite_0300_0300.png.adapt.png/1656382976488.png
json_schemas:
- name: SAP Ariba Purchase Order
  property_count: 28
  slug: sap-ariba-purchase-order
jsonld:
- class_count: 33
  name: Ariba Context
  property_count: 124
  slug: ariba-context
- class_count: 0
  name: Sap Ariba Context
  property_count: 14
  slug: sap-ariba-context
layout: provider
modified: '2026-08-29'
name: Ariba
nav: Providers
network: true
overview: 'Ariba publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 89 APIs, including Invoices API, Purchase Order Line Items API, Purchase Orders API, and 86 more. Tagged areas include B2B, Catalog Management, Compliance, Contracts, and Enterprise.


  The Ariba catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 1 Spectral governance ruleset.


  Ariba''s developer surface includes getting-started guide, code examples, engineering blog, documentation, API reference, support, signup flow, and 52 more developer resources.'
plans:
- name: Ariba Plans Pricing
  plan_count: 0
  slug: ariba-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 11
  name: Ariba Rate Limits
  slug: ariba-rate-limits
rules:
- authorship: generated
  effective_rule_count: 121
  extends:
  - spectral:oas
  name: Ariba API Rules
  rule_count: 80
  severity_counts:
    error: 77
    hint: 0
    info: 1
    warn: 2
  slug: ariba-rules
scopes:
- name: Ariba Scopes
  scope_count: 0
  slug: ariba-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.96
  coverage:
    artifact_dirs: 43
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 35.6
    contract_quality: 75.5
    developer_ergonomics: 22.1
    discoverability: 80.4
    operational_transparency: 71.4
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ariba/ariba-2026-06-20T172425.png
security:
- kind: authentication
  name: Ariba Authentication
  slug: ariba-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Ariba Domain Security
  slug: ariba-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ariba Vulnerability Disclosure
  slug: ariba-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ariba
tags:
- B2B
- Catalog Management
- Compliance
- Contracts
- Enterprise
- Integration
- Invoicing
- Procurement
- Risk Management
- SAP
- Sourcing
- Spend Analysis
- Supplier Lifecycle
- Suppliers
- Supply Chain
website: https://www.ariba.com/
---
