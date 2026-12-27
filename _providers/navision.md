---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Microsoft Dynamics NAV Agentic Access
  operation_count: 108
  slug: navision-agentic-access
  summary_line: 108 operations · 48 acting
api_count: 3
apis:
- description: SOAP-based web services for legacy integrations and business logic operations in Dynamics NAV. Exposes pages and codeunits with built-in CRUD operations and supports extension codeunits for custom ope
  name: Dynamics NAV SOAP Web Services
  slug: dynamics-nav-soap-web-services
- description: RESTful web services layer for Business Central that provides the preferred integration method. Includes built-in APIs, custom API pages and queries, and supports both on-premises and cloud deployment
  name: Business Central REST API Web Services
  slug: business-central-rest-api-web-services
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage general ledger accounts
  name: Microsoft Dynamics NAV Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List general ledger accounts
    question: What general ledger accounts exist in my company?
  - id: getAccount
    intent: Get a general ledger account
    question: How do I look up one general ledger account by ID?
  - id: listGeneralLedgerEntries
    intent: List general ledger entries
    question: Where can I see the journal entries posted to the general ledger?
  phrasing_ops: 3
  slug: navision-accounts-api
- baseURL: https://api.businesscentral.dynamics.com/admin/v2.28
  baseurl_source: declared
  description: Manage installed applications
  name: Microsoft Dynamics NAV App Management API
  phrasing_intents:
  - id: listInstalledApps
    intent: List apps installed in an environment
    question: Which apps are installed in my sandbox environment?
  - id: updateApp
    intent: Update an app to a newer version
    question: How do I upgrade an app to a newer version?
  - id: installApp
    intent: Install an app in an environment
    question: How do I install a new app into an environment?
  - id: uninstallApp
    intent: Uninstall an app from an environment
    question: How do I remove an app from an environment?
  phrasing_ops: 4
  slug: navision-app-management-api
- baseURL: https://api.businesscentral.dynamics.com/admin/v2.28
  baseurl_source: declared
  description: Query available application versions and countries
  name: Microsoft Dynamics NAV Available Applications API
  phrasing_intents:
  - id: listAvailableCountries
    intent: List countries where environments can be created
    question: Which countries can I create a Business Central environment in?
  - id: listAvailableVersions
    intent: List application versions available for an app family
    question: Which versions of the Business Central app are available?
  phrasing_ops: 2
  slug: navision-available-applications-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/microsoft/automation/v2.0
  baseurl_source: declared
  description: Manage RapidStart configuration packages
  name: Microsoft Dynamics NAV Configuration Packages API
  phrasing_intents:
  - id: listConfigurationPackages
    intent: List RapidStart configuration packages
    question: Which RapidStart configuration packages are available for my company?
  - id: createConfigurationPackage
    intent: Create a RapidStart configuration package
    question: How do I create a new configuration package for RapidStart?
  - id: uploadConfigurationPackageFile
    intent: Upload a RapidStart package file
    question: How do I upload the file content of a configuration package?
  - id: importConfigurationPackage
    intent: Import a RapidStart configuration package
    question: How do I import a RapidStart package after uploading its file?
  - id: applyConfigurationPackage
    intent: Apply a RapidStart configuration package
    question: How do I apply a RapidStart package to a company?
  phrasing_ops: 5
  slug: navision-configuration-packages-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage country and region codes
  name: Microsoft Dynamics NAV Countries/Regions API
  phrasing_intents:
  - id: listCountriesRegions
    intent: List countries and regions
    question: Which countries and regions are set up in my company?
  phrasing_ops: 1
  slug: navision-countries-regions-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage currencies and exchange rates
  name: Microsoft Dynamics NAV Currency API
  phrasing_intents:
  - id: listCurrencies
    intent: List currencies in a company
    question: Which currencies are set up in my company?
  phrasing_ops: 1
  slug: navision-currency-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage customer payment journals
  name: Microsoft Dynamics NAV Customer Payments API
  phrasing_intents:
  - id: listCustomerPaymentJournals
    intent: List customer payment journals
    question: Which journals have I posted for customer payments?
  phrasing_ops: 1
  slug: navision-customer-payments-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage customer records
  name: Microsoft Dynamics NAV Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers in a company
    question: Which customers are set up in a particular company?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to a company in Business Central?
  - id: getCustomer
    intent: Get a customer
    question: What are the details of one customer?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's email or blocked status?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer from a company?
  phrasing_ops: 5
  slug: navision-customers-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage dimensions and dimension values
  name: Microsoft Dynamics NAV Dimensions API
  phrasing_intents:
  - id: listDimensions
    intent: List dimensions
    question: What dimensions are set up in my company?
  phrasing_ops: 1
  slug: navision-dimensions-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage employee records
  name: Microsoft Dynamics NAV Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees
    question: Who are the employees in my company?
  phrasing_ops: 1
  slug: navision-employees-api
- baseURL: https://api.businesscentral.dynamics.com/admin/v2.28
  baseurl_source: declared
  description: View and track environment operations
  name: Microsoft Dynamics NAV Environment Operations API
  phrasing_intents:
  - id: listEnvironmentOperations
    intent: List operations on one environment
    question: What operations have been run on a specific sandbox environment?
  - id: listAllEnvironmentOperations
    intent: List operations across all environments
    question: Which operations have happened across every environment in an application family?
  phrasing_ops: 2
  slug: navision-environment-operations-api
- baseURL: https://api.businesscentral.dynamics.com/admin/v2.28
  baseurl_source: declared
  description: Manage environment settings and configuration
  name: Microsoft Dynamics NAV Environment Settings API
  phrasing_intents:
  - id: getEnvironmentSettings
    intent: Get an environment's settings
    question: What settings are configured for my sandbox environment?
  - id: setAppInsightsKey
    intent: Set an Application Insights key for an environment
    question: How do I send an environment's telemetry to Application Insights?
  phrasing_ops: 2
  slug: navision-environment-settings-api
- baseURL: https://api.businesscentral.dynamics.com/admin/v2.28
  baseurl_source: declared
  description: Manage Business Central environments
  name: Microsoft Dynamics NAV Environments API
  phrasing_intents:
  - id: listAllEnvironments
    intent: List all environments in the tenant
    question: Which production and sandbox environments exist across my whole tenant?
  - id: listEnvironments
    intent: List environments for one application family
    question: What environments exist for the BusinessCentral application family?
  - id: getEnvironment
    intent: Get an environment's properties
    question: What are the properties of a specific environment?
  - id: createEnvironment
    intent: Create a new environment
    question: How do I create a new sandbox environment for testing?
  - id: deleteEnvironment
    intent: Delete an environment (soft delete)
    question: How do I delete an environment I no longer need?
  - id: copyEnvironment
    intent: Copy an environment's data to a new environment
    question: How do I copy an existing environment's data into a new environment?
  - id: renameEnvironment
    intent: Rename an environment
    question: How do I rename an existing environment?
  - id: restoreEnvironment
    intent: Restore an environment from a point in time
    question: How do I restore an environment to a point in time?
  phrasing_ops: 10
  slug: navision-environments-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/microsoft/automation/v2.0
  baseurl_source: declared
  description: Monitor extension installation progress
  name: Microsoft Dynamics NAV Extension Deployment Status API
  phrasing_intents:
  - id: listExtensionDeploymentStatuses
    intent: List extension deployment statuses
    question: Which extensions are currently being deployed in my company?
  phrasing_ops: 1
  slug: navision-extension-deployment-status-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/microsoft/automation/v2.0
  baseurl_source: declared
  description: Upload and install per-tenant extensions
  name: Microsoft Dynamics NAV Extension Upload API
  phrasing_intents:
  - id: createExtensionUpload
    intent: Start uploading a per-tenant extension
    question: How do I begin uploading a per-tenant extension to a company?
  - id: uploadExtensionFile
    intent: Upload the per-tenant extension file
    question: How do I upload the actual extension file to an upload record?
  - id: installUploadedExtension
    intent: Install a per-tenant extension
    question: How do I install a per-tenant extension I already uploaded?
  phrasing_ops: 3
  slug: navision-extension-upload-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/microsoft/automation/v2.0
  baseurl_source: declared
  description: Manage installed extensions
  name: Microsoft Dynamics NAV Extensions API
  phrasing_intents:
  - id: listExtensions
    intent: List extensions published to a tenant
    question: Which extensions are published to my tenant?
  - id: installExtension
    intent: Install a published extension
    question: How do I install a published extension on a company?
  - id: uninstallExtension
    intent: Uninstall an extension from a company
    question: How do I uninstall an extension from a company without losing its data?
  - id: uninstallAndDeleteExtensionData
    intent: Uninstall an extension and delete its data
    question: Is there a way to remove an extension and all of its data at once?
  - id: unpublishExtension
    intent: Unpublish an uninstalled extension
    question: How do I remove an extension from the tenant after uninstalling it?
  phrasing_ops: 5
  slug: navision-extensions-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/microsoft/automation/v2.0
  baseurl_source: declared
  description: Manage feature flags
  name: Microsoft Dynamics NAV Features API
  phrasing_intents:
  - id: listFeatures
    intent: List features available in feature management
    question: Which features can I activate in a company's feature management?
  - id: activateFeature
    intent: Activate a feature in feature management
    question: How do I turn on a feature in feature management?
  - id: deactivateFeature
    intent: Deactivate a feature in feature management
    question: How do I turn off a feature in feature management?
  phrasing_ops: 3
  slug: navision-features-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage item categories
  name: Microsoft Dynamics NAV Item Categories API
  phrasing_intents:
  - id: listItemCategories
    intent: List item categories
    question: What item categories exist for my inventory?
  phrasing_ops: 1
  slug: navision-item-categories-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage inventory items
  name: Microsoft Dynamics NAV Items API
  phrasing_intents:
  - id: listItems
    intent: List items in a company
    question: What items are set up in my company?
  - id: createItem
    intent: Create an item
    question: How do I add a new item to a company?
  - id: getItem
    intent: Get an item
    question: How do I look up one item by ID?
  - id: updateItem
    intent: Update an item
    question: How do I change an item's price or category?
  - id: deleteItem
    intent: Delete an item
    question: How do I delete an item?
  phrasing_ops: 5
  slug: navision-items-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage general journals and journal lines
  name: Microsoft Dynamics NAV Journals API
  phrasing_intents:
  - id: listJournals
    intent: List journals in a company
    question: What journals exist in a company?
  - id: createJournal
    intent: Create a journal
    question: How do I create a new journal in a company?
  - id: listJournalLines
    intent: List lines of a journal
    question: What entries are in a journal?
  phrasing_ops: 3
  slug: navision-journals-api
