---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The ANALYTICS API from Inspectorio — 2 operation(s) for analytics.
  name: Inspectorio ANALYTICS API
  phrasing_intents:
  - id: getApiV1AnalyticsFactoryRiskProfile
    intent: List factory risk profiles
    question: Which factories have the highest risk profile scores?
  - id: getApiV1AnalyticsFactoryRiskProfileByFactoryId
    intent: Get a factory's risk profile
    question: What is the risk profile score for one factory?
  phrasing_ops: 2
  slug: inspectorio-analytics-api
- baseURL: https://rise-integration.inspectorio.com
  baseurl_source: contract
  description: The ASSESSMENT-V1 API from Inspectorio — 2 operation(s) for assessment-v1.
  name: Inspectorio ASSESSMENT-V1 API
  phrasing_intents:
  - id: searchAssessmentsV1
    intent: Search assessments
    question: Which assessments are still in progress?
  - id: getAssessmentV1
    intent: Get an assessment
    question: What are the questions and answers in an assessment?
  phrasing_ops: 2
  slug: inspectorio-assessment-v1-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The ASSIGNMENT API from Inspectorio — 2 operation(s) for assignment.
  name: Inspectorio ASSIGNMENT API
  phrasing_intents:
  - id: getApiV1Assignments
    intent: List inspection assignments
    question: Which inspection assignments are assigned to a factory in a given country?
  - id: getApiV1AssignmentsByAssignmentId
    intent: Get an inspection assignment
    question: What are the details of one inspection assignment?
  phrasing_ops: 2
  slug: inspectorio-assignment-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The AUTH API from Inspectorio — 1 operation(s) for auth.
  name: Inspectorio AUTH API
  phrasing_intents:
  - id: postApiV1AuthLogin
    intent: Log in and get an access token
    question: How do I get an access token to call the Inspectorio API?
  phrasing_ops: 1
  slug: inspectorio-auth-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The BARCODE API from Inspectorio — 3 operation(s) for barcode.
  name: Inspectorio BARCODE API
  phrasing_intents:
  - id: postApiV1Barcode
    intent: Create a barcode
    question: How do I add a new barcode entry for a product?
  - id: postApiV1BarcodeRetrieve
    intent: Retrieve a barcode
    question: How do I look up a barcode by its custom ID?
  - id: postApiV1BarcodeDelete
    intent: Delete a barcode
    question: How do I remove a barcode from an item?
  phrasing_ops: 3
  slug: inspectorio-barcode-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The BOOKING API from Inspectorio — 2 operation(s) for booking.
  name: Inspectorio BOOKING API
  phrasing_intents:
  - id: getApiV1Bookings
    intent: List quality bookings
    question: Which quality inspections are booked to a given organization?
  - id: getApiV1BookingsByBookingId
    intent: Get a quality booking
    question: What are the details of one quality inspection booking?
  phrasing_ops: 2
  slug: inspectorio-booking-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The BRAND API from Inspectorio — 2 operation(s) for brand.
  name: Inspectorio BRAND API
  phrasing_intents:
  - id: getApiV1Brands
    intent: List brands
    question: Which brands are set up in my quality risk management account?
  - id: postApiV1Brands
    intent: Create a brand
    question: How do I add a new brand to my account?
  - id: deleteApiV1BrandsByBrandId
    intent: Delete a brand
    question: How do I remove a brand from my account?
  - id: getApiV1BrandsByBrandId
    intent: Get a brand
    question: What details are stored for one brand?
  - id: putApiV1BrandsByBrandId
    intent: Update a brand
    question: Can I rename an existing brand?
  phrasing_ops: 5
  slug: inspectorio-brand-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The CAPA API from Inspectorio — 1 operation(s) for capa.
  name: Inspectorio CAPA API
  phrasing_intents:
  - id: getApiV1CapasByReportId
    intent: Get a CAPA for a report
    question: What corrective and preventive actions are on file for a report?
  phrasing_ops: 1
  slug: inspectorio-capa-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The CUSTOMER DATA API from Inspectorio — 7 operation(s) for customer data.
  name: Inspectorio CUSTOMER DATA API
  phrasing_intents:
  - id: upsertItems
    intent: Create or update products, items and materials
    question: How do I load my product, item or material master data into Inspectorio?
  - id: getSynchronization
    intent: Check data synchronization status
    question: Has my product data finished synchronizing with the data set?
  - id: createBom
    intent: Add a bill of materials (BOM) to a product
    question: How do I create a BOM for a product with its components and suppliers?
  - id: listBoms
    intent: List BOMs for a product
    question: What BOMs exist for a product?
  - id: updateBom
    intent: Update an existing BOM
    question: How do I change the components of a BOM that already exists?
  - id: getBomDetails
    intent: Get a BOM's details
    question: What components make up a particular BOM?
  - id: deleteBom
    intent: Delete a BOM
    question: How do I remove a BOM from a product?
  - id: listProductIntegration
    intent: List products, items or materials
    question: Which products, items or materials exist in my data set?
  phrasing_ops: 9
  slug: inspectorio-customer-data-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The Inspections API from Inspectorio — 2 operation(s) for inspections.
  name: Inspectorio Inspections API
  phrasing_intents:
  - id: listInspectionsV1
    intent: List inspections
    question: Which inspections does my organization own?
  - id: getInspectionV1
    intent: Get an inspection
    question: How do I look up one inspection by its UUID?
  phrasing_ops: 2
  slug: inspectorio-inspections-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The LAB TEST API from Inspectorio — 8 operation(s) for lab test.
  name: Inspectorio LAB TEST API
  phrasing_intents:
  - id: ListLabTest
    intent: List lab tests
    question: Which lab tests have been completed recently?
  - id: CreateLabTest
    intent: Create a lab test
    question: How do I create a lab test with test results already filled in?
  - id: CPSCEfiling
    intent: File lab test results with CPSC
    question: How do I submit lab test results to the CPSC Product Registry?
  - id: BulkActionLabTest
    intent: Start, reject, abort or comment on lab tests in bulk
    question: Can I start several lab tests at once?
  - id: GetLabTestPackageDetail
    intent: Get a lab test package
    question: What does one lab test package contain?
  - id: UpdateLabTestPackage
    intent: Update a lab test package
    question: Can I rename a lab test package?
  - id: GetLabTestPackageList
    intent: List lab test packages
    question: Which lab test packages are enabled?
  - id: CreateLabTestPackage
    intent: Create a lab test package
    question: How do I create a new lab test package?
  phrasing_ops: 14
  slug: inspectorio-lab-test-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The MASTER DATA API from Inspectorio — 2 operation(s) for master data.
  name: Inspectorio MASTER DATA API
  phrasing_intents:
  - id: CreateMasterData
    intent: Create a master data entry
    question: How do I add a new master data entry with raw JSON?
  - id: GetMasterDataByUUID
    intent: Get a master data entry
    question: How do I fetch a master data entry by its UUID?
  - id: DeleteMasterDataByUUID
    intent: Delete a master data entry
    question: How do I delete a master data entry by UUID?
  - id: UpdateMasterDataByUUID
    intent: Update a master data entry
    question: How do I replace the raw data in an existing master data entry?
  phrasing_ops: 4
  slug: inspectorio-master-data-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The MEASUREMENT CHART API from Inspectorio — 1 operation(s) for measurement chart.
  name: Inspectorio MEASUREMENT CHART API
  phrasing_intents:
  - id: getApiV1MeasurementChartsByStyleId
    intent: Get a style's measurement chart
    question: What measurements does a style chart contain?
  - id: postApiV1MeasurementChartsByStyleId
    intent: Create a style's measurement chart
    question: How do I create a measurement chart for a new style?
  - id: putApiV1MeasurementChartsByStyleId
    intent: Update a style's measurement chart
    question: How do I update the measurements on a style chart?
  phrasing_ops: 3
  slug: inspectorio-measurement-chart-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The METADATA API from Inspectorio — 2 operation(s) for metadata.
  name: Inspectorio METADATA API
  phrasing_intents:
  - id: getApiV1MetadataByNamespace
    intent: List metadata items in a namespace
    question: What metadata items are stored under a given namespace?
  - id: postApiV1MetadataByNamespace
    intent: Create metadata items in a namespace
    question: How do I store new metadata under a namespace?
  - id: deleteApiV1MetadataByNamespaceByUid
    intent: Delete a metadata item
    question: How do I remove a metadata item?
  - id: getApiV1MetadataByNamespaceByUid
    intent: Get a metadata item by UID
    question: How do I read one metadata item by its UID?
  - id: putApiV1MetadataByNamespaceByUid
    intent: Update a metadata item
    question: How do I change the values of an existing metadata item?
  phrasing_ops: 5
  slug: inspectorio-metadata-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The ORGANIZATION API from Inspectorio — 2 operation(s) for organization.
  name: Inspectorio ORGANIZATION API
  phrasing_intents:
  - id: getApiV1Organizations
    intent: List organizations
    question: Which organizations exist in my account?
  - id: postApiV1Organizations
    intent: Create an organization
    question: How do I add a new factory or supplier organization?
  - id: deleteApiV1OrganizationsByOrganizationId
    intent: Delete an organization
    question: How do I remove an organization I no longer use?
  - id: getApiV1OrganizationsByOrganizationId
    intent: Get an organization
    question: What type and address does a specific organization have?
  - id: putApiV1OrganizationsByOrganizationId
    intent: Update an organization
    question: Can I change the phone number of an existing organization?
  phrasing_ops: 5
  slug: inspectorio-organization-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The PRODUCT API from Inspectorio — 1 operation(s) for product.
  name: Inspectorio PRODUCT API
  phrasing_intents:
  - id: getApiV1Products
    intent: List products
    question: Which products are in my quality risk management system?
  phrasing_ops: 1
  slug: inspectorio-product-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The PURCHASE ORDER API from Inspectorio — 3 operation(s) for purchase order.
  name: Inspectorio PURCHASE ORDER API
  phrasing_intents:
  - id: getApiV1PurchaseOrders
    intent: List purchase orders
    question: Which purchase orders are scheduled for delivery between two dates?
  - id: postApiV1PurchaseOrders
    intent: Create a purchase order
    question: How do I import a new purchase order from my system?
  - id: deleteApiV1PurchaseOrdersByPoNumber
    intent: Delete a purchase order
    question: How do I remove a purchase order from Inspectorio?
  - id: getApiV1PurchaseOrdersByPoNumber
    intent: Get a purchase order
    question: What styles and delivery date are on a particular purchase order?
  - id: putApiV1PurchaseOrdersByPoNumber
    intent: Update a purchase order
    question: How do I change the delivery date on an existing purchase order?
  - id: postApiV1PurchaseOrdersByPoNumberActionsByAction
    intent: Update or delete a purchase order via action
    question: Can I update a PO by sending an action instead of a full PUT?
  phrasing_ops: 6
  slug: inspectorio-purchase-order-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The PURCHASE ORDER ASSOCIATION API from Inspectorio — 3 operation(s) for purchase order association.
  name: Inspectorio PURCHASE ORDER ASSOCIATION API
  phrasing_intents:
  - id: postApiV1PurchaseOrderAssociations
    intent: Link purchase orders together
    question: How do I link a child purchase order to a parent purchase order?
  - id: getApiV1PurchaseOrderAssociationsByPoNumber
    intent: List purchase order associations
    question: Which purchase orders are linked to a given PO?
  - id: deleteApiV1PurchaseOrderAssociationsByFromPoNumberByToPoNumber
    intent: Remove a purchase order association
    question: How do I unlink two purchase orders?
  phrasing_ops: 3
  slug: inspectorio-purchase-order-association-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The PURCHASE ORDER V3 API from Inspectorio — 4 operation(s) for purchase order v3.
  name: Inspectorio PURCHASE ORDER V3 API
  phrasing_intents:
  - id: listPurchaseOrdersV3
    intent: List purchase orders
    question: Which purchase orders were created or updated within a date range?
  - id: createPurchaseOrderV3
    intent: Create a purchase order
    question: How do I create a finished goods purchase order?
  - id: deletePurchaseOrderV3
    intent: Delete a purchase order
    question: How do I delete a purchase order?
  - id: getPurchaseOrderV3
    intent: Get a purchase order
    question: How do I look up one purchase order by its ID?
  - id: updatePurchaseOrderV3
    intent: Update a purchase order
    question: How do I change the items or quantities on a finished goods purchase order?
  - id: updatePurchaseOrderStatusV3
    intent: Set or clear a purchase order's status
    question: How do I cancel a purchase order by setting its status?
  - id: updatePackagingDetailsV3
    intent: Attach or detach items on a PO
    question: How do I add or remove items from a finished goods purchase order?
  phrasing_ops: 7
  slug: inspectorio-purchase-order-v3-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The REPORT API from Inspectorio — 3 operation(s) for report.
  name: Inspectorio REPORT API
  phrasing_intents:
  - id: getApiV1Reports
    intent: List inspection reports
    question: Which inspection reports were issued for a style?
  - id: getApiV1ReportsByReportId
    intent: Get an inspection report
    question: What are the details of one inspection report?
  - id: getStepExecution
    intent: Get an execution step in a report
    question: What happened in a specific step of an inspection report?
  phrasing_ops: 3
  slug: inspectorio-report-api
