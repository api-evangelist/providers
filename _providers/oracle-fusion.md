---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 201
  human_in_the_loop: 1
  name: Oracle Fusion Cloud Applications Agentic Access
  operation_count: 624
  slug: oracle-fusion-agentic-access
  summary_line: 624 operations · 201 acting · 1 human-in-the-loop
api_count: 8
apis:
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Absence management and leave tracking
  name: Oracle Fusion Cloud Applications Absences API
  slug: oracle-fusion-absences-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage data access groups and rules
  name: Oracle Fusion Cloud Applications Access Groups API
  slug: oracle-fusion-access-groups-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage customer and prospect accounts
  name: Oracle Fusion Cloud Applications Accounts API
  slug: oracle-fusion-accounts-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage receivables transactions and receipts
  name: Oracle Fusion Cloud Applications Accounts Receivable API
  slug: oracle-fusion-accounts-receivable-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage tasks, appointments, and call logs
  name: Oracle Fusion Cloud Applications Activities API
  slug: oracle-fusion-activities-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage EPM application metadata and dimensions
  name: Oracle Fusion Cloud Applications API
  slug: oracle-fusion-applications-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage work assignments and employment details
  name: Oracle Fusion Cloud Applications Assignments API
  slug: oracle-fusion-assignments-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Audit trail and setup operations
  name: Oracle Fusion Cloud Applications Audit API
  slug: oracle-fusion-audit-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage award budget versions and lines
  name: Oracle Fusion Cloud Applications Award Budgets API
  slug: oracle-fusion-award-budgets-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage grants and awards
  name: Oracle Fusion Cloud Applications Awards API
  slug: oracle-fusion-awards-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Budget transactions and validation
  name: Oracle Fusion Cloud Applications Budgetary Control API
  slug: oracle-fusion-budgetary-control-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Bank accounts, transfers, and cash pools
  name: Oracle Fusion Cloud Applications Cash Management API
  slug: oracle-fusion-cash-management-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage project change orders
  name: Oracle Fusion Cloud Applications Change Orders API
  slug: oracle-fusion-change-orders-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Salary and compensation management
  name: Oracle Fusion Cloud Applications Compensation API
  slug: oracle-fusion-compensation-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage contact records associated with accounts
  name: Oracle Fusion Cloud Applications Contacts API
  slug: oracle-fusion-contacts-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Currency rate management
  name: Oracle Fusion Cloud Applications Currency Rates API
  slug: oracle-fusion-currency-rates-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Data import, export, and integration operations
  name: Oracle Fusion Cloud Applications Data Management API
  slug: oracle-fusion-data-management-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage project deliverables
  name: Oracle Fusion Cloud Applications Deliverables API
  slug: oracle-fusion-deliverables-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Bulk data import and export operations
  name: Oracle Fusion Cloud Applications ERP Integrations API
  slug: oracle-fusion-erp-integrations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage expenditure type definitions
  name: Oracle Fusion Cloud Applications Expenditure Types API
  slug: oracle-fusion-expenditure-types-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Create and manage employee expense reports
  name: Oracle Fusion Cloud Applications Expense Reports API
  slug: oracle-fusion-expense-reports-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage financial plans, budgets, and forecasts
  name: Oracle Fusion Cloud Applications Financial Project Plans API
  slug: oracle-fusion-financial-project-plans-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: General ledger journal and period operations
  name: Oracle Fusion Cloud Applications General Ledger API
  slug: oracle-fusion-general-ledger-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Inventory management and on-hand quantities
  name: Oracle Fusion Cloud Applications Inventory API
  slug: oracle-fusion-inventory-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage accounts payable invoices
  name: Oracle Fusion Cloud Applications Invoices API
  slug: oracle-fusion-invoices-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Product and item master management
  name: Oracle Fusion Cloud Applications Items API
  slug: oracle-fusion-items-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage EPM job execution and monitoring
  name: Oracle Fusion Cloud Applications Jobs API
  slug: oracle-fusion-jobs-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage sales leads and qualification
  name: Oracle Fusion Cloud Applications Leads API
  slug: oracle-fusion-leads-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Learning records and course management
  name: Oracle Fusion Cloud Applications Learning API
  slug: oracle-fusion-learning-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Application migration and lifecycle management
  name: Oracle Fusion Cloud Applications Migration API
  slug: oracle-fusion-migration-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage sales opportunities and pipeline
  name: Oracle Fusion Cloud Applications Opportunities API
  slug: oracle-fusion-opportunities-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage payment processing
  name: Oracle Fusion Cloud Applications Payments API
  slug: oracle-fusion-payments-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Payroll processing and results
  name: Oracle Fusion Cloud Applications Payroll API
  slug: oracle-fusion-payroll-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Planning application data and metadata operations
  name: Oracle Fusion Cloud Applications Planning API
  slug: oracle-fusion-planning-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage project task hierarchies and assignments
  name: Oracle Fusion Cloud Applications Project Tasks API
  slug: oracle-fusion-project-tasks-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage project definitions and attributes
  name: Oracle Fusion Cloud Applications Projects API
  slug: oracle-fusion-projects-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage purchase orders and procurement
  name: Oracle Fusion Cloud Applications Purchase Orders API
  slug: oracle-fusion-purchase-orders-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Job requisitions and candidate management
  name: Oracle Fusion Cloud Applications Recruiting API
  slug: oracle-fusion-recruiting-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage sales orders and order lines
  name: Oracle Fusion Cloud Applications Sales Orders API
  slug: oracle-fusion-sales-orders-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage and monitor scheduled processes
  name: Oracle Fusion Cloud Applications Scheduled Processes API
  slug: oracle-fusion-scheduled-processes-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage customer service requests and cases
  name: Oracle Fusion Cloud Applications Service Requests API
  slug: oracle-fusion-service-requests-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Shipping and receiving operations
  name: Oracle Fusion Cloud Applications Shipments API
  slug: oracle-fusion-shipments-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Supplier and vendor management
  name: Oracle Fusion Cloud Applications Suppliers API
  slug: oracle-fusion-suppliers-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Talent profiles, skills, and competencies
  name: Oracle Fusion Cloud Applications Talent Profiles API
  slug: oracle-fusion-talent-profiles-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manufacturing work order management
  name: Oracle Fusion Cloud Applications Work Orders API
  slug: oracle-fusion-work-orders-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Manage worker (employee and contingent worker) records
  name: Oracle Fusion Cloud Applications Workers API
  slug: oracle-fusion-workers-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The Announcements/Large Object (LOB) Attributes - CroppedImageFile API from Oracle Fusion Cloud Applications — 1 operation(s) for announcements/large object (lob) attributes - croppedimagefile.
  name: Oracle Fusion Cloud Applications Announcements/Large Object (LOB) Attributes - CroppedImageFile API
  slug: oracle-fusion-announcements-large-object-lob-attributes-croppedimagefile-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The Announcements/Large Object (LOB) Attributes - DescriptionClob API from Oracle Fusion Cloud Applications — 1 operation(s) for announcements/large object (lob) attributes - descriptionclob.
  name: Oracle Fusion Cloud Applications Announcements/Large Object (LOB) Attributes - DescriptionClob API
  slug: oracle-fusion-announcements-large-object-lob-attributes-descriptionclob-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The Announcements/Large Object (LOB) Attributes - ImageFile API from Oracle Fusion Cloud Applications — 1 operation(s) for announcements/large object (lob) attributes - imagefile.
  name: Oracle Fusion Cloud Applications Announcements/Large Object (LOB) Attributes - ImageFile API
  slug: oracle-fusion-announcements-large-object-lob-attributes-imagefile-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The ATK Help Center UAP Keys resource is used to view the UAP keys from the Oracle Help Center.
  name: Oracle Fusion Cloud Applications ATK Help Center UAP Keys API
  slug: oracle-fusion-atk-help-center-uap-keys-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The ATK Help Center UAP Topics resource is used to view the help topics associated with a UAP key.
  name: Oracle Fusion Cloud Applications ATK Help Center UAP Keys/ATK Help Center UAP Topics API
  slug: oracle-fusion-atk-help-center-uap-keys-atk-help-center-uap-topics-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The ATK Popup Items resource is used to create, view, update, and delete popup items. Using this resource, you can also use popup items from other applications in Oracle Applications Cloud.
  name: Oracle Fusion Cloud Applications ATK Popup Items API
  slug: oracle-fusion-atk-popup-items-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The ATK Themes resource is used to view themes.
  name: Oracle Fusion Cloud Applications ATK Themes API
  slug: oracle-fusion-atk-themes-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The audit report resource is used to get audit history of the business objects in Oracle Applications Cloud and components in Oracle Fusion Middleware Extensions for Oracle Application.
  name: Oracle Fusion Cloud Applications Audit Report API
  slug: oracle-fusion-audit-report-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Audit Setup category.
  name: Oracle Fusion Cloud Applications Audit Setup API
  slug: oracle-fusion-audit-setup-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The bulk operation is used to send a large collection of resource operations in a single request. The body of a bulk operation contains a set of HTTP resource operations using any of the supported HTT
  name: Oracle Fusion Cloud Applications Bulk API
  slug: oracle-fusion-bulk-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used to view the list of values of common lookups, which are legacy lookups or lookups that have attributes. Common lookups are defined in the common lookup view and enable backward c
  name: Oracle Fusion Cloud Applications Common Lookups List of Values API
  slug: oracle-fusion-common-lookups-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Common Lookups/Lookup Codes category.
  name: Oracle Fusion Cloud Applications Common Lookups/Lookup Codes API
  slug: oracle-fusion-common-lookups-lookup-codes-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Common Lookups/Lookup Codes/Lookups DFF category.
  name: Oracle Fusion Cloud Applications Common Lookups/Lookup Codes/Lookups DFF API
  slug: oracle-fusion-common-lookups-lookup-codes-lookups-dff-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Common Lookups/Lookup Codes/Translations category.
  name: Oracle Fusion Cloud Applications Common Lookups/Lookup Codes/Translations API
  slug: oracle-fusion-common-lookups-lookup-codes-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The common lookup codes list of values resource is used to query the list of common lookup codes.
  name: Oracle Fusion Cloud Applications Common Lookups/Lookup Codes v1 API
  slug: oracle-fusion-common-lookups-lookup-codes-v1-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The available translations.
  name: Oracle Fusion Cloud Applications Common Lookups/Lookup Codes v1/Translations API
  slug: oracle-fusion-common-lookups-lookup-codes-v1-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The common lookup types list of values resource is used to query the list of common lookup types.
  name: Oracle Fusion Cloud Applications Common Lookups/Lookup Types v1 API
  slug: oracle-fusion-common-lookups-lookup-types-v1-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Common Lookups/Lookup Types v1/Codes category.
  name: Oracle Fusion Cloud Applications Common Lookups/Lookup Types v1/Codes API
  slug: oracle-fusion-common-lookups-lookup-types-v1-codes-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Common Lookups/Lookup Types v1/Codes/Translations category.
  name: Oracle Fusion Cloud Applications Common Lookups/Lookup Types v1/Codes/Translations API
  slug: oracle-fusion-common-lookups-lookup-types-v1-codes-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Common Lookups/Lookup Types v1/Translations category.
  name: Oracle Fusion Cloud Applications Common Lookups/Lookup Types v1/Translations API
  slug: oracle-fusion-common-lookups-lookup-types-v1-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Common Lookups/Translations category.
  name: Oracle Fusion Cloud Applications Common Lookups/Translations API
  slug: oracle-fusion-common-lookups-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The configuration set migration resource is used for migrating the configuration from one environment to another. The process involves creating the exporting the migration set from the source environm
  name: Oracle Fusion Cloud Applications Configuration Set Migration API
  slug: oracle-fusion-configuration-set-migration-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The export resource is used for initiating CSM export in the source environment.
  name: Oracle Fusion Cloud Applications Configuration Set Migration/Export API
  slug: oracle-fusion-configuration-set-migration-export-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The import resoource is used for initiating CSM import lifecycle processes in the target environment.
  name: Oracle Fusion Cloud Applications Configuration Set Migration/Import API
  slug: oracle-fusion-configuration-set-migration-import-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used for retrieving CSM preferences.
  name: Oracle Fusion Cloud Applications Configuration Set Migration/Migration Information API
  slug: oracle-fusion-configuration-set-migration-migration-information-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used to view the list of ISO standard currencies.
  name: Oracle Fusion Cloud Applications Currencies List of Values API
  slug: oracle-fusion-currencies-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used to process the user query and generate the response.
  name: Oracle Fusion Cloud Applications Fusion AI/Agent Team API
  slug: oracle-fusion-fusion-ai-agent-team-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The generic lookups resource is used to view, create, update, and delete lookups associated with a lookups view, such as standard lookups view or common lookups view. The ApplicationCode finder parame
  name: Oracle Fusion Cloud Applications Generic Lookups API
  slug: oracle-fusion-generic-lookups-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used to view the list of values of lookups belonging to any lookup view such as standard lookups view or common lookups view. The ApplicationCode finder parameter determines which loo
  name: Oracle Fusion Cloud Applications Generic Lookups List of Values API
  slug: oracle-fusion-generic-lookups-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Generic Lookups/Lookup Codes category.
  name: Oracle Fusion Cloud Applications Generic Lookups/Lookup Codes API
  slug: oracle-fusion-generic-lookups-lookup-codes-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Generic Lookups/Lookup Codes/Lookups DFF category.
  name: Oracle Fusion Cloud Applications Generic Lookups/Lookup Codes/Lookups DFF API
  slug: oracle-fusion-generic-lookups-lookup-codes-lookups-dff-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Generic Lookups/Lookup Codes/Translations category.
  name: Oracle Fusion Cloud Applications Generic Lookups/Lookup Codes/Translations API
  slug: oracle-fusion-generic-lookups-lookup-codes-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Generic Lookups/Translations category.
  name: Oracle Fusion Cloud Applications Generic Lookups/Translations API
  slug: oracle-fusion-generic-lookups-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used to view the list of ISO standard languages.
  name: Oracle Fusion Cloud Applications Languages List of Values API
  slug: oracle-fusion-languages-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Languages v1 category.
  name: Oracle Fusion Cloud Applications Languages v1 API
  slug: oracle-fusion-languages-v1-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Languages v1/Translations category.
  name: Oracle Fusion Cloud Applications Languages v1/Translations API
  slug: oracle-fusion-languages-v1-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used to view the list of natural languages.
  name: Oracle Fusion Cloud Applications Natural Languages List of Values API
  slug: oracle-fusion-natural-languages-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The profile values resource is used to view the profile option values for the current user session. Profile option values determine the user interface settings and application behavior. The profile op
  name: Oracle Fusion Cloud Applications Profile Values API
  slug: oracle-fusion-profile-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The resource type resource is used to view the supported resource types and their meta data.
  name: Oracle Fusion Cloud Applications Resource Types API
  slug: oracle-fusion-resource-types-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Scheduler category.
  name: Oracle Fusion Cloud Applications Scheduler API
  slug: oracle-fusion-scheduler-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The schemas resource is used to view the attribute definitions of the System for Cross-domain Identity Management (SCIM) resources.
  name: Oracle Fusion Cloud Applications Schemas API
  slug: oracle-fusion-schemas-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The set-enabled lookups resource is used to view, create, update, and delete set-enabled lookups, which associate a reference data set with the lookup codes. Set-enabled lookups are defined in the set
  name: Oracle Fusion Cloud Applications Set-Enabled Lookups API
  slug: oracle-fusion-set-enabled-lookups-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used to view the list of values of set-enabled lookups, which associate a reference data set with the lookup codes. Set-enabled lookups are defined in the set enabled lookups view and
  name: Oracle Fusion Cloud Applications Set-Enabled Lookups List of Values API
  slug: oracle-fusion-set-enabled-lookups-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set-Enabled Lookups/Lookup Codes category.
  name: Oracle Fusion Cloud Applications Set-Enabled Lookups/Lookup Codes API
  slug: oracle-fusion-set-enabled-lookups-lookup-codes-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set-Enabled Lookups/Lookup Codes/Lookups DFF category.
  name: Oracle Fusion Cloud Applications Set-Enabled Lookups/Lookup Codes/Lookups DFF API
  slug: oracle-fusion-set-enabled-lookups-lookup-codes-lookups-dff-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set-Enabled Lookups/Lookup Codes/Translations category.
  name: Oracle Fusion Cloud Applications Set-Enabled Lookups/Lookup Codes/Translations API
  slug: oracle-fusion-set-enabled-lookups-lookup-codes-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The set-enabled lookup codes list of values resource is used to query the list of set-enabled lookup codes.
  name: Oracle Fusion Cloud Applications Set-Enabled Lookups/Lookup Codes v1 API
  slug: oracle-fusion-set-enabled-lookups-lookup-codes-v1-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set-Enabled Lookups/Lookup Codes v1/Translations category.
  name: Oracle Fusion Cloud Applications Set-Enabled Lookups/Lookup Codes v1/Translations API
  slug: oracle-fusion-set-enabled-lookups-lookup-codes-v1-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set-Enabled Lookups/Lookup Types v1 category.
  name: Oracle Fusion Cloud Applications Set-Enabled Lookups/Lookup Types v1 API
  slug: oracle-fusion-set-enabled-lookups-lookup-types-v1-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set-Enabled Lookups/Lookup Types v1/Codes category.
  name: Oracle Fusion Cloud Applications Set-Enabled Lookups/Lookup Types v1/Codes API
  slug: oracle-fusion-set-enabled-lookups-lookup-types-v1-codes-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set-Enabled Lookups/Lookup Types v1/Codes/Translations category.
  name: Oracle Fusion Cloud Applications Set-Enabled Lookups/Lookup Types v1/Codes/Translations API
  slug: oracle-fusion-set-enabled-lookups-lookup-types-v1-codes-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set-Enabled Lookups/Lookup Types v1/Translations category.
  name: Oracle Fusion Cloud Applications Set-Enabled Lookups/Lookup Types v1/Translations API
  slug: oracle-fusion-set-enabled-lookups-lookup-types-v1-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set-Enabled Lookups/Translations category.
  name: Oracle Fusion Cloud Applications Set-Enabled Lookups/Translations API
  slug: oracle-fusion-set-enabled-lookups-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The set ID assignments for asset book resource is used to view, create, and update asset book assignments for the set ID sets.
  name: Oracle Fusion Cloud Applications Set ID Assignments Asset Book API
  slug: oracle-fusion-set-id-assignments-asset-book-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The set ID assignments for asset book list of values resource is used to query the asset book assignments associated with the set ID sets.
  name: Oracle Fusion Cloud Applications Set ID Assignments Asset Book List of Values API
  slug: oracle-fusion-set-id-assignments-asset-book-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The set ID assignments for business unit resource is used to view, create, and update business unit assignments for set ID sets.
  name: Oracle Fusion Cloud Applications Set ID Assignments Business Unit API
  slug: oracle-fusion-set-id-assignments-business-unit-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The set ID assignments for business unit list of values resource is used to query the business unit assignments associated with the set ID sets.
  name: Oracle Fusion Cloud Applications Set ID Assignments Business Unit List of Values API
  slug: oracle-fusion-set-id-assignments-business-unit-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The set ID assignments for cost organization resource is used to view, create, and update cost organization assignments for set ID sets.
  name: Oracle Fusion Cloud Applications Set ID Assignments Cost Organization API
  slug: oracle-fusion-set-id-assignments-cost-organization-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The set ID assignments cost organization list of values resource is used to query the cost organization assignments associated with the set ID sets.
  name: Oracle Fusion Cloud Applications Set ID Assignments Cost Organization List of Values API
  slug: oracle-fusion-set-id-assignments-cost-organization-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The set ID assignments for project unit resource is used to view, create, and update project unit assignments for set ID sets.
  name: Oracle Fusion Cloud Applications Set ID Assignments Project Unit API
  slug: oracle-fusion-set-id-assignments-project-unit-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The set ID assignments project unit list of values resource is used to query the project unit assignments associated with the set ID sets.
  name: Oracle Fusion Cloud Applications Set ID Assignments Project Unit List of Values API
  slug: oracle-fusion-set-id-assignments-project-unit-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The set ID assignments set list of values resource is used to query the set assignments associated with the set ID sets.
  name: Oracle Fusion Cloud Applications Set ID Assignments Set List of Values API
  slug: oracle-fusion-set-id-assignments-set-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set ID Assignments Sets/Set ID Assignments Set 11.13.18.05 category.
  name: Oracle Fusion Cloud Applications Set ID Assignments Sets/Set ID Assignments Set 11.13.18.05 API
  slug: oracle-fusion-set-id-assignments-sets-set-id-assignments-set-11-13-18-05-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set ID Assignments Sets/Set ID Assignments Set v1 category.
  name: Oracle Fusion Cloud Applications Set ID Assignments Sets/Set ID Assignments Set v1 API
  slug: oracle-fusion-set-id-assignments-sets-set-id-assignments-set-v1-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The set ID reference groups list of values resource is used to query the set ID reference groups.
  name: Oracle Fusion Cloud Applications Set ID Reference Groups List of Values API
  slug: oracle-fusion-set-id-reference-groups-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set ID Reference Groups/Set ID Reference Groups 11.13.18.05 category.
  name: Oracle Fusion Cloud Applications Set ID Reference Groups/Set ID Reference Groups 11.13.18.05 API
  slug: oracle-fusion-set-id-reference-groups-set-id-reference-groups-11-13-18-05-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set ID Reference Groups/Set ID Reference Groups v1 category.
  name: Oracle Fusion Cloud Applications Set ID Reference Groups/Set ID Reference Groups v1 API
  slug: oracle-fusion-set-id-reference-groups-set-id-reference-groups-v1-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set ID Reference Groups/Set ID Reference Groups v1/Set ID Assignments category.
  name: Oracle Fusion Cloud Applications Set ID Reference Groups/Set ID Reference Groups v1/Set ID Assignments API
  slug: oracle-fusion-set-id-reference-groups-set-id-reference-groups-v1-set-id-assignments-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set ID Reference Groups/Set ID Reference Groups v1/Translations category.
  name: Oracle Fusion Cloud Applications Set ID Reference Groups/Set ID Reference Groups v1/Translations API
  slug: oracle-fusion-set-id-reference-groups-set-id-reference-groups-v1-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The set ID sets list of values resource is used to query the set ID sets.
  name: Oracle Fusion Cloud Applications Set ID Sets List of Values API
  slug: oracle-fusion-set-id-sets-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set ID Sets/Set ID Sets 11.13.18.05 category.
  name: Oracle Fusion Cloud Applications Set ID Sets/Set ID Sets 11.13.18.05 API
  slug: oracle-fusion-set-id-sets-set-id-sets-11-13-18-05-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set ID Sets/Set ID Sets v1 category.
  name: Oracle Fusion Cloud Applications Set ID Sets/Set ID Sets v1 API
  slug: oracle-fusion-set-id-sets-set-id-sets-v1-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set ID Sets/Set ID Sets v1/Set ID Assignments category.
  name: Oracle Fusion Cloud Applications Set ID Sets/Set ID Sets v1/Set ID Assignments API
  slug: oracle-fusion-set-id-sets-set-id-sets-v1-set-id-assignments-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Set ID Sets/Set ID Sets v1/Translations category.
  name: Oracle Fusion Cloud Applications Set ID Sets/Set ID Sets v1/Translations API
  slug: oracle-fusion-set-id-sets-set-id-sets-v1-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: 'Represents the functionality to export the setup data relevant to an offering or functional area and generate a CSV data package. The package containing the setup configuration can be used to migrate '
  name: Oracle Fusion Cloud Applications Setup Offering CSV Exports API
  slug: oracle-fusion-setup-offering-csv-exports-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Captures details that you can use to filter the setup data for an export process.
  name: Oracle Fusion Cloud Applications Setup Offering CSV Exports/Export Criteria API
  slug: oracle-fusion-setup-offering-csv-exports-export-criteria-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Captures details relevant to the setup configuration being exported.
  name: Oracle Fusion Cloud Applications Setup Offering CSV Exports/Export Process API
  slug: oracle-fusion-setup-offering-csv-exports-export-process-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Provides details about an ongoing export process.
  name: Oracle Fusion Cloud Applications Setup Offering CSV Exports/Export Process/Export Process Result API
  slug: oracle-fusion-setup-offering-csv-exports-export-process-export-process-result-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Represents the functionality to import the setup data relevant to an offering or functional area from a CSV data package.
  name: Oracle Fusion Cloud Applications Setup Offering CSV Imports API
  slug: oracle-fusion-setup-offering-csv-imports-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Captures details relevant to the setup configuration being imported.
  name: Oracle Fusion Cloud Applications Setup Offering CSV Imports/Import Process API
  slug: oracle-fusion-setup-offering-csv-imports-import-process-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Provides details about an import process.
  name: Oracle Fusion Cloud Applications Setup Offering CSV Imports/Import Process/Import Process Result API
  slug: oracle-fusion-setup-offering-csv-imports-import-process-import-process-result-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Represents the functionality to export the CSV setup data template relevant to an offering or functional area. The template can be used to enter and upload setup data into the environment using the im
  name: Oracle Fusion Cloud Applications Setup Offering CSV Template Exports API
  slug: oracle-fusion-setup-offering-csv-template-exports-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Captures details relevant to the process that generates the CSV template for an offering or functional area.
  name: Oracle Fusion Cloud Applications Setup Offering CSV Template Exports/Export Process API
  slug: oracle-fusion-setup-offering-csv-template-exports-export-process-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Provides details about an ongoing CSV template export process for an offering or functional area.
  name: Oracle Fusion Cloud Applications Setup Offering CSV Template Exports/Export Process/Export Process Result API
  slug: oracle-fusion-setup-offering-csv-template-exports-export-process-export-process-result-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Represents the functionality to export the CSV setup data relevant to a task. The package containing the setup configuration can be used to migrate setup data from one environment to another.
  name: Oracle Fusion Cloud Applications Setup Task CSV Exports API
  slug: oracle-fusion-setup-task-csv-exports-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Captures details that you can use to filter the task setup data for a CSV export process.
  name: Oracle Fusion Cloud Applications Setup Task CSV Exports/Export Criteria API
  slug: oracle-fusion-setup-task-csv-exports-export-criteria-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Captures details relevant to the process that generates the CSV files for a task.
  name: Oracle Fusion Cloud Applications Setup Task CSV Exports/Export Process API
  slug: oracle-fusion-setup-task-csv-exports-export-process-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Provides details about an ongoing CSV export process for a task.
  name: Oracle Fusion Cloud Applications Setup Task CSV Exports/Export Process/Export Process Result API
  slug: oracle-fusion-setup-task-csv-exports-export-process-export-process-result-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Represents the functionality to import the CSV setup data relevant to a task.
  name: Oracle Fusion Cloud Applications Setup Task CSV Imports API
  slug: oracle-fusion-setup-task-csv-imports-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Captures details relevant to the process that imports the CSV data files for a task.
  name: Oracle Fusion Cloud Applications Setup Task CSV Imports/Import Process API
  slug: oracle-fusion-setup-task-csv-imports-import-process-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Provides details about an ongoing CSV import process for a task.
  name: Oracle Fusion Cloud Applications Setup Task CSV Imports/Import Process/Import Process Result API
  slug: oracle-fusion-setup-task-csv-imports-import-process-import-process-result-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Represents the functionality to export the CSV setup data template relevant to a task. The template can be used to enter and upload setup data into the environment using the import setup data function
  name: Oracle Fusion Cloud Applications Setup Task CSV Template Exports API
  slug: oracle-fusion-setup-task-csv-template-exports-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Captures details relevant to the process that generates the CSV template for a task.
  name: Oracle Fusion Cloud Applications Setup Task CSV Template Exports/Export Process API
  slug: oracle-fusion-setup-task-csv-template-exports-export-process-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Provides details about an ongoing CSV template export process for a task.
  name: Oracle Fusion Cloud Applications Setup Task CSV Template Exports/Export Process/Export Process Result API
  slug: oracle-fusion-setup-task-csv-template-exports-export-process-export-process-result-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: A setup tasks resource is used to specify the settings that define the behavior of an application. It's also used to filter and export the relevant setup data and replicate it on to another environmen
  name: Oracle Fusion Cloud Applications Setup Tasks API
  slug: oracle-fusion-setup-tasks-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: 'The audit resource is used to retrieve the sign in and sign out events recorded by Oracle Access Manager.<br><br><b>Note</b>: After the existing identity and access management is upgraded to Oracle Cl'
  name: Oracle Fusion Cloud Applications Sign In and Sign Out Audit API
  slug: oracle-fusion-sign-in-and-sign-out-audit-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The standard lookups resource is used to view, create, update, and delete standard lookups, which list the available codes and translated meanings. Standard lookups are defined in the standard lookups
  name: Oracle Fusion Cloud Applications Standard Lookups API
  slug: oracle-fusion-standard-lookups-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used to view the list of values of standard lookups, which list the available codes and translated meanings. Standard lookups are defined in the standard lookups view and store lookup
  name: Oracle Fusion Cloud Applications Standard Lookups List of Values API
  slug: oracle-fusion-standard-lookups-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Standard Lookups/Lookup Codes category.
  name: Oracle Fusion Cloud Applications Standard Lookups/Lookup Codes API
  slug: oracle-fusion-standard-lookups-lookup-codes-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Standard Lookups/Lookup Codes/Lookups DFF category.
  name: Oracle Fusion Cloud Applications Standard Lookups/Lookup Codes/Lookups DFF API
  slug: oracle-fusion-standard-lookups-lookup-codes-lookups-dff-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Standard Lookups/Lookup Codes/Translations category.
  name: Oracle Fusion Cloud Applications Standard Lookups/Lookup Codes/Translations API
  slug: oracle-fusion-standard-lookups-lookup-codes-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Standard Lookups/Lookup Codes v1 category.
  name: Oracle Fusion Cloud Applications Standard Lookups/Lookup Codes v1 API
  slug: oracle-fusion-standard-lookups-lookup-codes-v1-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Standard Lookups/Lookup Codes v1/Translations category.
  name: Oracle Fusion Cloud Applications Standard Lookups/Lookup Codes v1/Translations API
  slug: oracle-fusion-standard-lookups-lookup-codes-v1-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Standard Lookups/Lookup Types v1 category.
  name: Oracle Fusion Cloud Applications Standard Lookups/Lookup Types v1 API
  slug: oracle-fusion-standard-lookups-lookup-types-v1-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Standard Lookups/Lookup Types v1/Codes category.
  name: Oracle Fusion Cloud Applications Standard Lookups/Lookup Types v1/Codes API
  slug: oracle-fusion-standard-lookups-lookup-types-v1-codes-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Standard Lookups/Lookup Types v1/Codes/Translations category.
  name: Oracle Fusion Cloud Applications Standard Lookups/Lookup Types v1/Codes/Translations API
  slug: oracle-fusion-standard-lookups-lookup-types-v1-codes-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Standard Lookups/Lookup Types v1/Translations category.
  name: Oracle Fusion Cloud Applications Standard Lookups/Lookup Types v1/Translations API
  slug: oracle-fusion-standard-lookups-lookup-types-v1-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Standard Lookups/Translations category.
  name: Oracle Fusion Cloud Applications Standard Lookups/Translations API
  slug: oracle-fusion-standard-lookups-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Taxonomy Nodes v1 category.
  name: Oracle Fusion Cloud Applications Taxonomy Nodes v1 API
  slug: oracle-fusion-taxonomy-nodes-v1-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Taxonomy Nodes v1/Translations category.
  name: Oracle Fusion Cloud Applications Taxonomy Nodes v1/Translations API
  slug: oracle-fusion-taxonomy-nodes-v1-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used to view the ISO standard territories.
  name: Oracle Fusion Cloud Applications Territories List of Values API
  slug: oracle-fusion-territories-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Territories v1 category.
  name: Oracle Fusion Cloud Applications Territories v1 API
  slug: oracle-fusion-territories-v1-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Territories v1/Translations category.
  name: Oracle Fusion Cloud Applications Territories v1/Translations API
  slug: oracle-fusion-territories-v1-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used to view the list of standard time zones.
  name: Oracle Fusion Cloud Applications Time Zones List of Values API
  slug: oracle-fusion-time-zones-list-of-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Time Zones v1 category.
  name: Oracle Fusion Cloud Applications Time Zones v1 API
  slug: oracle-fusion-time-zones-v1-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The operations from the Time Zones v1/Translations category.
  name: Oracle Fusion Cloud Applications Time Zones v1/Translations API
  slug: oracle-fusion-time-zones-v1-translations-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The userRequest resource publishes an atom entry when a user is created, updated, activated, disabled, or deleted in Oracle Applications Cloud.
  name: Oracle Fusion Cloud Applications User Requests API
  slug: oracle-fusion-user-requests-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The users resource is used to create, update, delete, or view users in Oracle Fusion Cloud Applications.
  name: Oracle Fusion Cloud Applications Users API
  slug: oracle-fusion-users-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used to view the value sets. A value set is a group of valid values that you create and configure for business object attributes.
  name: Oracle Fusion Cloud Applications Value Sets API
  slug: oracle-fusion-value-sets-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used to view the table-validated value sets.
  name: Oracle Fusion Cloud Applications Value Sets/Table-Validated Value Sets API
  slug: oracle-fusion-value-sets-table-validated-value-sets-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: This resource is used to create, update, delete, and view values of the value set. After you create a value set, you define the valid values of the set.
  name: Oracle Fusion Cloud Applications Value Sets/Values API
  slug: oracle-fusion-value-sets-values-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The announcements resource is used to create, update, view, or delete announcements. You can post announcements from other applications to Oracle Applications Cloud using this resource.
  name: Oracle Fusion Cloud Applications Announcements API
  slug: oracle-fusion-announcements-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The common lookups resource is used to view, create, update, and delete common lookups, which are legacy lookups or lookups that have attributes. Common lookups are defined in the common lookup view a
  name: Oracle Fusion Cloud Applications Common Lookups API
  slug: oracle-fusion-common-lookups-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: A feature offers specific functionality within a product or business process that users can decide whether to implement or not. It might include a list of tasks used for implementing the feature. A fe
  name: Oracle Fusion Cloud Applications Features API
  slug: oracle-fusion-features-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: Retrieve task lists. Retrieve, create, update, and delete tasks.
  name: Oracle Fusion Cloud Applications Manage Tasks API
  slug: oracle-fusion-manage-tasks-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The Persons resource is used for viewing publicly available information about all the active workers, as on the current date. A worker can be an employee, a contingent worker, a pending worker, or a n
  name: Oracle Fusion Cloud Applications Persons API
  slug: oracle-fusion-persons-api