- baseURL: https://api.businesscentral.dynamics.com/admin/v2.28
  baseurl_source: declared
  description: Manage administrative notifications
  name: Microsoft Dynamics NAV Notifications API
  phrasing_intents:
  - id: listNotificationRecipients
    intent: List an environment's notification recipients
    question: Who receives notifications for a Business Central environment?
  - id: addNotificationRecipient
    intent: Add an email recipient for environment notifications
    question: How do I add an email address so someone gets notified of environment issues?
  phrasing_ops: 2
  slug: navision-notifications-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage payment methods
  name: Microsoft Dynamics NAV Payment Methods API
  phrasing_intents:
  - id: listPaymentMethods
    intent: List payment methods
    question: What payment methods are set up for a customer?
  phrasing_ops: 1
  slug: navision-payment-methods-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage payment terms
  name: Microsoft Dynamics NAV Payment Terms API
  phrasing_intents:
  - id: listPaymentTerms
    intent: List payment terms
    question: What payment terms are available for customers?
  phrasing_ops: 1
  slug: navision-payment-terms-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/microsoft/automation/v2.0
  baseurl_source: declared
  description: Manage permission sets and user permissions
  name: Microsoft Dynamics NAV Permission Sets API
  phrasing_intents:
  - id: listUserPermissions
    intent: List the permission sets assigned to a user
    question: Which permission sets has a particular user been given?
  - id: createUserPermission
    intent: Assign a permission set to a user
    question: How do I give a user a specific role in Business Central?
  - id: listPermissionSets
    intent: List available permission sets
    question: What permission sets are available to assign to users?
  phrasing_ops: 3
  slug: navision-permission-sets-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/microsoft/automation/v2.0
  baseurl_source: declared
  description: Manage user profiles
  name: Microsoft Dynamics NAV Profiles API
  phrasing_intents:
  - id: listProfiles
    intent: List user profiles in a company
    question: Which user profiles exist in a company?
  phrasing_ops: 1
  slug: navision-profiles-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage purchase invoices and lines
  name: Microsoft Dynamics NAV Purchase Invoices API
  phrasing_intents:
  - id: listPurchaseInvoices
    intent: List purchase invoices
    question: Which purchase invoices have I raised in Business Central?
  - id: createPurchaseInvoice
    intent: Create a purchase invoice
    question: How do I raise a purchase invoice for a vendor?
  phrasing_ops: 2
  slug: navision-purchase-invoices-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage purchase orders and lines
  name: Microsoft Dynamics NAV Purchase Orders API
  phrasing_intents:
  - id: listPurchaseOrders
    intent: List purchase orders
    question: Which purchase orders have been raised in my company?
  - id: createPurchaseOrder
    intent: Create a purchase order
    question: How do I raise a purchase order for a vendor?
  - id: getPurchaseOrder
    intent: Get a purchase order
    question: What are the details of one purchase order?
  - id: updatePurchaseOrder
    intent: Update a purchase order
    question: How do I change the vendor on an existing purchase order?
  - id: deletePurchaseOrder
    intent: Delete a purchase order
    question: Can I delete a purchase order I no longer need?
  - id: listPurchaseOrderLines
    intent: List lines on a purchase order
    question: Which items are on a purchase order?
  phrasing_ops: 6
  slug: navision-purchase-orders-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage sales invoices and lines
  name: Microsoft Dynamics NAV Sales Invoices API
  phrasing_intents:
  - id: listSalesInvoices
    intent: List a company's sales invoices
    question: Which sales invoices have I issued in a company?
  - id: createSalesInvoice
    intent: Create a sales invoice
    question: How do I create a sales invoice for a customer?
  phrasing_ops: 2
  slug: navision-sales-invoices-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage sales orders and lines
  name: Microsoft Dynamics NAV Sales Orders API
  phrasing_intents:
  - id: listSalesOrders
    intent: List a company's sales orders
    question: Which sales orders have been created in my company?
  - id: createSalesOrder
    intent: Create a sales order
    question: How do I create a new sales order for a customer?
  - id: getSalesOrder
    intent: Get a sales order
    question: What is the status of a specific sales order?
  - id: updateSalesOrder
    intent: Update a sales order
    question: How do I change the delivery date on an existing sales order?
  - id: deleteSalesOrder
    intent: Delete a sales order
    question: How do I delete a sales order?
  - id: listSalesOrderLines
    intent: List the lines of a sales order
    question: What items are on a particular sales order?
  phrasing_ops: 6
  slug: navision-sales-orders-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/microsoft/automation/v2.0
  baseurl_source: declared
  description: View scheduled background jobs
  name: Microsoft Dynamics NAV Scheduled Jobs API
  phrasing_intents:
  - id: listScheduledJobs
    intent: List scheduled background jobs
    question: Which background jobs are scheduled in my company?
  phrasing_ops: 1
  slug: navision-scheduled-jobs-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/microsoft/automation/v2.0
  baseurl_source: declared
  description: Manage security groups
  name: Microsoft Dynamics NAV Security Groups API
  phrasing_intents:
  - id: listSecurityGroups
    intent: List security groups in a company
    question: Which security groups exist in a Business Central company?
  phrasing_ops: 1
  slug: navision-security-groups-api
- baseURL: https://api.businesscentral.dynamics.com/admin/v2.28
  baseurl_source: declared
  description: View storage usage and quotas
  name: Microsoft Dynamics NAV Storage API
  phrasing_intents:
  - id: getEnvironmentStorage
    intent: Get storage used by one environment
    question: How much storage is my sandbox environment using?
  - id: getAllEnvironmentsStorage
    intent: Get storage usage for all environments
    question: What is the total storage used across every environment?
  - id: getQuotas
    intent: Get allowed storage quotas
    question: What are the maximum storage quotas for my environments?
  phrasing_ops: 3
  slug: navision-storage-api
- baseURL: https://api.businesscentral.dynamics.com/admin/v2.28
  baseurl_source: declared
  description: Manage support settings
  name: Microsoft Dynamics NAV Support Settings API
  phrasing_intents:
  - id: getSupportSettings
    intent: Get an environment's support contact settings
    question: Who is the support contact for a production environment?
  phrasing_ops: 1
  slug: navision-support-settings-api
- baseURL: https://api.businesscentral.dynamics.com/admin/v2.28
  baseurl_source: declared
  description: Manage environment updates
  name: Microsoft Dynamics NAV Update Management API
  phrasing_intents:
  - id: setUpdateSettings
    intent: Set the update window for an environment
    question: How do I schedule a maintenance window for a sandbox environment?
  - id: getScheduledUpgrade
    intent: Check whether an environment has a scheduled upgrade
    question: Is there a pending upgrade scheduled for my production environment?
  phrasing_ops: 2
  slug: navision-update-management-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/microsoft/automation/v2.0
  baseurl_source: declared
  description: Manage Business Central users
  name: Microsoft Dynamics NAV Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in a company
    question: Who are the users set up in a Business Central company?
  - id: getUser
    intent: Get a user by security ID
    question: How do I look up one user's details by their security ID?
  - id: updateUser
    intent: Update a user's properties
    question: How do I change a user's state or expiry date?
  - id: getNewUsersFromOffice365
    intent: Sync new Office 365 users (synchronous)
    question: How do I pull new users from Office 365 into a company right away?
  - id: getNewUsersFromOffice365Async
    intent: Schedule Office 365 user sync
    question: Can I schedule an Office 365 user sync to run in the background?
  phrasing_ops: 5
  slug: navision-users-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage vendor payment journals
  name: Microsoft Dynamics NAV Vendor Payments API
  phrasing_intents:
  - id: listVendorPaymentJournals
    intent: List vendor payment journals
    question: Which payment journals have vendors paid?
  phrasing_ops: 1
  slug: navision-vendor-payments-api
- baseURL: https://api.businesscentral.dynamics.com/v2.0/{environment}/api/v2.0
  baseurl_source: declared
  description: Manage vendor records
  name: Microsoft Dynamics NAV Vendors API
  phrasing_intents:
  - id: listVendors
    intent: List vendors in a company
    question: Which vendors are set up in my company?
  - id: createVendor
    intent: Create a vendor
    question: How do I add a new vendor to my company?
  - id: getVendor
    intent: Get a vendor
    question: What are the details of one vendor?
  - id: updateVendor
    intent: Update a vendor
    question: How do I change a vendor's address or email?
  - id: deleteVendor
    intent: Delete a vendor
    question: How do I remove a vendor from my company?
  phrasing_ops: 5
  slug: navision-vendors-api
- baseURL: https://{server}:{port}/{instance}/WS/{company}/
  baseurl_source: declared
  description: Manage automation companies
  name: Microsoft Dynamics NAV Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies available for automation
    question: Which companies can I automate setup for in Business Central?
  - id: listAutomationCompanies
    intent: List automation companies
    question: What automation companies exist in a tenant?
  - id: createAutomationCompany
    intent: Create a company in a tenant
    question: How do I create a new company in a Business Central tenant?
  - id: getAutomationCompany
    intent: Get an automation company
    question: Can I look up one automation company by ID?
  - id: updateAutomationCompany
    intent: Rename an automation company
    question: Can I rename an automation company?
  - id: deleteAutomationCompany
    intent: Delete a company from a tenant
    question: How do I remove a company from my tenant?
  phrasing_ops: 6
  slug: navision-companies-api
arazzos:
- description: Create a general journal in a company and read back its line collection.
  name: Business Central Create a Journal and Read Its Lines
  slug: navision-create-journal-and-read-lines-workflow
- description: Resolve a vendor by number, draft a purchase invoice, and confirm it landed.
  name: Business Central Create a Purchase Invoice for a Vendor
  slug: navision-create-purchase-invoice-for-vendor-workflow
- description: Resolve a vendor by number, open a purchase order for them, and read its lines.
  name: Business Central Create a Purchase Order for a Vendor
  slug: navision-create-purchase-order-for-vendor-workflow
- description: Resolve a customer by number, draft a sales invoice, and verify it by id.
  name: Business Central Create a Sales Invoice for a Customer
  slug: navision-create-sales-invoice-for-customer-workflow
- description: Resolve a customer by number, open a sales order for them, and read its lines.
  name: Business Central Create a Sales Order for a Customer
  slug: navision-create-sales-order-for-customer-workflow