- baseURL: https://rise-integration.inspectorio.com
  baseurl_source: contract
  description: The REPORT-V2 API from Inspectorio — 3 operation(s) for report-v2.
  name: Inspectorio REPORT-V2 API
  phrasing_intents:
  - id: listReportsV2
    intent: List supplier assessment reports
    question: Which supplier assessments have CAPA open?
  - id: getReportV2
    intent: Get a supplier assessment report
    question: What are the details of one supplier assessment report?
  - id: getStepExecution
    intent: Get a step execution in a report
    question: What happened in one step of a supplier assessment?
  phrasing_ops: 3
  slug: inspectorio-report-v2-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The STORAGE API from Inspectorio — 1 operation(s) for storage.
  name: Inspectorio STORAGE API
  phrasing_intents:
  - id: postApiV1FileUploadSession
    intent: Start a file upload session
    question: How do I begin uploading a file for storage?
  phrasing_ops: 1
  slug: inspectorio-storage-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The TAXONOMY CATEGORY API from Inspectorio — 2 operation(s) for taxonomy category.
  name: Inspectorio TAXONOMY CATEGORY API
  phrasing_intents:
  - id: createCategory
    intent: Create or restore a category
    question: How do I add a new category to a taxonomy level?
  - id: listCategories
    intent: List categories at a taxonomy level
    question: What categories exist at a given product taxonomy level?
  - id: updateCategory
    intent: Rename or redescribe a category
    question: How do I rename an existing category?
  - id: deleteCategory
    intent: Soft-delete a category and its subtree
    question: How do I delete a category and all of its child categories?
  - id: getCategory
    intent: Get a category by custom ID
    question: How do I look up one category by its custom ID?
  phrasing_ops: 5
  slug: inspectorio-taxonomy-category-api