- baseURL: https://{instance}.oraclecloud.com/fscmRestApi/
  baseurl_source: declared
  description: The roles resource is used to add, view, or delete membership to roles in Oracle Applications Cloud. You can also view the users assigned to each role.
  name: Oracle Fusion Cloud Applications Roles API
  slug: oracle-fusion-roles-api
artifact_total: 487
collections:
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences API
  slug: postman-oracle-fusion-absences-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Access Groups API
  slug: postman-oracle-fusion-access-groups-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Accounts API
  slug: postman-oracle-fusion-accounts-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Accounts Receivable API
  slug: postman-oracle-fusion-accounts-receivable-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Activities API
  slug: postman-oracle-fusion-activities-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Announcements API
  slug: postman-oracle-fusion-announcements-api
- collection_type: postman
  name: Oracle Fusion Cloud Oracle Fusion Common Features REST Absences Applications API
  slug: postman-oracle-fusion-applications-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Assignments API
  slug: postman-oracle-fusion-assignments-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Audit API
  slug: postman-oracle-fusion-audit-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Award Budgets API
  slug: postman-oracle-fusion-award-budgets-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Awards API
  slug: postman-oracle-fusion-awards-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Budgetary Control API
  slug: postman-oracle-fusion-budgetary-control-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Cash Management API
  slug: postman-oracle-fusion-cash-management-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Change Orders API
  slug: postman-oracle-fusion-change-orders-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Common Lookups API
  slug: postman-oracle-fusion-common-lookups-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Compensation API
  slug: postman-oracle-fusion-compensation-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Contacts API
  slug: postman-oracle-fusion-contacts-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Currency Rates API
  slug: postman-oracle-fusion-currency-rates-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Data Management API
  slug: postman-oracle-fusion-data-management-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Deliverables API
  slug: postman-oracle-fusion-deliverables-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences ERP Integrations API
  slug: postman-oracle-fusion-erp-integrations-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Expenditure Types API
  slug: postman-oracle-fusion-expenditure-types-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Expense Reports API
  slug: postman-oracle-fusion-expense-reports-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common REST Absences Features API
  slug: postman-oracle-fusion-features-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Financial Project Plans API
  slug: postman-oracle-fusion-financial-project-plans-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences General Ledger API
  slug: postman-oracle-fusion-general-ledger-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Inventory API
  slug: postman-oracle-fusion-inventory-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Invoices API
  slug: postman-oracle-fusion-invoices-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Items API
  slug: postman-oracle-fusion-items-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Jobs API
  slug: postman-oracle-fusion-jobs-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Leads API
  slug: postman-oracle-fusion-leads-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Learning API
  slug: postman-oracle-fusion-learning-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Manage Tasks API
  slug: postman-oracle-fusion-manage-tasks-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Migration API
  slug: postman-oracle-fusion-migration-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Opportunities API
  slug: postman-oracle-fusion-opportunities-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Payments API
  slug: postman-oracle-fusion-payments-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Payroll API
  slug: postman-oracle-fusion-payroll-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Persons API
  slug: postman-oracle-fusion-persons-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Planning API
  slug: postman-oracle-fusion-planning-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Project Tasks API
  slug: postman-oracle-fusion-project-tasks-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Projects API
  slug: postman-oracle-fusion-projects-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Purchase Orders API
  slug: postman-oracle-fusion-purchase-orders-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Recruiting API
  slug: postman-oracle-fusion-recruiting-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Roles API
  slug: postman-oracle-fusion-roles-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Sales Orders API
  slug: postman-oracle-fusion-sales-orders-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Scheduled Processes API
  slug: postman-oracle-fusion-scheduled-processes-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Service Requests API
  slug: postman-oracle-fusion-service-requests-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Shipments API
  slug: postman-oracle-fusion-shipments-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Suppliers API
  slug: postman-oracle-fusion-suppliers-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Talent Profiles API
  slug: postman-oracle-fusion-talent-profiles-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Work Orders API
  slug: postman-oracle-fusion-work-orders-api