- description: Resolve the working company, create a customer, and confirm it persisted.
  name: Business Central Onboard a Customer
  slug: navision-onboard-customer-workflow
- description: Resolve the working company, create a vendor, and confirm it persisted.
  name: Business Central Onboard a Vendor
  slug: navision-onboard-vendor-workflow
- description: Find an item by number and update it if it exists, otherwise create it.
  name: Business Central Upsert an Item
  slug: navision-upsert-item-workflow
artifact_total: 558
collections:
- collection_type: postman
  name: Business Central Administration Center API
  slug: postman-admin-center-api
- collection_type: postman
  name: Business Central Automation API v2.0
  slug: postman-automation-api
- collection_type: postman
  name: Dynamics 365 Business Central API v2.0
  slug: postman-business-central-api-v2
- collection_type: open
  name: Business Central Administration Center API
  slug: open-admin-center-api
- collection_type: open
  name: Business Central Automation API v2.0
  slug: open-automation-api
- collection_type: open
  name: Dynamics 365 Business Central API v2.0
  slug: open-business-central-api-v2
- collection_type: open
  name: Business Central Administration Center Accounts API
  slug: open-navision-accounts-api
- collection_type: open
  name: Business Central Administration Center Accounts App Management API
  slug: open-navision-app-management-api
- collection_type: open
  name: Business Central Administration Center Accounts Available Applications API
  slug: open-navision-available-applications-api
- collection_type: open
  name: Business Central Administration Center Accounts Companies API
  slug: open-navision-companies-api
- collection_type: open
  name: Business Central Administration Center Accounts Configuration Packages API
  slug: open-navision-configuration-packages-api
- collection_type: open
  name: Business Central Administration Center Accounts Countries/Regions API
  slug: open-navision-countries-regions-api
- collection_type: open
  name: Business Central Administration Center Accounts Currency API
  slug: open-navision-currency-api
- collection_type: open
  name: Business Central Administration Center Accounts Customer Payments API
  slug: open-navision-customer-payments-api
- collection_type: open
  name: Business Central Administration Center Accounts Customers API
  slug: open-navision-customers-api
- collection_type: open
  name: Business Central Administration Center Accounts Dimensions API
  slug: open-navision-dimensions-api
- collection_type: open
  name: Business Central Administration Center Accounts Employees API
  slug: open-navision-employees-api
- collection_type: open
  name: Business Central Administration Center Accounts Environment Operations API
  slug: open-navision-environment-operations-api
- collection_type: open
  name: Business Central Administration Center Accounts Environment Settings API
  slug: open-navision-environment-settings-api
- collection_type: open
  name: Business Central Administration Center Accounts Environments API
  slug: open-navision-environments-api
- collection_type: open
  name: Business Central Administration Center Accounts Extension Deployment Status API
  slug: open-navision-extension-deployment-status-api
- collection_type: open
  name: Business Central Administration Center Accounts Extension Upload API
  slug: open-navision-extension-upload-api
- collection_type: open
  name: Business Central Administration Center Accounts Extensions API
  slug: open-navision-extensions-api
- collection_type: open
  name: Business Central Administration Center Accounts Features API
  slug: open-navision-features-api
- collection_type: open
  name: Business Central Administration Center Accounts Item Categories API
  slug: open-navision-item-categories-api
- collection_type: open
  name: Business Central Administration Center Accounts Items API
  slug: open-navision-items-api
- collection_type: open
  name: Business Central Administration Center Accounts Journals API
  slug: open-navision-journals-api
- collection_type: open
  name: Business Central Administration Center Accounts Notifications API
  slug: open-navision-notifications-api
- collection_type: open
  name: Business Central Administration Center Accounts Payment Methods API
  slug: open-navision-payment-methods-api
- collection_type: open
  name: Business Central Administration Center Accounts Payment Terms API
  slug: open-navision-payment-terms-api
- collection_type: open
  name: Business Central Administration Center Accounts Permission Sets API
  slug: open-navision-permission-sets-api
- collection_type: open
  name: Business Central Administration Center Accounts Profiles API
  slug: open-navision-profiles-api
- collection_type: open
  name: Business Central Administration Center Accounts Purchase Invoices API
  slug: open-navision-purchase-invoices-api
- collection_type: open
  name: Business Central Administration Center Accounts Purchase Orders API
  slug: open-navision-purchase-orders-api
- collection_type: open
  name: Business Central Administration Center Accounts Sales Invoices API
  slug: open-navision-sales-invoices-api
- collection_type: open
  name: Business Central Administration Center Accounts Sales Orders API
  slug: open-navision-sales-orders-api
- collection_type: open
  name: Business Central Administration Center Accounts Scheduled Jobs API
  slug: open-navision-scheduled-jobs-api
- collection_type: open
  name: Business Central Administration Center Accounts Security Groups API
  slug: open-navision-security-groups-api
- collection_type: open
  name: Business Central Administration Center Accounts Storage API
  slug: open-navision-storage-api
- collection_type: open
  name: Business Central Administration Center Accounts Support Settings API
  slug: open-navision-support-settings-api
- collection_type: open
  name: Business Central Administration Center Accounts Update Management API
  slug: open-navision-update-management-api
- collection_type: open
  name: Business Central Administration Center Accounts Users API
  slug: open-navision-users-api
- collection_type: open
  name: Business Central Administration Center Accounts Vendor Payments API
  slug: open-navision-vendor-payments-api
- collection_type: open
  name: Business Central Administration Center Accounts Vendors API
  slug: open-navision-vendors-api
common:
- group: operate
  href: https://artifacts.apis.io/navision/changelog/navision-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/navision-changelog.yml
- group: design
  href: https://artifacts.apis.io/navision/conventions/navision-conventions.yml
  title: ''
  type: Conventions
  url: conventions/navision-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-w1
- group: design
  href: https://artifacts.apis.io/navision/lifecycle/navision-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/navision-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/navision/errors/navision-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/navision-error-codes.yml
- group: build
  href: https://artifacts.apis.io/navision/packages/navision-packages.yml
  title: ''
  type: Packages
  url: packages/navision-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us
- group: design
  href: https://artifacts.apis.io/navision/rules/navision-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/navision-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/navision/rules/navision-rules.yml
  title: ''
  type: Spectral
  url: rules/navision-rules.yml
- group: design
  href: https://artifacts.apis.io/navision/rules/navision-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/navision-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/navision/json-ld/navision-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/navision-context.jsonld
- group: design
  href: https://artifacts.apis.io/navision/vocabulary/navision-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/navision-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/navision/data-model/navision-data-model.yml
  title: ''
  type: DataModel
  url: data-model/navision-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/navision/errors/navision-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/navision-problem-types.yml
- group: design
  href: https://artifacts.apis.io/navision/conformance/navision-conformance.yml
  title: ''
  type: Conformance
  url: conformance/navision-conformance.yml
- group: agent
  href: https://artifacts.apis.io/navision/llms/navision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/navision-llms.txt
- group: auth
  href: https://artifacts.apis.io/navision/well-known/navision-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/navision-security.txt
- group: agent
  href: https://artifacts.apis.io/navision/well-known/navision-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/navision-well-known.yml
- group: other
  href: https://artifacts.apis.io/navision/hosts/navision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/navision-hosts.yml
- group: other
  href: https://artifacts.apis.io/navision/vendors/navision-vendors.yml
  title: ''
  type: Vendors
  url: vendors/navision-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: auth
  href: https://artifacts.apis.io/navision/security/navision-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/navision-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/navision/finops/navision-finops.yml
  title: ''
  type: FinOps
  url: finops/navision-finops.yml
- group: operate
  href: https://artifacts.apis.io/navision/rate-limits/navision-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/navision-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/navision/plans/navision-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/navision-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: other
  href: https://artifacts.apis.io/navision/capabilities/navision-capability-edges.yml
  title: Microsoft Dynamics NAV Business Capability Map
  type: CapabilityMap
  url: capabilities/navision-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/christianbraeunlich/d365bc-api-postman/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/christianbraeunlich/d365bc-api-postman/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/navision/agentic-access/navision-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/navision-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/navision/security/navision-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/navision-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/navision/security/navision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navision-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/navision/authentication/navision-authentication.yml
  title: ''
  type: Authentication
  url: authentication/navision-authentication.yml
- group: auth
  href: https://artifacts.apis.io/navision/scopes/navision-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/navision-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-dynamics-nav/overview
- group: design
  href: https://artifacts.apis.io/navision/arazzo/navision-create-journal-and-read-lines-workflow.yml
  title: Business Central Create a Journal and Read Its Lines
  type: Arazzo
  url: arazzo/navision-create-journal-and-read-lines-workflow.yml
- group: design
  href: https://artifacts.apis.io/navision/arazzo/navision-create-purchase-invoice-for-vendor-workflow.yml
  title: Business Central Create a Purchase Invoice for a Vendor
  type: Arazzo
  url: arazzo/navision-create-purchase-invoice-for-vendor-workflow.yml
- group: design
  href: https://artifacts.apis.io/navision/arazzo/navision-create-purchase-order-for-vendor-workflow.yml
  title: Business Central Create a Purchase Order for a Vendor
  type: Arazzo
  url: arazzo/navision-create-purchase-order-for-vendor-workflow.yml
- group: design
  href: https://artifacts.apis.io/navision/arazzo/navision-create-sales-invoice-for-customer-workflow.yml
  title: Business Central Create a Sales Invoice for a Customer
  type: Arazzo
  url: arazzo/navision-create-sales-invoice-for-customer-workflow.yml
- group: design
  href: https://artifacts.apis.io/navision/arazzo/navision-create-sales-order-for-customer-workflow.yml
  title: Business Central Create a Sales Order for a Customer
  type: Arazzo
  url: arazzo/navision-create-sales-order-for-customer-workflow.yml
- group: design
  href: https://artifacts.apis.io/navision/arazzo/navision-onboard-customer-workflow.yml
  title: Business Central Onboard a Customer
  type: Arazzo
  url: arazzo/navision-onboard-customer-workflow.yml
- group: design
  href: https://artifacts.apis.io/navision/arazzo/navision-onboard-vendor-workflow.yml
  title: Business Central Onboard a Vendor
  type: Arazzo
  url: arazzo/navision-onboard-vendor-workflow.yml