- baseURL: https://sight.inspectorio.com
  baseurl_source: declared
  description: The TIME AND ACTIONS API from Inspectorio — 4 operation(s) for time and actions.
  name: Inspectorio TIME AND ACTIONS API
  phrasing_intents:
  - id: getApiV1TimeAndActions
    intent: List time and action entries
    question: Which time and action entries exist for a purchase order?
  - id: getApiV1TimeAndActionsById
    intent: Get a time and action entry
    question: What are the details of one time and action entry?
  - id: putApiV1TimeAndActionsByTaIdMilestones
    intent: Update a time and action's milestones
    question: How do I update the milestones of a time and action?
  - id: getApiV1TimeAndActionsByTaIdProductionStatus
    intent: Get a time and action's production status
    question: What is the production status of a time and action?
  - id: putApiV1TimeAndActionsByTaIdProductionStatus
    intent: Update a time and action's production status
    question: How do I update the production status of a time and action?
  phrasing_ops: 5
  slug: inspectorio-time-and-actions-api
- baseURL: https://files-integration.inspectorio.com
  baseurl_source: contract
  description: The Upload File API from Inspectorio — 1 operation(s) for upload file.
  name: Inspectorio Upload File API
  phrasing_intents:
  - id: postSignedUploadBySessionId
    intent: Upload a file to an upload session
    question: How do I upload a file to an Inspectorio upload session?
  phrasing_ops: 1
  slug: inspectorio-upload-file-api