- collection_type: postman
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Workers API
  slug: postman-oracle-fusion-workers-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences API
  slug: open-oracle-fusion-absences-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Access Groups API
  slug: open-oracle-fusion-access-groups-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Accounts API
  slug: open-oracle-fusion-accounts-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Accounts Receivable API
  slug: open-oracle-fusion-accounts-receivable-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Activities API
  slug: open-oracle-fusion-activities-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Announcements API
  slug: open-oracle-fusion-announcements-api
- collection_type: open
  name: Oracle Fusion Cloud Oracle Fusion Common Features REST Absences Applications API
  slug: open-oracle-fusion-applications-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Assignments API
  slug: open-oracle-fusion-assignments-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Audit API
  slug: open-oracle-fusion-audit-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Award Budgets API
  slug: open-oracle-fusion-award-budgets-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Awards API
  slug: open-oracle-fusion-awards-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Budgetary Control API
  slug: open-oracle-fusion-budgetary-control-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Cash Management API
  slug: open-oracle-fusion-cash-management-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Change Orders API
  slug: open-oracle-fusion-change-orders-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Common Lookups API
  slug: open-oracle-fusion-common-lookups-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST API
  slug: open-oracle-fusion-common
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Compensation API
  slug: open-oracle-fusion-compensation-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Contacts API
  slug: open-oracle-fusion-contacts-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Currency Rates API
  slug: open-oracle-fusion-currency-rates-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion CX Sales and Fusion Service REST API
  slug: open-oracle-fusion-cx-sales
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Data Management API
  slug: open-oracle-fusion-data-management-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Deliverables API
  slug: open-oracle-fusion-deliverables-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion EPM REST API
  slug: open-oracle-fusion-epm
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences ERP Integrations API
  slug: open-oracle-fusion-erp-integrations-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Cloud ERP REST API
  slug: open-oracle-fusion-erp
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Expenditure Types API
  slug: open-oracle-fusion-expenditure-types-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Expense Reports API
  slug: open-oracle-fusion-expense-reports-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common REST Absences Features API
  slug: open-oracle-fusion-features-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Financial Project Plans API
  slug: open-oracle-fusion-financial-project-plans-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences General Ledger API
  slug: open-oracle-fusion-general-ledger-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Cloud HCM REST API
  slug: open-oracle-fusion-hcm
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Inventory API
  slug: open-oracle-fusion-inventory-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Invoices API
  slug: open-oracle-fusion-invoices-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Items API
  slug: open-oracle-fusion-items-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Jobs API
  slug: open-oracle-fusion-jobs-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Leads API
  slug: open-oracle-fusion-leads-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Learning API
  slug: open-oracle-fusion-learning-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Manage Tasks API
  slug: open-oracle-fusion-manage-tasks-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Migration API
  slug: open-oracle-fusion-migration-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Opportunities API
  slug: open-oracle-fusion-opportunities-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Payments API
  slug: open-oracle-fusion-payments-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Payroll API
  slug: open-oracle-fusion-payroll-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Persons API
  slug: open-oracle-fusion-persons-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Planning API
  slug: open-oracle-fusion-planning-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Project Management REST API
  slug: open-oracle-fusion-project-management
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Project Tasks API
  slug: open-oracle-fusion-project-tasks-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Projects API
  slug: open-oracle-fusion-projects-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Purchase Orders API
  slug: open-oracle-fusion-purchase-orders-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Recruiting API
  slug: open-oracle-fusion-recruiting-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Roles API
  slug: open-oracle-fusion-roles-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Sales Orders API
  slug: open-oracle-fusion-sales-orders-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Scheduled Processes API
  slug: open-oracle-fusion-scheduled-processes-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Cloud SCM REST API
  slug: open-oracle-fusion-scm
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Service Requests API
  slug: open-oracle-fusion-service-requests-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Shipments API
  slug: open-oracle-fusion-shipments-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Suppliers API
  slug: open-oracle-fusion-suppliers-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Talent Profiles API
  slug: open-oracle-fusion-talent-profiles-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Work Orders API
  slug: open-oracle-fusion-work-orders-api