- group: design
  href: https://artifacts.apis.io/navision/arazzo/navision-upsert-item-workflow.yml
  title: Business Central Upsert an Item
  type: Arazzo
  url: arazzo/navision-upsert-item-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://dynamics.microsoft.com
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-get-started
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/administration/users-credential-types
- group: company
  title: ''
  type: Blog
  url: https://www.microsoft.com/en-us/dynamics-365/blog/product/dynamics-365-business-central/
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/whatsnew/overview
- group: start
  title: ''
  type: Signup
  url: https://learn.microsoft.com/en-us/dynamics365/business-central/trial-signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/en-us/dynamics-365/products/business-central/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en/dynamics-365/business-applications/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.microsoft
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft/BCApps
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/christianbraeunlich/d365bc-api-postman
- group: operate
  title: ''
  type: RateLimits
  url: https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/api-reference/v2.0/dynamics-rate-limits
- group: build
  title: Go REST Client
  type: SDKs
  url: https://github.com/AgoraIO/agora-rest-client-go
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/customer.json
  title: Customer Schema
  type: JSONSchema
  url: json-schema/customer.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/vendor.json
  title: Vendor Schema
  type: JSONSchema
  url: json-schema/vendor.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/item.json
  title: Item Schema
  type: JSONSchema
  url: json-schema/item.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/sales-order.json
  title: Sales Order Schema
  type: JSONSchema
  url: json-schema/sales-order.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/purchase-order.json
  title: Purchase Order Schema
  type: JSONSchema
  url: json-schema/purchase-order.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/business-central-v2-customer-schema.json
  title: BC v2 Customer Schema
  type: JSONSchema
  url: json-schema/business-central-v2-customer-schema.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/business-central-v2-vendor-schema.json
  title: BC v2 Vendor Schema
  type: JSONSchema
  url: json-schema/business-central-v2-vendor-schema.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/business-central-v2-item-schema.json
  title: BC v2 Item Schema
  type: JSONSchema
  url: json-schema/business-central-v2-item-schema.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/business-central-v2-sales-order-schema.json
  title: BC v2 Sales Order Schema
  type: JSONSchema
  url: json-schema/business-central-v2-sales-order-schema.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/business-central-v2-purchase-order-schema.json
  title: BC v2 Purchase Order Schema
  type: JSONSchema
  url: json-schema/business-central-v2-purchase-order-schema.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/admin-center-environment-schema.json
  title: Admin Center Environment Schema
  type: JSONSchema
  url: json-schema/admin-center-environment-schema.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/admin-center-environment-operation-schema.json
  title: Admin Center Environment Operation Schema
  type: JSONSchema
  url: json-schema/admin-center-environment-operation-schema.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/automation-extension-schema.json
  title: Automation Extension Schema
  type: JSONSchema
  url: json-schema/automation-extension-schema.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/automation-user-schema.json
  title: Automation User Schema
  type: JSONSchema
  url: json-schema/automation-user-schema.json
- group: docs
  href: https://artifacts.apis.io/navision/json-schema/automation-automation-company-schema.json
  title: Automation Company Schema
  type: JSONSchema
  url: json-schema/automation-automation-company-schema.json
- group: design
  href: https://artifacts.apis.io/navision/json-ld/context.jsonld
  title: JSON-LD Context
  type: JSONLD
  url: json-ld/context.jsonld
- group: design
  href: https://artifacts.apis.io/navision/json-ld/business-central-v2-context.jsonld
  title: Business Central v2 JSON-LD Context
  type: JSONLD
  url: json-ld/business-central-v2-context.jsonld
- group: design
  href: https://artifacts.apis.io/navision/json-ld/admin-center-context.jsonld
  title: Admin Center JSON-LD Context
  type: JSONLD
  url: json-ld/admin-center-context.jsonld
- group: design
  href: https://artifacts.apis.io/navision/json-ld/automation-context.jsonld
  title: Automation JSON-LD Context
  type: JSONLD
  url: json-ld/automation-context.jsonld
- group: design
  href: https://artifacts.apis.io/navision/vocabulary/navision-vocabulary.yaml
  title: Navision Vocabulary
  type: Vocabulary
  url: vocabulary/navision-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/navision/rules/navision-spectral-rules.yml
  title: Spectral Rules
  type: Rules
  url: rules/navision-spectral-rules.yml
- group: operate
  href: https://artifacts.apis.io/navision/deprecation/navision-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/navision-deprecation-policy.yml
coverage:
  checked: '2026-11-12'
  detail: Dynamics NAV is a retired on-premises product (mainstream support ended 2023-01-11) succeeded by Business Central, whose OData/REST surface is already captured here; no new NAV-specific surface was published since the 2026-11-04 pass.
  evidence:
  - status: 200
    url: https://learn.microsoft.com/en-us/lifecycle/products/dynamics-nav-2018
  reason: defunct
  state: none
created: '2024-01-20'
description: API collection for Microsoft Dynamics NAV (formerly Navision), an enterprise resource planning (ERP) solution for small and medium-sized businesses. Dynamics NAV has evolved into Dynamics 365 Business Central, which provides modern REST, OData, and SOAP web services for business data integration.
examples:
- key_count: 7
  name: Admin Center App Info Example
  slug: admin-center-app-info-example
- key_count: 4
  name: Admin Center App Install Request Example
  slug: admin-center-app-install-request-example
- key_count: 4
  name: Admin Center App Update Request Example
  slug: admin-center-app-update-request-example
- key_count: 2
  name: Admin Center Copy Environment Request Example
  slug: admin-center-copy-environment-request-example
- key_count: 4
  name: Admin Center Create Environment Request Example
  slug: admin-center-create-environment-request-example
- key_count: 18
  name: Admin Center Environment Example
  slug: admin-center-environment-example
- key_count: 13
  name: Admin Center Environment Operation Example
  slug: admin-center-environment-operation-example
- key_count: 3
  name: Admin Center Environment Settings Example
  slug: admin-center-environment-settings-example
- key_count: 5
  name: Admin Center Error Response Example
  slug: admin-center-error-response-example
- key_count: 3
  name: Admin Center Notification Recipient Example
  slug: admin-center-notification-recipient-example
- key_count: 2
  name: Admin Center Quotas Example
  slug: admin-center-quotas-example
- key_count: 6
  name: Admin Center Restore Environment Request Example
  slug: admin-center-restore-environment-request-example
- key_count: 3
  name: Admin Center Restore Period Example
  slug: admin-center-restore-period-example
- key_count: 7
  name: Admin Center Scheduled Upgrade Example
  slug: admin-center-scheduled-upgrade-example
- key_count: 4
  name: Admin Center Support Settings Example
  slug: admin-center-support-settings-example
- key_count: 2
  name: Admin Center Update Settings Example
  slug: admin-center-update-settings-example
- key_count: 4
  name: Admin Center Used Storage Example
  slug: admin-center-used-storage-example
- key_count: 3
  name: Automation Automation Company Create Example
  slug: automation-automation-company-create-example
- key_count: 5
  name: Automation Automation Company Example
  slug: automation-automation-company-example
- key_count: 2
  name: Automation Automation Company Update Example
  slug: automation-automation-company-update-example
- key_count: 4
  name: Automation Company Example
  slug: automation-company-example
- key_count: 12
  name: Automation Configuration Package Example
  slug: automation-configuration-package-example
- key_count: 1
  name: Automation Error Response Example
  slug: automation-error-response-example
- key_count: 7
  name: Automation Extension Deployment Status Example
  slug: automation-extension-deployment-status-example
- key_count: 10
  name: Automation Extension Example
  slug: automation-extension-example
- key_count: 2
  name: Automation Extension Upload Create Example
  slug: automation-extension-upload-create-example
- key_count: 4
  name: Automation Extension Upload Example
  slug: automation-extension-upload-example
- key_count: 5
  name: Automation Feature Example
  slug: automation-feature-example
- key_count: 6
  name: Automation Permission Set Example
  slug: automation-permission-set-example
- key_count: 6
  name: Automation Profile Example
  slug: automation-profile-example
- key_count: 7
  name: Automation Scheduled Job Example
  slug: automation-scheduled-job-example
- key_count: 4
  name: Automation Security Group Example
  slug: automation-security-group-example
- key_count: 5
  name: Automation User Example
  slug: automation-user-example
- key_count: 6
  name: Automation User Permission Example
  slug: automation-user-permission-example
- key_count: 2
  name: Automation User Update Example
  slug: automation-user-update-example
- key_count: 13
  name: Business Central V2 Account Example
  slug: business-central-v2-account-example
- key_count: 5
  name: Business Central V2 Company Example
  slug: business-central-v2-company-example
- key_count: 5
  name: Business Central V2 Country Region Example
  slug: business-central-v2-country-region-example
- key_count: 7
  name: Business Central V2 Currency Example
  slug: business-central-v2-currency-example
- key_count: 16
  name: Business Central V2 Customer Create Example
  slug: business-central-v2-customer-create-example
- key_count: 28
  name: Business Central V2 Customer Example
  slug: business-central-v2-customer-example
- key_count: 6
  name: Business Central V2 Customer Payment Journal Example
  slug: business-central-v2-customer-payment-journal-example
- key_count: 14
  name: Business Central V2 Customer Update Example
  slug: business-central-v2-customer-update-example
- key_count: 4
  name: Business Central V2 Dimension Example
  slug: business-central-v2-dimension-example
- key_count: 23
  name: Business Central V2 Employee Example
  slug: business-central-v2-employee-example
- key_count: 1
  name: Business Central V2 Error Response Example
  slug: business-central-v2-error-response-example
- key_count: 11
  name: Business Central V2 General Ledger Entry Example
  slug: business-central-v2-general-ledger-entry-example
- key_count: 4
  name: Business Central V2 Item Category Example
  slug: business-central-v2-item-category-example
- key_count: 10
  name: Business Central V2 Item Create Example
  slug: business-central-v2-item-create-example
- key_count: 23
  name: Business Central V2 Item Example
  slug: business-central-v2-item-example
- key_count: 9
  name: Business Central V2 Item Update Example
  slug: business-central-v2-item-update-example
- key_count: 3
  name: Business Central V2 Journal Create Example
  slug: business-central-v2-journal-create-example
- key_count: 7
  name: Business Central V2 Journal Example
  slug: business-central-v2-journal-example
- key_count: 17
  name: Business Central V2 Journal Line Example
  slug: business-central-v2-journal-line-example
- key_count: 4
  name: Business Central V2 Payment Method Example
  slug: business-central-v2-payment-method-example
- key_count: 8
  name: Business Central V2 Payment Term Example
  slug: business-central-v2-payment-term-example