artifact_total: 59
asyncapis:
- description: ''
  name: Inspectorio Webhooks
  slug: inspectorio-webhooks
collections:
- collection_type: open
  name: File Management ANALYTICS API
  slug: open-inspectorio-analytics-api
- collection_type: open
  name: File Management ANALYTICS ASSESSMENT-V1 API
  slug: open-inspectorio-assessment-v1-api
- collection_type: open
  name: File Management ANALYTICS ASSIGNMENT API
  slug: open-inspectorio-assignment-api
- collection_type: open
  name: File Management ANALYTICS AUTH API
  slug: open-inspectorio-auth-api
- collection_type: open
  name: File Management ANALYTICS BARCODE API
  slug: open-inspectorio-barcode-api
- collection_type: open
  name: File Management ANALYTICS BOOKING API
  slug: open-inspectorio-booking-api
- collection_type: open
  name: File Management ANALYTICS BRAND API
  slug: open-inspectorio-brand-api
- collection_type: open
  name: File Management ANALYTICS CAPA API
  slug: open-inspectorio-capa-api
- collection_type: open
  name: File Management ANALYTICS CUSTOMER DATA API
  slug: open-inspectorio-customer-data-api
- collection_type: open
  name: File Management ANALYTICS Inspections API
  slug: open-inspectorio-inspections-api