- collection_type: open
  name: Oracle Fusion Cloud Applications Oracle Fusion Common Features REST Absences Workers API
  slug: open-oracle-fusion-workers-api
common:
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: design
  href: https://artifacts.apis.io/oracle-fusion/rules/oracle-fusion-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-fusion-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-fusion/rules/oracle-fusion-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-fusion-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-fusion/vocabulary/oracle-fusion-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-fusion-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oracle-fusion/data-model/oracle-fusion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-fusion-data-model.yml
- group: operate
  href: https://artifacts.apis.io/oracle-fusion/changelog/oracle-fusion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oracle-fusion-changelog.yml
- group: design
  href: https://artifacts.apis.io/oracle-fusion/conventions/oracle-fusion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oracle-fusion-conventions.yml
- group: design
  href: https://artifacts.apis.io/oracle-fusion/lifecycle/oracle-fusion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oracle-fusion-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oracle-fusion/errors/oracle-fusion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-fusion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle-fusion/conformance/oracle-fusion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-fusion-conformance.yml
- group: other
  href: https://artifacts.apis.io/oracle-fusion/hosts/oracle-fusion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-fusion-hosts.yml
- group: build
  href: https://artifacts.apis.io/oracle-fusion/integrations/oracle-fusion-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/oracle-fusion-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oracle-fusion/vendors/oracle-fusion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-fusion-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.oracle.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/cloud/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.oracle.com/news/announcement/oracle-extends-fusion-agentic-applications-with-introduction-of-fusion-claw-2026-09-29/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/