- key_count: 5
  name: Business Central V2 Purchase Invoice Create Example
  slug: business-central-v2-purchase-invoice-create-example
- key_count: 15
  name: Business Central V2 Purchase Invoice Example
  slug: business-central-v2-purchase-invoice-example
- key_count: 6
  name: Business Central V2 Purchase Order Create Example
  slug: business-central-v2-purchase-order-create-example
- key_count: 35
  name: Business Central V2 Purchase Order Example
  slug: business-central-v2-purchase-order-example
- key_count: 27
  name: Business Central V2 Purchase Order Line Example
  slug: business-central-v2-purchase-order-line-example
- key_count: 6
  name: Business Central V2 Purchase Order Update Example
  slug: business-central-v2-purchase-order-update-example
- key_count: 6
  name: Business Central V2 Sales Invoice Create Example
  slug: business-central-v2-sales-invoice-create-example
- key_count: 16
  name: Business Central V2 Sales Invoice Example
  slug: business-central-v2-sales-invoice-example
- key_count: 7
  name: Business Central V2 Sales Order Create Example
  slug: business-central-v2-sales-order-create-example
- key_count: 38
  name: Business Central V2 Sales Order Example
  slug: business-central-v2-sales-order-example
- key_count: 30
  name: Business Central V2 Sales Order Line Example
  slug: business-central-v2-sales-order-line-example
- key_count: 7
  name: Business Central V2 Sales Order Update Example
  slug: business-central-v2-sales-order-update-example
- key_count: 15
  name: Business Central V2 Vendor Create Example
  slug: business-central-v2-vendor-create-example
- key_count: 22
  name: Business Central V2 Vendor Example
  slug: business-central-v2-vendor-example
- key_count: 6
  name: Business Central V2 Vendor Payment Journal Example
  slug: business-central-v2-vendor-payment-journal-example
- key_count: 12
  name: Business Central V2 Vendor Update Example
  slug: business-central-v2-vendor-update-example
- key_count: 6
  name: Microsoft Dynamics NAV Activatefeature Example
  slug: navision-activatefeature-example
- key_count: 6
  name: Microsoft Dynamics NAV Addnotificationrecipient Example
  slug: navision-addnotificationrecipient-example
- key_count: 6
  name: Microsoft Dynamics NAV Copyenvironment Example
  slug: navision-copyenvironment-example
- key_count: 6
  name: Microsoft Dynamics NAV Createautomationcompany Example
  slug: navision-createautomationcompany-example
- key_count: 6
  name: Microsoft Dynamics NAV Createconfigurationpackage Example
  slug: navision-createconfigurationpackage-example
- key_count: 6
  name: Microsoft Dynamics NAV Createcustomer Example
  slug: navision-createcustomer-example
- key_count: 6
  name: Microsoft Dynamics NAV Createenvironment Example
  slug: navision-createenvironment-example
- key_count: 6
  name: Microsoft Dynamics NAV Createextensionupload Example
  slug: navision-createextensionupload-example
- key_count: 6
  name: Microsoft Dynamics NAV Createitem Example
  slug: navision-createitem-example
- key_count: 6
  name: Microsoft Dynamics NAV Createjournal Example
  slug: navision-createjournal-example
- key_count: 6
  name: Microsoft Dynamics NAV Createpurchaseinvoice Example
  slug: navision-createpurchaseinvoice-example
- key_count: 6
  name: Microsoft Dynamics NAV Createpurchaseorder Example
  slug: navision-createpurchaseorder-example
- key_count: 6
  name: Microsoft Dynamics NAV Createsalesinvoice Example
  slug: navision-createsalesinvoice-example
- key_count: 6
  name: Microsoft Dynamics NAV Createsalesorder Example
  slug: navision-createsalesorder-example
- key_count: 6
  name: Microsoft Dynamics NAV Createuserpermission Example
  slug: navision-createuserpermission-example
- key_count: 6
  name: Microsoft Dynamics NAV Createvendor Example
  slug: navision-createvendor-example
- key_count: 6
  name: Microsoft Dynamics NAV Deleteenvironment Example
  slug: navision-deleteenvironment-example
- key_count: 6
  name: Microsoft Dynamics NAV Getaccount Example
  slug: navision-getaccount-example
- key_count: 6
  name: Microsoft Dynamics NAV Getallenvironmentsstorage Example
  slug: navision-getallenvironmentsstorage-example
- key_count: 6
  name: Microsoft Dynamics NAV Getautomationcompany Example
  slug: navision-getautomationcompany-example
- key_count: 6
  name: Microsoft Dynamics NAV Getavailablerestoreperiods Example
  slug: navision-getavailablerestoreperiods-example
- key_count: 6
  name: Microsoft Dynamics NAV Getcustomer Example
  slug: navision-getcustomer-example
- key_count: 6
  name: Microsoft Dynamics NAV Getenvironment Example
  slug: navision-getenvironment-example
- key_count: 6
  name: Microsoft Dynamics NAV Getenvironmentsettings Example
  slug: navision-getenvironmentsettings-example
- key_count: 6
  name: Microsoft Dynamics NAV Getenvironmentstorage Example
  slug: navision-getenvironmentstorage-example
- key_count: 6
  name: Microsoft Dynamics NAV Getitem Example
  slug: navision-getitem-example
- key_count: 6
  name: Microsoft Dynamics NAV Getpurchaseorder Example
  slug: navision-getpurchaseorder-example
- key_count: 6
  name: Microsoft Dynamics NAV Getquotas Example
  slug: navision-getquotas-example
- key_count: 6
  name: Microsoft Dynamics NAV Getsalesorder Example
  slug: navision-getsalesorder-example
- key_count: 6
  name: Microsoft Dynamics NAV Getscheduledupgrade Example
  slug: navision-getscheduledupgrade-example
- key_count: 6
  name: Microsoft Dynamics NAV Getsupportsettings Example
  slug: navision-getsupportsettings-example
- key_count: 6
  name: Microsoft Dynamics NAV Getuser Example
  slug: navision-getuser-example
- key_count: 6
  name: Microsoft Dynamics NAV Getvendor Example
  slug: navision-getvendor-example
- key_count: 6
  name: Microsoft Dynamics NAV Installapp Example
  slug: navision-installapp-example
- key_count: 6
  name: Microsoft Dynamics NAV Listaccounts Example
  slug: navision-listaccounts-example
- key_count: 6
  name: Microsoft Dynamics NAV Listallenvironmentoperations Example
  slug: navision-listallenvironmentoperations-example
- key_count: 6
  name: Microsoft Dynamics NAV Listallenvironments Example
  slug: navision-listallenvironments-example
- key_count: 6
  name: Microsoft Dynamics NAV Listautomationcompanies Example
  slug: navision-listautomationcompanies-example
- key_count: 6
  name: Microsoft Dynamics NAV Listavailablecountries Example
  slug: navision-listavailablecountries-example
- key_count: 6
  name: Microsoft Dynamics NAV Listavailableversions Example
  slug: navision-listavailableversions-example
- key_count: 6
  name: Microsoft Dynamics NAV Listcompanies Example
  slug: navision-listcompanies-example
- key_count: 6
  name: Microsoft Dynamics NAV Listconfigurationpackages Example
  slug: navision-listconfigurationpackages-example
- key_count: 6
  name: Microsoft Dynamics NAV Listcountriesregions Example
  slug: navision-listcountriesregions-example
- key_count: 6
  name: Microsoft Dynamics NAV Listcurrencies Example
  slug: navision-listcurrencies-example
- key_count: 6
  name: Microsoft Dynamics NAV Listcustomerpaymentjournals Example
  slug: navision-listcustomerpaymentjournals-example
- key_count: 6
  name: Microsoft Dynamics NAV Listcustomers Example
  slug: navision-listcustomers-example
- key_count: 6
  name: Microsoft Dynamics NAV Listdimensions Example
  slug: navision-listdimensions-example
- key_count: 6
  name: Microsoft Dynamics NAV Listemployees Example
  slug: navision-listemployees-example
- key_count: 6
  name: Microsoft Dynamics NAV Listenvironmentoperations Example
  slug: navision-listenvironmentoperations-example
- key_count: 6
  name: Microsoft Dynamics NAV Listenvironments Example
  slug: navision-listenvironments-example
- key_count: 6
  name: Microsoft Dynamics NAV Listextensiondeploymentstatuses Example
  slug: navision-listextensiondeploymentstatuses-example
- key_count: 6
  name: Microsoft Dynamics NAV Listextensions Example
  slug: navision-listextensions-example
- key_count: 6
  name: Microsoft Dynamics NAV Listfeatures Example
  slug: navision-listfeatures-example
- key_count: 6
  name: Microsoft Dynamics NAV Listgeneralledgerentries Example
  slug: navision-listgeneralledgerentries-example
- key_count: 6
  name: Microsoft Dynamics NAV Listinstalledapps Example
  slug: navision-listinstalledapps-example
- key_count: 6
  name: Microsoft Dynamics NAV Listitemcategories Example
  slug: navision-listitemcategories-example
- key_count: 6
  name: Microsoft Dynamics NAV Listitems Example
  slug: navision-listitems-example
- key_count: 6
  name: Microsoft Dynamics NAV Listjournallines Example
  slug: navision-listjournallines-example
- key_count: 6
  name: Microsoft Dynamics NAV Listjournals Example
  slug: navision-listjournals-example
- key_count: 6
  name: Microsoft Dynamics NAV Listnotificationrecipients Example
  slug: navision-listnotificationrecipients-example
- key_count: 6
  name: Microsoft Dynamics NAV Listpaymentmethods Example
  slug: navision-listpaymentmethods-example
- key_count: 6
  name: Microsoft Dynamics NAV Listpaymentterms Example
  slug: navision-listpaymentterms-example
- key_count: 6
  name: Microsoft Dynamics NAV Listpermissionsets Example
  slug: navision-listpermissionsets-example
- key_count: 6
  name: Microsoft Dynamics NAV Listprofiles Example
  slug: navision-listprofiles-example
- key_count: 6
  name: Microsoft Dynamics NAV Listpurchaseinvoices Example
  slug: navision-listpurchaseinvoices-example
- key_count: 6
  name: Microsoft Dynamics NAV Listpurchaseorderlines Example
  slug: navision-listpurchaseorderlines-example
- key_count: 6
  name: Microsoft Dynamics NAV Listpurchaseorders Example
  slug: navision-listpurchaseorders-example