- collection_type: open
  name: File Management ANALYTICS LAB TEST API
  slug: open-inspectorio-lab-test-api
- collection_type: open
  name: File Management ANALYTICS MASTER DATA API
  slug: open-inspectorio-master-data-api
- collection_type: open
  name: File Management ANALYTICS MEASUREMENT CHART API
  slug: open-inspectorio-measurement-chart-api
- collection_type: open
  name: File Management ANALYTICS METADATA API
  slug: open-inspectorio-metadata-api
- collection_type: open
  name: File Management ANALYTICS ORGANIZATION API
  slug: open-inspectorio-organization-api
- collection_type: open
  name: File Management ANALYTICS PRODUCT API
  slug: open-inspectorio-product-api
- collection_type: open
  name: File Management ANALYTICS PURCHASE ORDER API
  slug: open-inspectorio-purchase-order-api
- collection_type: open
  name: File Management ANALYTICS PURCHASE ORDER ASSOCIATION API
  slug: open-inspectorio-purchase-order-association-api
- collection_type: open
  name: File Management ANALYTICS PURCHASE ORDER V3 API
  slug: open-inspectorio-purchase-order-v3-api
- collection_type: open
  name: File Management ANALYTICS REPORT API
  slug: open-inspectorio-report-api
- collection_type: open
  name: File Management ANALYTICS REPORT-V2 API
  slug: open-inspectorio-report-v2-api
- collection_type: open
  name: File Management ANALYTICS STORAGE API
  slug: open-inspectorio-storage-api
- collection_type: open
  name: File Management ANALYTICS TAXONOMY CATEGORY API
  slug: open-inspectorio-taxonomy-category-api
- collection_type: open
  name: File Management ANALYTICS TIME AND ACTIONS API
  slug: open-inspectorio-time-and-actions-api
- collection_type: open
  name: File Management ANALYTICS Upload File API
  slug: open-inspectorio-upload-file-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/inspectorio/overview
- group: company
  title: ''
  type: Blog
  url: https://www.inspectorio.com/about/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.inspectorio.com/feed/
- group: other
  href: https://artifacts.apis.io/inspectorio/capabilities/inspectorio-capability-edges.yml
  title: Inspectorio Business Capability Map
  type: CapabilityMap
  url: capabilities/inspectorio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/inspectorio/overlays/inspectorio-fms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/inspectorio-fms-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://inspectorio.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.inspectorio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inspectorio.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.inspectorio.com/api/qrm
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.inspectorio.com/quick-start
- group: operate
  title: ''
  type: Support
  url: https://support.inspectorio.com/hc/en-us/
- group: company
  title: ''
  type: Blog
  url: https://inspectorio.com/en/about/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.inspectorio.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inspectorio.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inspectorio.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inspectorio.com