- group: commercial
  href: https://artifacts.apis.io/oracle-fusion/plans/oracle-fusion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-fusion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-fusion/rate-limits/oracle-fusion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-fusion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-fusion/finops/oracle-fusion-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-fusion-finops.yml
- group: other
  href: https://artifacts.apis.io/oracle-fusion/capabilities/oracle-fusion-capability-edges.yml
  title: Oracle Fusion Cloud Applications Business Capability Map
  type: CapabilityMap
  url: capabilities/oracle-fusion-capability-edges.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oracle-fusion-cloud-applications/overview
- group: agent
  href: https://artifacts.apis.io/oracle-fusion/agentic-access/oracle-fusion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-fusion-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-fusion/security/oracle-fusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-fusion-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-fusion/authentication/oracle-fusion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-fusion-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://docs.oracle.com/en/cloud/saas/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.oracle.com/en/cloud/saas/applications-common/26a/farca/index.html
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en/cloud/saas/applications-common/
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/corporate/contracts/cloud-services/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.oracle.com/en/cloud/saas/readiness/fusion-readiness/
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/applications/
- group: start
  title: ''
  type: Signup
  url: https://www.oracle.com/cloud/free/
- group: start
  title: ''
  type: Login
  url: https://cloud.oracle.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: design
  href: https://artifacts.apis.io/oracle-fusion/json-ld/oracle-fusion-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-fusion-context.jsonld