- key_count: 6
  name: Microsoft Dynamics NAV Listsalesinvoices Example
  slug: navision-listsalesinvoices-example
- key_count: 6
  name: Microsoft Dynamics NAV Listsalesorderlines Example
  slug: navision-listsalesorderlines-example
- key_count: 6
  name: Microsoft Dynamics NAV Listsalesorders Example
  slug: navision-listsalesorders-example
- key_count: 6
  name: Microsoft Dynamics NAV Listscheduledjobs Example
  slug: navision-listscheduledjobs-example
- key_count: 6
  name: Microsoft Dynamics NAV Listsecuritygroups Example
  slug: navision-listsecuritygroups-example
- key_count: 6
  name: Microsoft Dynamics NAV Listuserpermissions Example
  slug: navision-listuserpermissions-example
- key_count: 6
  name: Microsoft Dynamics NAV Listusers Example
  slug: navision-listusers-example
- key_count: 6
  name: Microsoft Dynamics NAV Listvendorpaymentjournals Example
  slug: navision-listvendorpaymentjournals-example
- key_count: 6
  name: Microsoft Dynamics NAV Listvendors Example
  slug: navision-listvendors-example
- key_count: 6
  name: Microsoft Dynamics NAV Recoverenvironment Example
  slug: navision-recoverenvironment-example
- key_count: 6
  name: Microsoft Dynamics NAV Renameenvironment Example
  slug: navision-renameenvironment-example
- key_count: 6
  name: Microsoft Dynamics NAV Restoreenvironment Example
  slug: navision-restoreenvironment-example
- key_count: 6
  name: Microsoft Dynamics NAV Setappinsightskey Example
  slug: navision-setappinsightskey-example
- key_count: 6
  name: Microsoft Dynamics NAV Setupdatesettings Example
  slug: navision-setupdatesettings-example
- key_count: 6
  name: Microsoft Dynamics NAV Uninstallapp Example
  slug: navision-uninstallapp-example
- key_count: 6
  name: Microsoft Dynamics NAV Updateapp Example
  slug: navision-updateapp-example
- key_count: 6
  name: Microsoft Dynamics NAV Updateautomationcompany Example
  slug: navision-updateautomationcompany-example
- key_count: 6
  name: Microsoft Dynamics NAV Updatecustomer Example
  slug: navision-updatecustomer-example
- key_count: 6
  name: Microsoft Dynamics NAV Updateitem Example
  slug: navision-updateitem-example
- key_count: 6
  name: Microsoft Dynamics NAV Updatepurchaseorder Example
  slug: navision-updatepurchaseorder-example
- key_count: 6
  name: Microsoft Dynamics NAV Updatesalesorder Example
  slug: navision-updatesalesorder-example
- key_count: 6
  name: Microsoft Dynamics NAV Updateuser Example
  slug: navision-updateuser-example
- key_count: 6
  name: Microsoft Dynamics NAV Updatevendor Example
  slug: navision-updatevendor-example
- key_count: 6
  name: Microsoft Dynamics NAV Uploadconfigurationpackagefile Example
  slug: navision-uploadconfigurationpackagefile-example
- key_count: 6
  name: Microsoft Dynamics NAV Uploadextensionfile Example
  slug: navision-uploadextensionfile-example
features:
- description: General ledger, accounts payable/receivable, bank reconciliation, and financial reporting
  name: Financial Management
- description: Create and manage sales orders, invoices, credit memos, and quotes
  name: Sales Order Management
- description: Manage purchase orders, invoices, and vendor relationships
  name: Purchase Order Management
- description: Track items, stock levels, and inventory valuations
  name: Inventory Management
- description: Programmatic management of production and sandbox environments
  name: Environment Administration
- description: Automate company setup, extension management, and user provisioning
  name: Tenant Automation
finops:
- has_sources: true
  method: derived
  name: Microsoft Dynamics NAV Finops
  primary_unit: user
  service_category: ''
  slug: navision-finops
  template: false
image: /assets/icons/navision.png
integrations:
- description: Deep integration with Excel, Outlook, and Teams for business workflows
  name: Microsoft 365
- description: Connect to Power BI, Power Automate, and Power Apps
  name: Power Platform
- description: Sync orders, customers, and inventory with Shopify stores
  name: Shopify
json_schemas:
- name: AppInfo
  property_count: 7
  slug: admin-center-app-info
- name: AppInstallRequest
  property_count: 4
  slug: admin-center-app-install-request
- name: AppUpdateRequest
  property_count: 4
  slug: admin-center-app-update-request
- name: CopyEnvironmentRequest
  property_count: 2
  slug: admin-center-copy-environment-request
- name: CreateEnvironmentRequest
  property_count: 4
  slug: admin-center-create-environment-request
- name: EnvironmentOperation
  property_count: 13
  slug: admin-center-environment-operation
- name: Environment
  property_count: 18
  slug: admin-center-environment
- name: EnvironmentSettings
  property_count: 3
  slug: admin-center-environment-settings
- name: ErrorResponse
  property_count: 5
  slug: admin-center-error-response
- name: NotificationRecipient
  property_count: 3
  slug: admin-center-notification-recipient
- name: Quotas
  property_count: 2
  slug: admin-center-quotas
- name: RestoreEnvironmentRequest
  property_count: 6
  slug: admin-center-restore-environment-request
- name: RestorePeriod
  property_count: 3
  slug: admin-center-restore-period
- name: ScheduledUpgrade
  property_count: 7
  slug: admin-center-scheduled-upgrade
- name: SupportSettings
  property_count: 4
  slug: admin-center-support-settings
- name: UpdateSettings
  property_count: 2
  slug: admin-center-update-settings
- name: UsedStorage
  property_count: 4
  slug: admin-center-used-storage
- name: AutomationCompanyCreate
  property_count: 3
  slug: automation-automation-company-create
- name: AutomationCompany
  property_count: 5
  slug: automation-automation-company
- name: AutomationCompanyUpdate
  property_count: 2
  slug: automation-automation-company-update
- name: Company
  property_count: 4
  slug: automation-company
- name: ConfigurationPackage
  property_count: 12
  slug: automation-configuration-package
- name: ErrorResponse
  property_count: 1
  slug: automation-error-response
- name: ExtensionDeploymentStatus
  property_count: 7
  slug: automation-extension-deployment-status
- name: Extension
  property_count: 10
  slug: automation-extension
- name: ExtensionUploadCreate
  property_count: 2
  slug: automation-extension-upload-create
- name: ExtensionUpload
  property_count: 4
  slug: automation-extension-upload
- name: Feature
  property_count: 5
  slug: automation-feature
- name: PermissionSet
  property_count: 6
  slug: automation-permission-set
- name: Profile
  property_count: 6
  slug: automation-profile
- name: ScheduledJob
  property_count: 7
  slug: automation-scheduled-job
- name: SecurityGroup
  property_count: 4
  slug: automation-security-group
- name: UserPermission
  property_count: 6
  slug: automation-user-permission
- name: User
  property_count: 5
  slug: automation-user
- name: UserUpdate
  property_count: 2
  slug: automation-user-update
- name: Account
  property_count: 13
  slug: business-central-v2-account
- name: Company
  property_count: 5
  slug: business-central-v2-company
- name: CountryRegion
  property_count: 5
  slug: business-central-v2-country-region
- name: Currency
  property_count: 7
  slug: business-central-v2-currency
- name: CustomerCreate
  property_count: 16
  slug: business-central-v2-customer-create
- name: CustomerPaymentJournal
  property_count: 6
  slug: business-central-v2-customer-payment-journal
- name: Customer
  property_count: 28
  slug: business-central-v2-customer
- name: CustomerUpdate
  property_count: 14
  slug: business-central-v2-customer-update
- name: Dimension
  property_count: 4
  slug: business-central-v2-dimension
- name: Employee
  property_count: 23
  slug: business-central-v2-employee
- name: ErrorResponse
  property_count: 1
  slug: business-central-v2-error-response
- name: GeneralLedgerEntry
  property_count: 11
  slug: business-central-v2-general-ledger-entry
- name: ItemCategory
  property_count: 4
  slug: business-central-v2-item-category
- name: ItemCreate
  property_count: 10
  slug: business-central-v2-item-create
- name: Item
  property_count: 23
  slug: business-central-v2-item
- name: ItemUpdate
  property_count: 9
  slug: business-central-v2-item-update
- name: JournalCreate
  property_count: 3
  slug: business-central-v2-journal-create
- name: JournalLine
  property_count: 17
  slug: business-central-v2-journal-line
- name: Journal
  property_count: 7
  slug: business-central-v2-journal
- name: PaymentMethod
  property_count: 4
  slug: business-central-v2-payment-method
- name: PaymentTerm
  property_count: 8
  slug: business-central-v2-payment-term
- name: PurchaseInvoiceCreate
  property_count: 5
  slug: business-central-v2-purchase-invoice-create
- name: PurchaseInvoice
  property_count: 15
  slug: business-central-v2-purchase-invoice
- name: PurchaseOrderCreate
  property_count: 6
  slug: business-central-v2-purchase-order-create
- name: PurchaseOrderLine
  property_count: 27
  slug: business-central-v2-purchase-order-line
- name: PurchaseOrder
  property_count: 35
  slug: business-central-v2-purchase-order
- name: PurchaseOrderUpdate
  property_count: 6
  slug: business-central-v2-purchase-order-update
- name: SalesInvoiceCreate
  property_count: 6
  slug: business-central-v2-sales-invoice-create
- name: SalesInvoice
  property_count: 16
  slug: business-central-v2-sales-invoice
- name: SalesOrderCreate
  property_count: 7
  slug: business-central-v2-sales-order-create
- name: SalesOrderLine
  property_count: 30
  slug: business-central-v2-sales-order-line
- name: SalesOrder
  property_count: 38
  slug: business-central-v2-sales-order
- name: SalesOrderUpdate
  property_count: 7
  slug: business-central-v2-sales-order-update
- name: VendorCreate
  property_count: 15
  slug: business-central-v2-vendor-create
- name: VendorPaymentJournal
  property_count: 6
  slug: business-central-v2-vendor-payment-journal
- name: Vendor
  property_count: 22
  slug: business-central-v2-vendor
- name: VendorUpdate
  property_count: 12
  slug: business-central-v2-vendor-update
- name: Customer
  property_count: 28
  slug: customer
- name: Item
  property_count: 23
  slug: item
- name: Account
  property_count: 13
  slug: navision-account
- name: AppInfo
  property_count: 7
  slug: navision-app-info