- group: auth
  href: https://artifacts.apis.io/inspectorio/authentication/inspectorio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inspectorio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/inspectorio/security/inspectorio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inspectorio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/inspectorio/security/inspectorio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inspectorio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inspectorio/security/inspectorio-trust-center.yml
  title: ''
  type: Compliance
  url: security/inspectorio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inspectorio/security/inspectorio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inspectorio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inspectorio/security/inspectorio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/inspectorio-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/inspectorio/errors/inspectorio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inspectorio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inspectorio/conventions/inspectorio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inspectorio-conventions.yml
- group: operate
  href: https://artifacts.apis.io/inspectorio/changelog/inspectorio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inspectorio-changelog.yml
- group: design
  href: https://artifacts.apis.io/inspectorio/lifecycle/inspectorio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inspectorio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/inspectorio/lifecycle/inspectorio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/inspectorio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/inspectorio/asyncapi/inspectorio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/inspectorio-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/inspectorio/mcp/inspectorio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/inspectorio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/inspectorio/llms/inspectorio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inspectorio-llms.txt
- group: design
  href: https://artifacts.apis.io/inspectorio/conformance/inspectorio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inspectorio-conformance.yml
- group: design
  href: https://artifacts.apis.io/inspectorio/data-model/inspectorio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inspectorio-data-model.yml
- group: start
  href: https://artifacts.apis.io/inspectorio/sandbox/inspectorio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/inspectorio-sandbox.yml
- group: build
  href: https://artifacts.apis.io/inspectorio/packages/inspectorio-packages.yml
  title: ''
  type: Packages
  url: packages/inspectorio-packages.yml
- group: agent
  href: https://artifacts.apis.io/inspectorio/well-known/inspectorio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inspectorio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/inspectorio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/inspectorio/terms/inspectorio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inspectorio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inspectorio/privacy/inspectorio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inspectorio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inspectorio/eligibility/inspectorio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inspectorio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/inspectorio/data-license/inspectorio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inspectorio-data-license.yml
created: '2026-07-17'
description: Inspectorio is a supply-chain management software platform that helps brands, retailers, suppliers, and laboratories digitize and optimize production across quality risk management, responsible sourcing & compliance, production management, traceability, and lab-test management. It serves 15,000+ organizations in apparel/footwear, food & beverage, home & furniture, retail, and outdoor/sports. For integrators it exposes REST integration APIs (organization API-key auth via the `apiKey` header) for its Quality Risk Management (Sight), Responsible Sourcing & Compliance (Rise), and File Management domains, plus HMAC-signed outbound webhooks following the Standard Webhooks specification.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/inspectorio.png
layout: provider
modified: '2026-10-06'
name: Inspectorio
nav: Providers
network: true
overview: 'Inspectorio publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including ANALYTICS API, ASSESSMENT-V1 API, ASSIGNMENT API, and 22 more. Tagged areas include Supply Chain, Quality Management, Compliance, Responsible Sourcing, and Traceability.


  The Inspectorio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Inspectorio''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, changelog, and 33 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Inspectorio API Rules
  rule_count: 57
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 16
  slug: inspectorio-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.19
  coverage:
    artifact_dirs: 32
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 59.6
    developer_ergonomics: 61.0
    discoverability: 78.6
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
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
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/inspectorio/inspectorio-2026-07-25T222543.png
security:
- kind: authentication
  name: Inspectorio Authentication
  slug: inspectorio-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Inspectorio Domain Security
  slug: inspectorio-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Inspectorio Vulnerability Disclosure
  slug: inspectorio-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Inspectorio Trust Center
  slug: inspectorio-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 3
skills:
- name: Retrieve compliance assessments and reports
  slug: inspectorio-compliance-reports
  url: https://artifacts.apis.io/inspectorio/skills/inspectorio-compliance-reports.md
- name: Sync product, item, material and BOM data
  slug: inspectorio-customer-data-sync
  url: https://artifacts.apis.io/inspectorio/skills/inspectorio-customer-data-sync.md
- name: Manage Inspectorio lab tests
  slug: inspectorio-lab-tests
  url: https://artifacts.apis.io/inspectorio/skills/inspectorio-lab-tests.md
slug: inspectorio
tags:
- Supply Chain
- Quality Management
- Compliance
- Responsible Sourcing
- Traceability
- Manufacturing
- Retail
- Lab Testing
- Company
website: https://inspectorio.com/
---