- group: docs
  href: https://artifacts.apis.io/oracle-fusion/json-schema/oracle-fusion-invoice-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/oracle-fusion-invoice-schema.json
- group: docs
  href: https://artifacts.apis.io/oracle-fusion/json-schema/oracle-fusion-worker-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/oracle-fusion-worker-schema.json
- group: docs
  href: https://artifacts.apis.io/oracle-fusion/json-schema/oracle-fusion-sales-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/oracle-fusion-sales-order-schema.json
- group: docs
  href: https://artifacts.apis.io/oracle-fusion/json-schema/oracle-fusion-account-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/oracle-fusion-account-schema.json
- group: other
  href: https://artifacts.apis.io/oracle-fusion/privacy/oracle-fusion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oracle-fusion-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oracle/Fusion-Setup-Configuration-Registry
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oracle/fusion-ai-studio
created: '2024-01-15'
description: Oracle Fusion Cloud Applications represent a comprehensive suite of cloud-based enterprise resource planning (ERP), human capital management (HCM), customer experience (CX), supply chain management (SCM), and enterprise performance management (EPM) solutions. Oracle Fusion Cloud provides REST APIs across all application pillars, enabling programmatic access to business data and processes for integration, automation, and extension of cloud applications.
finops:
- has_sources: true
  method: generated
  name: Oracle Fusion Cloud Applications Finops
  primary_unit: ''
  service_category: SaaS Applications
  slug: oracle-fusion-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oracle-fusion.png
json_schemas:
- name: AbsenceCreate
  property_count: 8
  slug: oracle-fusion-absence-create
- name: Absence
  property_count: 11
  slug: oracle-fusion-absence
- name: AbsenceCreate
  property_count: 8
  slug: oracle-fusion-absencecreate
- name: AccessGroup
  property_count: 4
  slug: oracle-fusion-access-group
- name: AccessGroup
  property_count: 4
  slug: oracle-fusion-accessgroup
- name: AccountCreate
  property_count: 7
  slug: oracle-fusion-account-create
- name: Oracle Fusion Cloud CX Account
  property_count: 16
  slug: oracle-fusion-account
- name: AccountUpdate
  property_count: 5
  slug: oracle-fusion-account-update
- name: AccountCreate
  property_count: 7
  slug: oracle-fusion-accountcreate
- name: AccountUpdate
  property_count: 5
  slug: oracle-fusion-accountupdate
- name: ActivityCreate
  property_count: 9
  slug: oracle-fusion-activity-create
- name: Activity
  property_count: 13
  slug: oracle-fusion-activity
- name: ActivityCreate
  property_count: 9
  slug: oracle-fusion-activitycreate
- name: AnnouncementCreate
  property_count: 5
  slug: oracle-fusion-announcement-create
- name: Announcement
  property_count: 8
  slug: oracle-fusion-announcement
- name: AnnouncementCreate
  property_count: 5
  slug: oracle-fusion-announcementcreate
- name: Application
  property_count: 6
  slug: oracle-fusion-application
- name: Assignment
  property_count: 16
  slug: oracle-fusion-assignment
- name: AwardBudgetCreate
  property_count: 4
  slug: oracle-fusion-award-budget-create
- name: AwardBudget
  property_count: 8
  slug: oracle-fusion-award-budget
- name: AwardCreate
  property_count: 8
  slug: oracle-fusion-award-create
- name: Award
  property_count: 12
  slug: oracle-fusion-award
- name: AwardBudget
  property_count: 8
  slug: oracle-fusion-awardbudget
- name: AwardBudgetCreate
  property_count: 4
  slug: oracle-fusion-awardbudgetcreate
- name: AwardCreate
  property_count: 8
  slug: oracle-fusion-awardcreate
- name: BankAccount
  property_count: 9
  slug: oracle-fusion-bank-account
- name: BankAccountTransferCreate
  property_count: 5
  slug: oracle-fusion-bank-account-transfer-create
- name: BankAccountTransfer
  property_count: 7
  slug: oracle-fusion-bank-account-transfer
- name: BankAccount
  property_count: 9
  slug: oracle-fusion-bankaccount
- name: BankAccountTransfer
  property_count: 7
  slug: oracle-fusion-bankaccounttransfer
- name: BankAccountTransferCreate
  property_count: 5
  slug: oracle-fusion-bankaccounttransfercreate
- name: BudgetTransactionCreate
  property_count: 6
  slug: oracle-fusion-budget-transaction-create
- name: BudgetTransaction
  property_count: 8
  slug: oracle-fusion-budget-transaction