- name: AppInstallRequest
  property_count: 4
  slug: navision-app-install-request
- name: AppUpdateRequest
  property_count: 4
  slug: navision-app-update-request
- name: AppInfo
  property_count: 7
  slug: navision-appinfo
- name: AppInstallRequest
  property_count: 4
  slug: navision-appinstallrequest
- name: AppUpdateRequest
  property_count: 4
  slug: navision-appupdaterequest
- name: AutomationCompanyCreate
  property_count: 3
  slug: navision-automation-company-create
- name: AutomationCompany
  property_count: 5
  slug: navision-automation-company
- name: AutomationCompanyUpdate
  property_count: 2
  slug: navision-automation-company-update
- name: AutomationCompany
  property_count: 5
  slug: navision-automationcompany
- name: AutomationCompanyCreate
  property_count: 3
  slug: navision-automationcompanycreate
- name: AutomationCompanyUpdate
  property_count: 2
  slug: navision-automationcompanyupdate
- name: Company
  property_count: 4
  slug: navision-company
- name: ConfigurationPackage
  property_count: 12
  slug: navision-configuration-package
- name: ConfigurationPackage
  property_count: 12
  slug: navision-configurationpackage
- name: CopyEnvironmentRequest
  property_count: 2
  slug: navision-copy-environment-request
- name: CopyEnvironmentRequest
  property_count: 2
  slug: navision-copyenvironmentrequest
- name: CountryRegion
  property_count: 5
  slug: navision-country-region
- name: CountryRegion
  property_count: 5
  slug: navision-countryregion
- name: CreateEnvironmentRequest
  property_count: 4
  slug: navision-create-environment-request
- name: CreateEnvironmentRequest
  property_count: 4
  slug: navision-createenvironmentrequest
- name: Currency
  property_count: 7
  slug: navision-currency
- name: CustomerCreate
  property_count: 16
  slug: navision-customer-create
- name: CustomerPaymentJournal
  property_count: 6
  slug: navision-customer-payment-journal
- name: Customer
  property_count: 28
  slug: navision-customer
- name: CustomerUpdate
  property_count: 14
  slug: navision-customer-update
- name: CustomerCreate
  property_count: 16
  slug: navision-customercreate
- name: CustomerPaymentJournal
  property_count: 6
  slug: navision-customerpaymentjournal
- name: CustomerUpdate
  property_count: 14
  slug: navision-customerupdate
- name: Dimension
  property_count: 4
  slug: navision-dimension
- name: Employee
  property_count: 23
  slug: navision-employee
- name: EnvironmentOperation
  property_count: 13
  slug: navision-environment-operation
- name: Environment
  property_count: 18
  slug: navision-environment
- name: EnvironmentSettings
  property_count: 3
  slug: navision-environment-settings
- name: EnvironmentOperation
  property_count: 13
  slug: navision-environmentoperation
- name: EnvironmentSettings
  property_count: 3
  slug: navision-environmentsettings
- name: ErrorResponse
  property_count: 5
  slug: navision-errorresponse
- name: ExtensionDeploymentStatus
  property_count: 7
  slug: navision-extension-deployment-status
- name: Extension
  property_count: 10
  slug: navision-extension
- name: ExtensionUploadCreate
  property_count: 2
  slug: navision-extension-upload-create
- name: ExtensionUpload
  property_count: 4
  slug: navision-extension-upload
- name: ExtensionDeploymentStatus
  property_count: 7
  slug: navision-extensiondeploymentstatus
- name: ExtensionUpload
  property_count: 4
  slug: navision-extensionupload
- name: ExtensionUploadCreate
  property_count: 2
  slug: navision-extensionuploadcreate
- name: Feature
  property_count: 5
  slug: navision-feature
- name: GeneralLedgerEntry
  property_count: 11
  slug: navision-general-ledger-entry
- name: GeneralLedgerEntry
  property_count: 11
  slug: navision-generalledgerentry
- name: ItemCategory
  property_count: 4
  slug: navision-item-category
- name: ItemCreate
  property_count: 10
  slug: navision-item-create
- name: Item
  property_count: 23
  slug: navision-item
- name: ItemUpdate
  property_count: 9
  slug: navision-item-update
- name: ItemCategory
  property_count: 4
  slug: navision-itemcategory
- name: ItemCreate
  property_count: 10
  slug: navision-itemcreate
- name: ItemUpdate
  property_count: 9
  slug: navision-itemupdate
- name: JournalCreate
  property_count: 3
  slug: navision-journal-create
- name: JournalLine
  property_count: 17
  slug: navision-journal-line
- name: Journal
  property_count: 7
  slug: navision-journal
- name: JournalCreate
  property_count: 3
  slug: navision-journalcreate
- name: JournalLine
  property_count: 17
  slug: navision-journalline
- name: NotificationRecipient
  property_count: 3
  slug: navision-notification-recipient
- name: NotificationRecipient
  property_count: 3
  slug: navision-notificationrecipient
- name: PaymentMethod
  property_count: 4
  slug: navision-payment-method
- name: PaymentTerm
  property_count: 8
  slug: navision-payment-term
- name: PaymentMethod
  property_count: 4
  slug: navision-paymentmethod
- name: PaymentTerm
  property_count: 8
  slug: navision-paymentterm
- name: PermissionSet
  property_count: 6
  slug: navision-permission-set
- name: PermissionSet
  property_count: 6
  slug: navision-permissionset
- name: Profile
  property_count: 6
  slug: navision-profile
- name: PurchaseInvoiceCreate
  property_count: 5
  slug: navision-purchase-invoice-create
- name: PurchaseInvoice
  property_count: 15
  slug: navision-purchase-invoice
- name: PurchaseOrderCreate
  property_count: 6
  slug: navision-purchase-order-create
- name: PurchaseOrderLine
  property_count: 27
  slug: navision-purchase-order-line
- name: PurchaseOrder
  property_count: 35
  slug: navision-purchase-order
- name: PurchaseOrderUpdate
  property_count: 6
  slug: navision-purchase-order-update
- name: PurchaseInvoice
  property_count: 15
  slug: navision-purchaseinvoice
- name: PurchaseInvoiceCreate
  property_count: 5
  slug: navision-purchaseinvoicecreate
- name: PurchaseOrder
  property_count: 35
  slug: navision-purchaseorder
- name: PurchaseOrderCreate
  property_count: 6
  slug: navision-purchaseordercreate
- name: PurchaseOrderLine
  property_count: 27
  slug: navision-purchaseorderline
- name: PurchaseOrderUpdate
  property_count: 6
  slug: navision-purchaseorderupdate
- name: Quotas
  property_count: 2
  slug: navision-quotas
- name: RestoreEnvironmentRequest
  property_count: 6
  slug: navision-restore-environment-request
- name: RestorePeriod
  property_count: 3
  slug: navision-restore-period
- name: RestoreEnvironmentRequest
  property_count: 6
  slug: navision-restoreenvironmentrequest
- name: RestorePeriod
  property_count: 3
  slug: navision-restoreperiod
- name: SalesInvoiceCreate
  property_count: 6
  slug: navision-sales-invoice-create
- name: SalesInvoice
  property_count: 16
  slug: navision-sales-invoice
- name: SalesOrderCreate
  property_count: 7
  slug: navision-sales-order-create
- name: SalesOrderLine
  property_count: 30
  slug: navision-sales-order-line
- name: SalesOrder
  property_count: 38
  slug: navision-sales-order
- name: SalesOrderUpdate
  property_count: 7
  slug: navision-sales-order-update
- name: SalesInvoice
  property_count: 16
  slug: navision-salesinvoice
- name: SalesInvoiceCreate
  property_count: 6
  slug: navision-salesinvoicecreate
- name: SalesOrder
  property_count: 38
  slug: navision-salesorder
- name: SalesOrderCreate
  property_count: 7
  slug: navision-salesordercreate
- name: SalesOrderLine
  property_count: 30
  slug: navision-salesorderline
- name: SalesOrderUpdate
  property_count: 7
  slug: navision-salesorderupdate
- name: ScheduledJob
  property_count: 7
  slug: navision-scheduled-job
- name: ScheduledUpgrade
  property_count: 7
  slug: navision-scheduled-upgrade
- name: ScheduledJob
  property_count: 7
  slug: navision-scheduledjob
- name: ScheduledUpgrade
  property_count: 7
  slug: navision-scheduledupgrade
- name: SecurityGroup
  property_count: 4
  slug: navision-security-group
- name: SecurityGroup
  property_count: 4
  slug: navision-securitygroup
- name: SupportSettings
  property_count: 4
  slug: navision-support-settings
- name: SupportSettings
  property_count: 4
  slug: navision-supportsettings
- name: UpdateSettings
  property_count: 2
  slug: navision-update-settings
- name: UpdateSettings
  property_count: 2
  slug: navision-updatesettings
- name: UsedStorage
  property_count: 4
  slug: navision-used-storage
- name: UsedStorage
  property_count: 4
  slug: navision-usedstorage
- name: UserPermission
  property_count: 6
  slug: navision-user-permission
- name: User
  property_count: 5
  slug: navision-user
- name: UserUpdate
  property_count: 2
  slug: navision-user-update
- name: UserPermission
  property_count: 6
  slug: navision-userpermission
- name: UserUpdate
  property_count: 2
  slug: navision-userupdate
- name: VendorCreate
  property_count: 15
  slug: navision-vendor-create
- name: VendorPaymentJournal
  property_count: 6
  slug: navision-vendor-payment-journal
- name: Vendor
  property_count: 22
  slug: navision-vendor
- name: VendorUpdate
  property_count: 12
  slug: navision-vendor-update
- name: VendorCreate
  property_count: 15
  slug: navision-vendorcreate
- name: VendorPaymentJournal
  property_count: 6
  slug: navision-vendorpaymentjournal
- name: VendorUpdate
  property_count: 12
  slug: navision-vendorupdate
- name: Purchase Order
  property_count: 35
  slug: purchase-order
- name: Sales Order
  property_count: 38
  slug: sales-order
- name: Vendor
  property_count: 22
  slug: vendor
json_structures:
- name: Admin Center App Info Structure
  property_count: 7
  slug: admin-center-app-info-structure
- name: Admin Center App Install Request Structure
  property_count: 4
  slug: admin-center-app-install-request-structure
- name: Admin Center App Update Request Structure
  property_count: 4
  slug: admin-center-app-update-request-structure
- name: Admin Center Copy Environment Request Structure
  property_count: 2
  slug: admin-center-copy-environment-request-structure