- name: BudgetTransaction
  property_count: 8
  slug: oracle-fusion-budgettransaction
- name: BudgetTransactionCreate
  property_count: 6
  slug: oracle-fusion-budgettransactioncreate
- name: CallbackSubscriptionRequest
  property_count: 7
  slug: oracle-fusion-callback-subscription-request
- name: Candidate
  property_count: 10
  slug: oracle-fusion-candidate
- name: ChangeOrderCreate
  property_count: 4
  slug: oracle-fusion-change-order-create
- name: ChangeOrder
  property_count: 10
  slug: oracle-fusion-change-order
- name: ChangeOrder
  property_count: 10
  slug: oracle-fusion-changeorder
- name: ChangeOrderCreate
  property_count: 4
  slug: oracle-fusion-changeordercreate
- name: CommonLookupCreate
  property_count: 3
  slug: oracle-fusion-common-lookup-create
- name: CommonLookup
  property_count: 5
  slug: oracle-fusion-common-lookup
- name: CommonLookup
  property_count: 5
  slug: oracle-fusion-commonlookup
- name: CommonLookupCreate
  property_count: 3
  slug: oracle-fusion-commonlookupcreate
- name: ContactCreate
  property_count: 7
  slug: oracle-fusion-contact-create
- name: Contact
  property_count: 13
  slug: oracle-fusion-contact
- name: ContactCreate
  property_count: 7
  slug: oracle-fusion-contactcreate
- name: CurrencyRate
  property_count: 6
  slug: oracle-fusion-currency-rate
- name: CurrencyRate
  property_count: 6
  slug: oracle-fusion-currencyrate
- name: DataSliceImport
  property_count: 4
  slug: oracle-fusion-data-slice-import
- name: DataSliceRequest
  property_count: 2
  slug: oracle-fusion-data-slice-request
- name: DataSliceResponse
  property_count: 2
  slug: oracle-fusion-data-slice-response
- name: DataSliceImport
  property_count: 4
  slug: oracle-fusion-datasliceimport
- name: DataSliceRequest
  property_count: 2
  slug: oracle-fusion-dataslicerequest
- name: DataSliceResponse
  property_count: 2
  slug: oracle-fusion-datasliceresponse
- name: DeliverableCreate
  property_count: 3
  slug: oracle-fusion-deliverable-create
- name: Deliverable
  property_count: 7
  slug: oracle-fusion-deliverable
- name: DeliverableCreate
  property_count: 3
  slug: oracle-fusion-deliverablecreate
- name: DimensionMember
  property_count: 6
  slug: oracle-fusion-dimension-member
- name: Dimension
  property_count: 3
  slug: oracle-fusion-dimension
- name: DimensionMember
  property_count: 6
  slug: oracle-fusion-dimensionmember
- name: Employee
  property_count: 13
  slug: oracle-fusion-employee
- name: ErpIntegrationRequest
  property_count: 6
  slug: oracle-fusion-erp-integration-request
- name: ErpIntegrationResponse
  property_count: 4
  slug: oracle-fusion-erp-integration-response
- name: ErpIntegrationRequest
  property_count: 6
  slug: oracle-fusion-erpintegrationrequest
- name: ErpIntegrationResponse
  property_count: 4
  slug: oracle-fusion-erpintegrationresponse
- name: ErrorResponse
  property_count: 4
  slug: oracle-fusion-errorresponse
- name: ExecutionStatusBody
  property_count: 3
  slug: oracle-fusion-execution-status-body
- name: ExpenditureType
  property_count: 7
  slug: oracle-fusion-expenditure-type
- name: ExpenditureType
  property_count: 7
  slug: oracle-fusion-expendituretype
- name: ExpenseReportCreate
  property_count: 4
  slug: oracle-fusion-expense-report-create
- name: ExpenseReport
  property_count: 13
  slug: oracle-fusion-expense-report
- name: ExpenseReport
  property_count: 13
  slug: oracle-fusion-expensereport
- name: ExpenseReportCreate
  property_count: 4
  slug: oracle-fusion-expensereportcreate
- name: Feature
  property_count: 4
  slug: oracle-fusion-feature
- name: File
  property_count: 5
  slug: oracle-fusion-file
- name: FinancialProjectPlanCreate
  property_count: 4
  slug: oracle-fusion-financial-project-plan-create
- name: FinancialProjectPlan
  property_count: 10
  slug: oracle-fusion-financial-project-plan
- name: FinancialProjectPlan
  property_count: 10
  slug: oracle-fusion-financialprojectplan
- name: FinancialProjectPlanCreate
  property_count: 4
  slug: oracle-fusion-financialprojectplancreate
- name: InventoryTransactionCreate
  property_count: 9
  slug: oracle-fusion-inventory-transaction-create
- name: InventoryTransaction
  property_count: 8
  slug: oracle-fusion-inventory-transaction
- name: InventoryTransaction
  property_count: 8
  slug: oracle-fusion-inventorytransaction
- name: InventoryTransactionCreate
  property_count: 9
  slug: oracle-fusion-inventorytransactioncreate
- name: InvoiceCreate
  property_count: 12
  slug: oracle-fusion-invoice-create
- name: Oracle Fusion Cloud Invoice
  property_count: 21
  slug: oracle-fusion-invoice
- name: InvoiceUpdate
  property_count: 5
  slug: oracle-fusion-invoice-update
- name: InvoiceCreate
  property_count: 12
  slug: oracle-fusion-invoicecreate
- name: InvoiceUpdate
  property_count: 5
  slug: oracle-fusion-invoiceupdate
- name: Item
  property_count: 13
  slug: oracle-fusion-item
- name: JobRequisition
  property_count: 12
  slug: oracle-fusion-job-requisition
- name: Job
  property_count: 4
  slug: oracle-fusion-job
- name: JobStatus
  property_count: 8
  slug: oracle-fusion-job-status
- name: JobExecute
  property_count: 3
  slug: oracle-fusion-jobexecute
- name: JobRequisition
  property_count: 12
  slug: oracle-fusion-jobrequisition
- name: JobStatus
  property_count: 8
  slug: oracle-fusion-jobstatus
- name: JournalCreate
  property_count: 8
  slug: oracle-fusion-journal-create
- name: Journal
  property_count: 13
  slug: oracle-fusion-journal
- name: JournalCreate
  property_count: 8
  slug: oracle-fusion-journalcreate
- name: LeadCreate
  property_count: 5
  slug: oracle-fusion-lead-create
- name: Lead
  property_count: 11
  slug: oracle-fusion-lead
- name: LeadCreate
  property_count: 5
  slug: oracle-fusion-leadcreate
- name: LearningRecord
  property_count: 10
  slug: oracle-fusion-learning-record
- name: LearningRecord
  property_count: 10
  slug: oracle-fusion-learningrecord
- name: LedgerBalance
  property_count: 11
  slug: oracle-fusion-ledger-balance
- name: LedgerBalance
  property_count: 11
  slug: oracle-fusion-ledgerbalance
- name: LookupCodeCreate
  property_count: 5
  slug: oracle-fusion-lookup-code-create
- name: LookupCode
  property_count: 7
  slug: oracle-fusion-lookup-code
- name: LookupCode
  property_count: 7
  slug: oracle-fusion-lookupcode
- name: LookupCodeCreate
  property_count: 5
  slug: oracle-fusion-lookupcodecreate
- name: OnhandBalance
  property_count: 13
  slug: oracle-fusion-onhand-balance
- name: OnhandBalance
  property_count: 13
  slug: oracle-fusion-onhandbalance
- name: OpportunityCreate
  property_count: 7
  slug: oracle-fusion-opportunity-create
- name: Opportunity
  property_count: 13
  slug: oracle-fusion-opportunity
- name: OpportunityUpdate
  property_count: 6
  slug: oracle-fusion-opportunity-update
- name: OpportunityCreate
  property_count: 7
  slug: oracle-fusion-opportunitycreate
- name: OpportunityUpdate
  property_count: 6
  slug: oracle-fusion-opportunityupdate
- name: Payment
  property_count: 10
  slug: oracle-fusion-payment
- name: PayrollResult
  property_count: 13
  slug: oracle-fusion-payroll-result
- name: PayrollResult
  property_count: 13
  slug: oracle-fusion-payrollresult
- name: PeriodStatus
  property_count: 6
  slug: oracle-fusion-period-status
- name: PeriodStatus
  property_count: 6
  slug: oracle-fusion-periodstatus
- name: PersonCreate
  property_count: 4
  slug: oracle-fusion-person-create
- name: Person
  property_count: 7
  slug: oracle-fusion-person
- name: PersonCreate
  property_count: 4
  slug: oracle-fusion-personcreate
- name: ProjectCreate
  property_count: 10
  slug: oracle-fusion-project-create
- name: Project
  property_count: 14
  slug: oracle-fusion-project
- name: ProjectTaskCreate
  property_count: 6
  slug: oracle-fusion-project-task-create
- name: ProjectTask
  property_count: 13
  slug: oracle-fusion-project-task
- name: ProjectUpdate
  property_count: 5
  slug: oracle-fusion-project-update
- name: ProjectCreate
  property_count: 10
  slug: oracle-fusion-projectcreate
- name: ProjectTask
  property_count: 13
  slug: oracle-fusion-projecttask
- name: ProjectTaskCreate
  property_count: 6
  slug: oracle-fusion-projecttaskcreate
- name: ProjectUpdate
  property_count: 5
  slug: oracle-fusion-projectupdate
- name: PurchaseOrderCreate
  property_count: 7
  slug: oracle-fusion-purchase-order-create
- name: PurchaseOrder
  property_count: 15
  slug: oracle-fusion-purchase-order
- name: PurchaseOrderUpdate
  property_count: 2
  slug: oracle-fusion-purchase-order-update
- name: PurchaseOrder
  property_count: 15
  slug: oracle-fusion-purchaseorder
- name: PurchaseOrderCreate
  property_count: 7
  slug: oracle-fusion-purchaseordercreate
- name: PurchaseOrderUpdate
  property_count: 2
  slug: oracle-fusion-purchaseorderupdate
- name: ReceivablesInvoiceCreate
  property_count: 9
  slug: oracle-fusion-receivables-invoice-create
- name: ReceivablesInvoice
  property_count: 14
  slug: oracle-fusion-receivables-invoice
- name: ReceivablesInvoice
  property_count: 14
  slug: oracle-fusion-receivablesinvoice
- name: ReceivablesInvoiceCreate
  property_count: 9
  slug: oracle-fusion-receivablesinvoicecreate
- name: RequestDetails
  property_count: 80
  slug: oracle-fusion-request-details
- name: RequestSubmissionBody
  property_count: 17
  slug: oracle-fusion-request-submission-body
- name: Role
  property_count: 4
  slug: oracle-fusion-role
- name: RoleUpdate
  property_count: 2
  slug: oracle-fusion-role-update
- name: RoleUpdate
  property_count: 2
  slug: oracle-fusion-roleupdate
- name: Salary
  property_count: 11
  slug: oracle-fusion-salary
- name: SalesOrderCreate
  property_count: 7
  slug: oracle-fusion-sales-order-create
- name: Oracle Fusion Cloud Sales Order
  property_count: 16
  slug: oracle-fusion-sales-order
- name: SalesOrderUpdate
  property_count: 2
  slug: oracle-fusion-sales-order-update
- name: SalesOrder
  property_count: 14
  slug: oracle-fusion-salesorder
- name: SalesOrderCreate
  property_count: 7
  slug: oracle-fusion-salesordercreate
- name: SalesOrderUpdate
  property_count: 2
  slug: oracle-fusion-salesorderupdate
- name: ScheduledRequest
  property_count: 7
  slug: oracle-fusion-scheduled-request
- name: ScheduledRequestSubmit
  property_count: 4
  slug: oracle-fusion-scheduled-request-submit
- name: ScheduledRequest
  property_count: 7
  slug: oracle-fusion-scheduledrequest
- name: ScheduledRequestSubmit
  property_count: 4
  slug: oracle-fusion-scheduledrequestsubmit
- name: ServiceRequestCreate
  property_count: 8
  slug: oracle-fusion-service-request-create
- name: ServiceRequest
  property_count: 15
  slug: oracle-fusion-service-request
- name: ServiceRequestUpdate
  property_count: 5
  slug: oracle-fusion-service-request-update
- name: ServiceRequest
  property_count: 15
  slug: oracle-fusion-servicerequest
- name: ServiceRequestCreate
  property_count: 8
  slug: oracle-fusion-servicerequestcreate
- name: ServiceRequestUpdate
  property_count: 5
  slug: oracle-fusion-servicerequestupdate
- name: Shipment
  property_count: 13
  slug: oracle-fusion-shipment
- name: Snapshot
  property_count: 4
  slug: oracle-fusion-snapshot
- name: StandardReceiptCreate
  property_count: 8
  slug: oracle-fusion-standard-receipt-create
- name: StandardReceipt
  property_count: 10
  slug: oracle-fusion-standard-receipt
- name: StandardReceipt
  property_count: 10
  slug: oracle-fusion-standardreceipt
- name: StandardReceiptCreate
  property_count: 8
  slug: oracle-fusion-standardreceiptcreate
- name: SupplierCreate
  property_count: 8
  slug: oracle-fusion-supplier-create
- name: Supplier
  property_count: 14
  slug: oracle-fusion-supplier
- name: SupplierCreate
  property_count: 8
  slug: oracle-fusion-suppliercreate
- name: TalentProfile
  property_count: 6
  slug: oracle-fusion-talent-profile
- name: TalentProfile
  property_count: 6
  slug: oracle-fusion-talentprofile
- name: TaskAction
  property_count: 3
  slug: oracle-fusion-task-action
- name: Task
  property_count: 46
  slug: oracle-fusion-task
- name: TaskAction
  property_count: 3
  slug: oracle-fusion-taskaction
- name: Users-item
  property_count: 11
  slug: oracle-fusion-users-item
- name: WorkOrderCreate
  property_count: 7
  slug: oracle-fusion-work-order-create
- name: WorkOrder
  property_count: 14
  slug: oracle-fusion-work-order
- name: WorkerCreate
  property_count: 7
  slug: oracle-fusion-worker-create
- name: Oracle Fusion Cloud Worker
  property_count: 17
  slug: oracle-fusion-worker
- name: WorkerUpdate
  property_count: 5
  slug: oracle-fusion-worker-update
- name: WorkerCreate
  property_count: 7
  slug: oracle-fusion-workercreate
- name: WorkerUpdate
  property_count: 5
  slug: oracle-fusion-workerupdate
- name: WorkflowTask
  property_count: 9
  slug: oracle-fusion-workflow-task
- name: WorkflowTask
  property_count: 9
  slug: oracle-fusion-workflowtask
- name: WorkOrder
  property_count: 14
  slug: oracle-fusion-workorder
- name: WorkOrderCreate
  property_count: 7
  slug: oracle-fusion-workordercreate
json_structures:
- name: Oracle Fusion Cloud Applications Structure
  property_count: 0
  slug: oracle-fusion-structure
jsonld:
- class_count: 0
  name: Oracle Fusion Context
  property_count: 12
  slug: oracle-fusion-context
layout: provider
modified: '2026-09-16'
name: Oracle Fusion Cloud Applications
nav: Providers
network: true
overview: 'Oracle Fusion Cloud Applications publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 173 APIs, including Absences API, Access Groups API, Accounts API, and 170 more. Tagged areas include Cloud, Customer Experience, Enterprise, EPM, and ERP.


  The Oracle Fusion Cloud Applications catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Oracle Fusion Cloud Applications'' developer surface includes changelog, pricing, documentation, authentication, developer portal, support, getting-started guide, and 39 more developer resources.'
plans:
- name: Oracle Fusion Cloud Applications Plans Pricing
  plan_count: 2
  slug: oracle-fusion-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Oracle Fusion Cloud Applications Rate Limits
  slug: oracle-fusion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Oracle Fusion Cloud Applications — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: oracle-fusion-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Oracle Fusion Cloud Applications API Rules
  rule_count: 64
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 14
  slug: oracle-fusion-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.15
      facet: regulatory
      mean: 18.8
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.54
  coverage:
    artifact_dirs: 37
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 54.0
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 30.1
      derived: 0
      marker_coverage: 0.0
      total: 173
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/oracle-fusion/oracle-fusion-2026-06-20T191134.png
security:
- kind: authentication
  name: Oracle Fusion Cloud Applications Authentication
  slug: oracle-fusion-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Oracle Fusion Cloud Applications Domain Security
  slug: oracle-fusion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oracle-fusion
tags:
- Cloud
- Customer Experience
- Enterprise
- EPM
- ERP
- HCM
- Project Management
- REST API
- Software-as-a-Service
- SCM
website: https://www.oracle.com/applications/
---