- name: Admin Center Create Environment Request Structure
  property_count: 4
  slug: admin-center-create-environment-request-structure
- name: Admin Center Environment Operation Structure
  property_count: 13
  slug: admin-center-environment-operation-structure
- name: Admin Center Environment Settings Structure
  property_count: 3
  slug: admin-center-environment-settings-structure
- name: Admin Center Environment Structure
  property_count: 18
  slug: admin-center-environment-structure
- name: Admin Center Error Response Structure
  property_count: 5
  slug: admin-center-error-response-structure
- name: Admin Center Notification Recipient Structure
  property_count: 3
  slug: admin-center-notification-recipient-structure
- name: Admin Center Quotas Structure
  property_count: 2
  slug: admin-center-quotas-structure
- name: Admin Center Restore Environment Request Structure
  property_count: 6
  slug: admin-center-restore-environment-request-structure
- name: Admin Center Restore Period Structure
  property_count: 3
  slug: admin-center-restore-period-structure
- name: Admin Center Scheduled Upgrade Structure
  property_count: 7
  slug: admin-center-scheduled-upgrade-structure
- name: Admin Center Support Settings Structure
  property_count: 4
  slug: admin-center-support-settings-structure
- name: Admin Center Update Settings Structure
  property_count: 2
  slug: admin-center-update-settings-structure
- name: Admin Center Used Storage Structure
  property_count: 4
  slug: admin-center-used-storage-structure
- name: Automation Automation Company Create Structure
  property_count: 3
  slug: automation-automation-company-create-structure
- name: Automation Automation Company Structure
  property_count: 5
  slug: automation-automation-company-structure
- name: Automation Automation Company Update Structure
  property_count: 2
  slug: automation-automation-company-update-structure
- name: Automation Company Structure
  property_count: 4
  slug: automation-company-structure
- name: Automation Configuration Package Structure
  property_count: 12
  slug: automation-configuration-package-structure
- name: Automation Error Response Structure
  property_count: 1
  slug: automation-error-response-structure
- name: Automation Extension Deployment Status Structure
  property_count: 7
  slug: automation-extension-deployment-status-structure
- name: Automation Extension Structure
  property_count: 10
  slug: automation-extension-structure
- name: Automation Extension Upload Create Structure
  property_count: 2
  slug: automation-extension-upload-create-structure
- name: Automation Extension Upload Structure
  property_count: 4
  slug: automation-extension-upload-structure
- name: Automation Feature Structure
  property_count: 5
  slug: automation-feature-structure
- name: Automation Permission Set Structure
  property_count: 6
  slug: automation-permission-set-structure
- name: Automation Profile Structure
  property_count: 6
  slug: automation-profile-structure
- name: Automation Scheduled Job Structure
  property_count: 7
  slug: automation-scheduled-job-structure
- name: Automation Security Group Structure
  property_count: 4
  slug: automation-security-group-structure
- name: Automation User Permission Structure
  property_count: 6
  slug: automation-user-permission-structure
- name: Automation User Structure
  property_count: 5
  slug: automation-user-structure
- name: Automation User Update Structure
  property_count: 2
  slug: automation-user-update-structure
- name: Business Central V2 Account Structure
  property_count: 13
  slug: business-central-v2-account-structure
- name: Business Central V2 Company Structure
  property_count: 5
  slug: business-central-v2-company-structure
- name: Business Central V2 Country Region Structure
  property_count: 5
  slug: business-central-v2-country-region-structure
- name: Business Central V2 Currency Structure
  property_count: 7
  slug: business-central-v2-currency-structure
- name: Business Central V2 Customer Create Structure
  property_count: 16
  slug: business-central-v2-customer-create-structure
- name: Business Central V2 Customer Payment Journal Structure
  property_count: 6
  slug: business-central-v2-customer-payment-journal-structure
- name: Business Central V2 Customer Structure
  property_count: 28
  slug: business-central-v2-customer-structure
- name: Business Central V2 Customer Update Structure
  property_count: 14
  slug: business-central-v2-customer-update-structure
- name: Business Central V2 Dimension Structure
  property_count: 4
  slug: business-central-v2-dimension-structure
- name: Business Central V2 Employee Structure
  property_count: 23
  slug: business-central-v2-employee-structure
- name: Business Central V2 Error Response Structure
  property_count: 1
  slug: business-central-v2-error-response-structure
- name: Business Central V2 General Ledger Entry Structure
  property_count: 11
  slug: business-central-v2-general-ledger-entry-structure
- name: Business Central V2 Item Category Structure
  property_count: 4
  slug: business-central-v2-item-category-structure
- name: Business Central V2 Item Create Structure
  property_count: 10
  slug: business-central-v2-item-create-structure
- name: Business Central V2 Item Structure
  property_count: 23
  slug: business-central-v2-item-structure
- name: Business Central V2 Item Update Structure
  property_count: 9
  slug: business-central-v2-item-update-structure
- name: Business Central V2 Journal Create Structure
  property_count: 3
  slug: business-central-v2-journal-create-structure
- name: Business Central V2 Journal Line Structure
  property_count: 17
  slug: business-central-v2-journal-line-structure
- name: Business Central V2 Journal Structure
  property_count: 7
  slug: business-central-v2-journal-structure
- name: Business Central V2 Payment Method Structure
  property_count: 4
  slug: business-central-v2-payment-method-structure
- name: Business Central V2 Payment Term Structure
  property_count: 8
  slug: business-central-v2-payment-term-structure
- name: Business Central V2 Purchase Invoice Create Structure
  property_count: 5
  slug: business-central-v2-purchase-invoice-create-structure
- name: Business Central V2 Purchase Invoice Structure
  property_count: 15
  slug: business-central-v2-purchase-invoice-structure
- name: Business Central V2 Purchase Order Create Structure
  property_count: 6
  slug: business-central-v2-purchase-order-create-structure
- name: Business Central V2 Purchase Order Line Structure
  property_count: 27
  slug: business-central-v2-purchase-order-line-structure
- name: Business Central V2 Purchase Order Structure
  property_count: 35
  slug: business-central-v2-purchase-order-structure
- name: Business Central V2 Purchase Order Update Structure
  property_count: 6
  slug: business-central-v2-purchase-order-update-structure
- name: Business Central V2 Sales Invoice Create Structure
  property_count: 6
  slug: business-central-v2-sales-invoice-create-structure
- name: Business Central V2 Sales Invoice Structure
  property_count: 16
  slug: business-central-v2-sales-invoice-structure
- name: Business Central V2 Sales Order Create Structure
  property_count: 7
  slug: business-central-v2-sales-order-create-structure
- name: Business Central V2 Sales Order Line Structure
  property_count: 30
  slug: business-central-v2-sales-order-line-structure
- name: Business Central V2 Sales Order Structure
  property_count: 38
  slug: business-central-v2-sales-order-structure
- name: Business Central V2 Sales Order Update Structure
  property_count: 7
  slug: business-central-v2-sales-order-update-structure
- name: Business Central V2 Vendor Create Structure
  property_count: 15
  slug: business-central-v2-vendor-create-structure
- name: Business Central V2 Vendor Payment Journal Structure
  property_count: 6
  slug: business-central-v2-vendor-payment-journal-structure
- name: Business Central V2 Vendor Structure
  property_count: 22
  slug: business-central-v2-vendor-structure
- name: Business Central V2 Vendor Update Structure
  property_count: 12
  slug: business-central-v2-vendor-update-structure
- name: Microsoft Dynamics NAV Structure
  property_count: 0
  slug: navision-structure
jsonld:
- class_count: 0
  name: Admin Center Context
  property_count: 0
  slug: admin-center-context
- class_count: 0
  name: Automation Context
  property_count: 0
  slug: automation-context
- class_count: 0
  name: Business Central V2 Context
  property_count: 0
  slug: business-central-v2-context
- class_count: 0
  name: context Context
  property_count: 9
  slug: context
- class_count: 71
  name: Navision Context
  property_count: 260
  slug: navision-context
layout: provider
modified: '2026-05-19'
name: Microsoft Dynamics NAV
nav: Providers
network: true
overview: 'Microsoft Dynamics NAV publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Accounts API, App Management API, Available Applications API, and 37 more. Tagged areas include Business Management, Dynamics NAV, ERP, Finance, and Inventory.


  The Microsoft Dynamics NAV catalog on APIs.io includes 5 JSON-LD contexts and 3 Spectral governance rulesets.


  Microsoft Dynamics NAV''s developer surface includes changelog, support, authentication, developer portal, documentation, getting-started guide, engineering blog, and 75 more developer resources.'
plans:
- name: Microsoft Dynamics NAV Plans Pricing
  plan_count: 6
  slug: navision-plans-pricing
- name: Microsoft Dynamics NAV Price Estimates
  plan_count: 0
  slug: navision-price-estimates
random_paper: 31
rate_limits:
- limit_count: 1
  name: Microsoft Dynamics NAV Rate Limits
  slug: navision-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Microsoft Dynamics NAV — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: navision-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Microsoft Dynamics NAV API Rules
  rule_count: 70
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 8
  slug: navision-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Microsoft Dynamics NAV API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 7
  slug: navision-spectral-rules
scopes:
- name: Microsoft Dynamics NAV Scopes
  scope_count: 1
  slug: navision-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: base
      contribution: -7.03
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.14
  coverage:
    artifact_dirs: 41
    catalog_earned: 92.0
    catalog_earned_first_party: 20.0
    catalog_gap: 23.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 78.7
    developer_ergonomics: 64.0
    discoverability: 91.1
    operational_transparency: 66.7
  open_source:
    applies: true
    score: 0.0
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/navision/navision-2026-06-20T190101.png
security:
- kind: authentication
  name: Microsoft Dynamics NAV Authentication
  slug: navision-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Microsoft Dynamics NAV Domain Security
  slug: navision-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Dynamics NAV Vulnerability Disclosure
  slug: navision-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Dynamics NAV Trust Center
  slug: navision-trust-center
  summary_line: GDPR
slug: navision
tags:
- Business Management
- Dynamics NAV
- ERP
- Finance
- Inventory
- Microsoft
- Navision
use_cases:
- description: Connect external systems to Business Central for real-time business data sync
  name: ERP Integration
- description: Automate company creation and configuration across Business Central tenants
  name: Multi-Company Management
- description: Extract general ledger entries and account data for custom reporting
  name: Financial Reporting
website: https://www.microsoft.com/
---
