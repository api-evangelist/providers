---
access_model:
  confidence: high
  label: Paid · 30-day free trial
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - https://www.ibm.com/products/api-connect/pricing
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1002
  human_in_the_loop: 29
  name: IBM API Connect Agentic Access
  operation_count: 2174
  slug: ibm-api-connect-agentic-access
  summary_line: 2174 operations · 1002 acting · 29 human-in-the-loop
api_count: 5
apis:
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: 'Cloud-scoped operations for managing the IBM API Connect cloud configuration: user registries, provider organizations, availability zones, registered clients and cloud settings. Calls require a bearer'
  name: IBM API Connect Platform - Cloud Management API
  phrasing_intents:
  - id: integration_listAll
    intent: List all cloud integrations
    question: Which integrations are configured across all collections in my API Connect cloud?
  - id: integration_createBillingSubcollection
    intent: Create a billing integration
    question: How do I add a new integration to the billing collection?
  - id: integration_listBillingSubcollection
    intent: List billing integrations
    question: What integrations are configured for billing?
  - id: integration_clearBillingSubcollection
    intent: Clear all billing integrations
    question: Can I wipe every integration out of the billing collection?
  - id: integration_getBillingSubcollection
    intent: Get a billing integration
    question: What type and state is a particular billing integration?
  - id: integration_updateBillingSubcollection
    intent: Update a billing integration
    question: Can I change the state of an existing billing integration?
  - id: integration_delBillingSubcollection
    intent: Delete a billing integration
    question: How do I remove an integration from the billing collection?
  - id: integration_createPaymentMethodSubcollection
    intent: Create a payment method integration
    question: How do I add an integration to the payment method collection?
  phrasing_ops: 55
  slug: ibm-api-connect-cloud-management-api
- baseURL: https://{platform-api-endpoint}/analytics
  baseurl_source: declared
  description: Retrieves API event data stored in API Connect Analytics, dashboard data, and the filter parameters supported at cloud, provider organization, catalog and space scope. OpenAPI 3.0, version 2.0.0.
  name: IBM API Connect Analytics API
  slug: ibm-api-connect-analytics-api
- baseURL: https://{consumer-api-endpoint}/consumer-analytics
  baseurl_source: declared
  description: Returns consumer-organization and per-app analytics dashboard data for application developers. OpenAPI 3.0, version 2.0.0.
  name: IBM API Connect Consumer Analytics API
  phrasing_intents:
  - id: dashboard_get
    intent: Get consumer analytics dashboard data
    question: How do I see API usage across my organization for a timeframe?
  - id: dashboard_getByApp
    intent: Get consumer analytics for one app
    question: How do I see analytics for a single application?
  phrasing_ops: 2
  slug: ibm-api-connect-consumer-analytics-api
- description: Manages engagement configuration and rules evaluated against API Connect Analytics data for a provider organization. OpenAPI 3.0, version 2.0.0.
  name: IBM API Connect Engagement API
  phrasing_intents:
  - id: engagementconfig_orgList
    intent: Get the engagement configuration for an organization
    question: What engagement configuration is supported for my provider organization?
  - id: anomaly_detectors_orgList
    intent: List anomaly detectors for an organization
    question: Which anomaly detectors are configured for my provider organization?
  - id: anomaly_detectors_orgCreate
    intent: Create a custom anomaly detector for an organization
    question: How do I create a custom anomaly detector for my organization?
  - id: anomaly_detectors_orgCreateFromTemplate
    intent: Create an anomaly detector from a template
    question: How do I create a latency or traffic-volume detector with a template?
  - id: anomaly_detectors_orgValidate
    intent: Validate an anomaly detector configuration
    question: Can I check an anomaly detector configuration for errors before creating it?
  - id: anomaly_detectors_orgGet
    intent: Get an anomaly detector
    question: What are the settings of a specific anomaly detector?
  - id: anomaly_detectors_orgUpdate
    intent: Update an anomaly detector
    question: How do I change the filters on an existing anomaly detector?
  - id: anomaly_detectors_orgDelete
    intent: Delete an anomaly detector
    question: How do I remove an anomaly detector I no longer need?
  phrasing_ops: 62
  slug: ibm-api-connect-engagement-api
- baseURL: https://{discovery-endpoint}/discovery
  baseurl_source: declared
  description: Processes API call records collected from gateways and proxies to discover APIs that are not yet managed in API Connect. OpenAPI 3.0, version 2.0.0.
  name: IBM API Connect Discovery API
  phrasing_intents:
  - id: discovered_api_create
    intent: Create a discovered API object
    question: How do I add a discovered API to API Connect?
  - id: discovered_api_listAll
    intent: List discovered APIs across all collections
    question: Which APIs has API Connect discovered across every collection in my organization?
  - id: discovered_api_clearAll
    intent: Clear all discovered APIs in an organization
    question: How do I remove every discovered API from my organization?
  - id: discovered_api_list
    intent: List discovered APIs by name
    question: What details are stored for a discovered API by name?
  - id: discovered_api_clear
    intent: Clear a discovered API object
    question: How do I remove a discovered API object from my org?
  - id: discovered_api_get
    intent: Get a discovered API by id
    question: How do I fetch a discovered API object by its id?
  - id: discovered_api_update
    intent: Update a discovered API by id
    question: How do I change the summary or state of a discovered API by id?
  - id: discovered_api_del
    intent: Delete a discovered API by id
    question: How do I permanently delete a discovered API object by id?
  phrasing_ops: 17
  slug: ibm-api-connect-discovery-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The AI Assets API from IBM API Connect — 8 operation(s) for ai assets.
  name: IBM API Connect AI Assets API
  phrasing_intents:
  - id: mcp_server_listAll
    intent: List MCP servers across all collections
    question: Which MCP servers are available across every collection?
  - id: mcp_server_list
    intent: List MCP servers by name
    question: What versions of an MCP server are published?
  - id: mcp_server_get
    intent: Get an MCP server by id
    question: How do I fetch one MCP server by its id?
  - id: mcp_server_getByNameVersion
    intent: Get an MCP server by name and version
    question: Which version of an MCP server is published?
  - id: mcp_server_listAllOrgScope
    intent: List MCP servers for a consumer org
    question: Which MCP servers does my consumer organization have access to?
  - id: mcp_server_listOrgScope
    intent: List MCP servers for a consumer org by name
    question: What versions of an MCP server does my consumer org have?
  - id: mcp_server_getOrgScope
    intent: Get an MCP server for a consumer org by id
    question: How do I fetch an MCP server my consumer org has access to?
  - id: mcp_server_getByNameVersionOrgScope
    intent: Get an MCP server for a consumer org by name and version
    question: Which version of an MCP server does my consumer org have?
  phrasing_ops: 8
  slug: ibm-api-connect-ai-assets-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Application Strategy management API from IBM API Connect — 2 operation(s) for application strategy management.
  name: IBM API Connect Application Strategy management API
  phrasing_intents:
  - id: strategy_createConsumerOrgScope
    intent: Create an OAuth client strategy for an app
    question: How do I register a new OAuth client strategy for an application?
  - id: strategy_listConsumerOrgScope
    intent: List OAuth client strategies for an app
    question: Which OAuth client strategies are configured for an application?
  - id: strategy_clearConsumerOrgScope
    intent: Clear all strategies from an app
    question: Can I wipe every strategy object off an application at once?
  - id: strategy_getConsumerOrgScope
    intent: Get one strategy from an app
    question: What client ID and audience does a specific strategy on an app have?
  - id: strategy_updateConsumerOrgScope
    intent: Update one strategy on an app
    question: Can I rotate the client secret on an existing app strategy?
  - id: strategy_delConsumerOrgScope
    intent: Delete one strategy from an app
    question: How do I remove a single strategy object from an application?
  phrasing_ops: 6
  slug: ibm-api-connect-application-strategy-management-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Billing Management API from IBM API Connect — 2 operation(s) for billing management.
  name: IBM API Connect Billing Management API
  phrasing_intents:
  - id: payment_method_type_list
    intent: List payment method types
    question: Which payment method types can I accept?
  - id: payment_method_type_get
    intent: Get a payment method type
    question: How do I look up one payment method type by name?
  phrasing_ops: 2
  slug: ibm-api-connect-billing-management-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Catalog Management API from IBM API Connect — 35 operation(s) for catalog management.
  name: IBM API Connect Catalog Management API
  phrasing_intents:
  - id: catalog_create
    intent: Create a catalog
    question: How do I create a new catalog in a provider organization?
  - id: catalog_list
    intent: List catalogs in a provider organization
    question: Which catalogs belong to my provider organization?
  - id: catalog_clear
    intent: Remove all catalogs from a provider organization
    question: How do I wipe every catalog out of a provider organization?
  - id: catalog_get
    intent: Get a catalog
    question: What are the settings of a specific catalog?
  - id: catalog_update
    intent: Update a catalog's settings
    question: How do I rename a catalog or change its summary?
  - id: catalog_del
    intent: Delete a catalog
    question: How do I delete a catalog from a provider organization?
  - id: catalog_transferOwner
    intent: Transfer a catalog's owner
    question: How do I hand a catalog over to an associate?
  - id: catalog_emailToOwners
    intent: Email owners of consumer organizations
    question: How do I notify the owners of consumer organizations about a catalog?
  phrasing_ops: 53
  slug: ibm-api-connect-catalog-management-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Catalog Resource API from IBM API Connect — 16 operation(s) for catalog resource.
  name: IBM API Connect Catalog Resource API
  phrasing_intents:
  - id: subscription_listCatalogScope
    intent: List subscriptions across a catalog
    question: Which products have subscriptions across my entire catalog?
  - id: subscription_createAppScope
    intent: Subscribe a product to a plan
    question: How do I subscribe a product to a paid plan?
  - id: subscription_listAppScope
    intent: List subscriptions for one product
    question: What subscriptions does a single product have?
  - id: subscription_clearAppScope
    intent: Clear all subscriptions for a product
    question: How do I remove every subscription from a product at once?
  - id: subscription_getAppScope
    intent: Get a product's subscription
    question: What plan is a product subscribed to?
  - id: subscription_updateAppScope
    intent: Update a product's subscription
    question: Can I change the plan on a product's subscription?
  - id: subscription_delAppScope
    intent: Delete a product's subscription
    question: How do I delete one subscription from a product?
  - id: credential_listCatalogScope
    intent: List credentials across a catalog
    question: Which credentials exist across my entire catalog?
  phrasing_ops: 30
  slug: ibm-api-connect-catalog-resource-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Catalog Resources API from IBM API Connect — 40 operation(s) for catalog resources.
  name: IBM API Connect Catalog Resources API
  phrasing_intents:
  - id: configured_alias_listAll
    intent: List configured aliases in a catalog
    question: What configured aliases are stored in my API catalog?
  - id: configured_alias_clearAll
    intent: Clear all configured aliases in a catalog
    question: How do I remove every configured alias from a catalog?
  - id: configured_xslt_transformation_alias_createCatalogScope
    intent: Create an XSLT transformation alias
    question: How do I add an XSLT transformation alias to a catalog?
  - id: configured_xslt_transformation_alias_listAllCatalogScope
    intent: List XSLT transformation aliases in a catalog
    question: Which XSLT transformation aliases exist in my catalog?
  - id: configured_xslt_transformation_alias_clearAllCatalogScope
    intent: Clear all XSLT transformation aliases in a catalog
    question: Can I wipe every XSLT transformation alias from a catalog?
  - id: configured_xslt_transformation_alias_listCatalogScope
    intent: List an XSLT transformation alias
    question: How do I list the XSLT transformation aliases in an API catalog?
  - id: configured_xslt_transformation_alias_clearCatalogScope
    intent: Clear an XSLT transformation alias
    question: How do I clear all versions of an XSLT transformation alias?
  - id: configured_xslt_transformation_alias_getCatalogScope
    intent: Get an XSLT alias by id in a catalog
    question: How do I look up one XSLT transformation alias by its id?
  phrasing_ops: 94
  slug: ibm-api-connect-catalog-resources-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Catalog Settings API from IBM API Connect — 45 operation(s) for catalog settings.
  name: IBM API Connect Catalog Settings API
  phrasing_intents:
  - id: notification_style_singletonGetCatalogScope
    intent: Get a catalog's notification style
    question: How is the notification style configured for a catalog?
  - id: notification_style_singletonUpdateCatalogScope
    intent: Update a catalog's notification style
    question: How do I change the notification style used in a catalog?
  - id: notification_style_singletonGetConsumerOrgCatalogScope
    intent: Get a catalog's consumer notification style
    question: What email notification style does a catalog currently use?
  - id: notification_style_singletonUpdateConsumerOrgCatalogScope
    intent: Update a catalog's consumer notification style
    question: How do I change the email style a catalog uses for consumers?
  - id: catalog_setting_singletonGet
    intent: Get a catalog's settings
    question: What settings are configured for a catalog?
  - id: catalog_setting_singletonUpdate
    intent: Update a catalog's settings
    question: How do I turn on consumer self-service onboarding for a catalog?
  - id: catalog_setting_allowedProductPublishValidation
    intent: List allowed product publish validations
    question: Which validations are allowed before a product is published?
  - id: configured_gateway_service_createCatalogScope
    intent: Add a configured gateway service
    question: How do I add a gateway service to a catalog?
  phrasing_ops: 88
  slug: ibm-api-connect-catalog-settings-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Cloud Settings API from IBM API Connect — 47 operation(s) for cloud settings.
  name: IBM API Connect Cloud Settings API
  phrasing_intents:
  - id: cloud_setting_singletonGet
    intent: Get the cloud settings
    question: What email sender and TLS profile are set on my cloud?
  - id: cloud_setting_singletonUpdate
    intent: Update the cloud settings
    question: How do I change the mail server URL used for invitations?
  - id: cloud_setting_auditEndpointTestConnection
    intent: Test a cloud audit endpoint connection
    question: Can I check that the audit endpoint accepts connections?
  - id: cloud_setting_apiControlPlaneEndpointTestConnection
    intent: Test a cloud API control plane endpoint connection
    question: Can I test a control plane endpoint with a username and password?
  - id: cloud_setting_publicInfo
    intent: Get public cloud deployment information
    question: Which cloud deployment am I connected to?
  - id: cloud_setting_about
    intent: Get information about the cloud
    question: What version and details does the cloud report about itself?
  - id: cloud_setting_topology
    intent: Get the cloud topology
    question: What is the topology of the cloud for governance?
  - id: cloud_setting_mailServerConfigured
    intent: Check if the mail server is configured
    question: Is an email server configured on the cloud?
  phrasing_ops: 66
  slug: ibm-api-connect-cloud-settings-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Compliance API from IBM API Connect — 18 operation(s) for compliance.
  name: IBM API Connect Compliance API
  phrasing_intents:
  - id: scan_listOrgScope
    intent: List governance scans in an organization
    question: Which governance scans have run in my organization?
  - id: scan_clearOrgScope
    intent: Clear governance scans in an organization
    question: How do I delete several governance scans in my organization at once?
  - id: scan_getOrgScope
    intent: Get a governance scan by name or id
    question: What is the status of a specific governance scan?
  - id: scan_updateOrgScope
    intent: Update an org-level governance scan
    question: Can I change the cron schedule of an API Governance scan in an organization?
  - id: scan_delOrgScope
    intent: Delete a governance scan by name or id
    question: How do I remove a single governance scan from my organization?
  - id: scan_getFiltersOrgScope
    intent: Get governance scan filters for an org
    question: What governance scan filters are available for my organization?
  - id: scan_getFilterCatalogScope
    intent: Get governance scan filters for a catalog
    question: What governance scan filters apply to a catalog?
  - id: scan_getFilterSpaceScope
    intent: Get governance scan filters for a space
    question: What governance scan filters are defined for a space?
  phrasing_ops: 39
  slug: ibm-api-connect-compliance-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Data Sources and Collectors API from IBM API Connect — 3 operation(s) for data sources and collectors.
  name: IBM API Connect Data Sources and Collectors API
  phrasing_intents:
  - id: data_source_create
    intent: Create a data source
    question: How do I add a new discovered data source to an organization?
  - id: data_source_list
    intent: List data sources in an organization
    question: Which data sources has my organization discovered?
  - id: data_source_clear
    intent: Clear all data sources in an organization
    question: How do I wipe every discovered data source from an organization?
  - id: data_source_get
    intent: Get a data source by name or id
    question: What are the details of one discovered data source?
  - id: data_source_update
    intent: Update a data source
    question: How do I change the options on an existing data source?
  - id: data_source_del
    intent: Delete a data source by name or id
    question: How do I remove a discovered data source?
  - id: data_source_getLimit
    intent: Get the data source limit for an organization
    question: How many data sources can my organization have?
  phrasing_ops: 7
  slug: ibm-api-connect-data-sources-and-collectors-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The DataPower Nano Gateway API Porting Advisor API from IBM API Connect — 8 operation(s) for datapower nano gateway api porting advisor.
  name: IBM API Connect DataPower Nano Gateway API Porting Advisor API
  phrasing_intents:
  - id: gateway_porting_assessment_listCatalogs
    intent: List catalogs for DataPower Nano Gateway porting
    question: Which catalogs in my organization can be ported to DataPower Nano Gateway?
  - id: gateway_porting_assessment_listProducts
    intent: List products with porting compatibility for a catalog
    question: Which products in a catalog are compatible with DataPower Nano Gateway?
  - id: gateway_porting_assessment_calculateCompatibility
    intent: Calculate porting compatibility for a catalog
    question: How do I calculate whether a catalog's products can be ported to DataPower Nano Gateway?
  - id: gateway_porting_assessment_createProject
    intent: Create an API Studio project for porting
    question: Can I create a new API Studio project with DataPower Nano Gateway scaffolding?
  - id: gateway_porting_assessment_copyApisToProject
    intent: Copy product APIs into an existing porting project
    question: How do I copy existing product APIs into an API Studio project I already created?
  - id: gateway_porting_assessment_transferAssessmentDetailsReport
    intent: Get a porting compatibility report
    question: What does the porting compatibility report say for each API?
  - id: gateway_porting_assessment_downloadProjectScaffoldingFiles
    intent: Download porting project scaffolding files
    question: How do I download the scaffolding files for a porting project?
  - id: gateway_porting_assessment_calculateCompatibilityBulk
    intent: Calculate porting compatibility for several products
    question: Can I calculate porting compatibility for many products in one request?
  phrasing_ops: 8
  slug: ibm-api-connect-datapower-nano-gateway-api-porting-advisor-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Drafts API from IBM API Connect — 30 operation(s) for drafts.
  name: IBM API Connect Drafts API
  phrasing_intents:
  - id: draft_list
    intent: List draft APIs and products
    question: What draft APIs and products exist in my provider organization?
  - id: draft_clear
    intent: Delete all drafts in an organization
    question: How do I wipe every draft API and product from an organization?
  - id: draft_introspectWsdl
    intent: Introspect a WSDL into a draft
    question: Can I turn a WSDL into a draft API or product?
  - id: draft_product_create
    intent: Create a draft product from OpenAPI or WSDL
    question: How do I create a draft product from an OpenAPI document?
  - id: draft_product_listAll
    intent: List draft products
    question: Which draft products are in my provider organization?
  - id: draft_product_clearAll
    intent: Delete all draft products
    question: How do I delete every draft product in an organization?
  - id: draft_product_list
    intent: List versions of a draft product
    question: What versions exist for a draft product?
  - id: draft_product_clear
    intent: Delete all versions of a draft product
    question: How do I delete every version of a draft product?
  phrasing_ops: 45
  slug: ibm-api-connect-drafts-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Logging Specification API from IBM API Connect — 1 operation(s) for logging specification.
  name: IBM API Connect Logging Specification API
  phrasing_intents:
  - id: log_spec_singletonGet
    intent: Get the cloud log specification
    question: What does the current cloud log specification contain?
  - id: log_spec_singletonUpdate
    intent: Update the cloud log specification
    question: How do I change the cloud log specification?
  phrasing_ops: 2
  slug: ibm-api-connect-logging-specification-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Org Settings API from IBM API Connect — 1 operation(s) for org settings.
  name: IBM API Connect Org Settings API
  phrasing_intents:
  - id: notification_style_singletonGetOrgScope
    intent: Get the notification style for an organization
    question: How is the notification style configured for my organization?
  - id: notification_style_singletonUpdateOrgScope
    intent: Update the notification style for an organization
    question: How do I change the notification style title and summary for my organization?
  phrasing_ops: 2
  slug: ibm-api-connect-org-settings-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Organization Application API from IBM API Connect — 9 operation(s) for organization application.
  name: IBM API Connect Organization Application API
  phrasing_intents:
  - id: app_create
    intent: Create an application in an organization
    question: How do I register a new application in my organization?
  - id: app_list
    intent: List an organization's applications
    question: Which applications are registered in my API Connect organization?
  - id: app_clear
    intent: Clear all applications in an organization
    question: Can I wipe every application from an organization at once?
  - id: app_get
    intent: Get an application by name or ID
    question: What are the details of one application in my organization?
  - id: app_update
    intent: Update an application by name or ID
    question: Can I rename an existing application?
  - id: app_del
    intent: Delete an application by name or ID
    question: How do I remove an application from my organization?
  - id: credential_create
    intent: Create a credential for an application
    question: How do I issue a new client credential to an application?
  - id: credential_list
    intent: List an application's credentials
    question: Which credentials are issued to an application?
  phrasing_ops: 21
  slug: ibm-api-connect-organization-application-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Organization Settings API from IBM API Connect — 22 operation(s) for organization settings.
  name: IBM API Connect Organization Settings API
  phrasing_intents:
  - id: org_setting_singletonGet
    intent: Get provider organization settings
    question: What settings are configured for my provider organization?
  - id: org_setting_singletonUpdate
    intent: Update provider organization settings
    question: How do I change the email sender address used for organization notifications?
  - id: notification_template_listAllOrgScope
    intent: List all notification templates for an organization
    question: Which notification templates exist across the whole organization?
  - id: notification_template_listProviderSubcollectionOrgScope
    intent: List provider-level notification templates
    question: What notification templates are set at the provider organization level?
  - id: notification_template_getProviderSubcollectionOrgScope
    intent: Get a provider notification template
    question: What subject and body does one provider notification template use?
  - id: notification_template_updateProviderSubcollectionOrgScope
    intent: Update a provider notification template
    question: How do I change the subject of a provider notification template?
  - id: notification_language_listProviderSubcollectionOrgScope
    intent: List languages of a provider notification template
    question: What languages are available for a provider notification template?
  - id: notification_language_getProviderSubcollectionOrgScope
    intent: Get a language of a provider notification template
    question: What does a specific language version of a provider notification template say?
  phrasing_ops: 33
  slug: ibm-api-connect-organization-settings-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Plans and Quotas API from IBM API Connect — 16 operation(s) for plans and quotas.
  name: IBM API Connect Plans and Quotas API
  phrasing_intents:
  - id: plan_listAllCatalogScope
    intent: List all plans in a catalog
    question: What plans are defined in a catalog across all collections?
  - id: plan_listCatalogScope
    intent: List plans in a catalog
    question: Which API plans exist in my organization's catalog?
  - id: plan_getCatalogScope
    intent: Get a plan by id in a catalog
    question: How do I fetch one catalog plan by id?
  - id: plan_getByNameVersionCatalogScope
    intent: Get a plan by name and version
    question: What are the details of a particular catalog plan version?
  - id: quota_listAllCatalogScope
    intent: List all quotas in a catalog
    question: What quotas are defined in a catalog across all collections?
  - id: quota_listCatalogScope
    intent: List quotas in a catalog
    question: Which rate quotas are defined in my organization's catalog?
  - id: quota_getCatalogScope
    intent: Get a quota by id in a catalog
    question: How do I fetch one catalog quota by id?
  - id: quota_getByNameVersionCatalogScope
    intent: Get a quota by name and version
    question: What are the details of a particular catalog quota version?
  phrasing_ops: 16
  slug: ibm-api-connect-plans-and-quotas-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Project API from IBM API Connect — 9 operation(s) for project.
  name: IBM API Connect Project API
  phrasing_intents:
  - id: project_create
    intent: Create a project
    question: How do I create a new API project in API Connect?
  - id: project_list
    intent: List projects in an organization
    question: Which projects exist in my API Connect organization?
  - id: project_clear
    intent: Delete all projects in an organization
    question: Can I wipe every project out of an organization at once?
  - id: project_get
    intent: Get a project
    question: What title and summary does a particular project have?
  - id: project_update
    intent: Update a project
    question: Can I change the title or summary of an existing project?
  - id: project_del
    intent: Delete a project
    question: How do I delete a single project?
  - id: project_createProjectFilesOrgScope
    intent: Create a project from a zip archive
    question: How do I import a whole API project from a zip file?
  - id: project_createProjectFiles
    intent: Add a file to an existing project
    question: How do I add a file to a project that already exists?
  phrasing_ops: 19
  slug: ibm-api-connect-project-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Provider Management API from IBM API Connect — 9 operation(s) for provider management.
  name: IBM API Connect Provider Management API
  phrasing_intents:
  - id: invitation_createOrgScope
    intent: Invite an organization to the cloud
    question: How do I invite a new organization to my API Connect cloud?
  - id: invitation_listOrgScope
    intent: List organization invitations
    question: Which organization invitations are pending in my API Connect cloud?
  - id: invitation_clearOrgScope
    intent: Clear all organization invitations
    question: Can I remove every organization invitation at once?
  - id: invitation_getOrgScope
    intent: Get an organization invitation
    question: What are the details of one organization invitation?
  - id: invitation_updateOrgScope
    intent: Update an organization invitation
    question: Can I change the email on an organization invitation?
  - id: invitation_delOrgScope
    intent: Delete an organization invitation
    question: How do I withdraw an organization invitation?
  - id: invitation_regenerateOrgScope
    intent: Regenerate an organization invitation
    question: How do I resend an organization invitation with a new activation link?
  - id: invitation_registerOrgScope
    intent: Register with an organization invitation
    question: How does a consumer register with an organization invitation?
  phrasing_ops: 19
  slug: ibm-api-connect-provider-management-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Reconstructed APIs API from IBM API Connect — 14 operation(s) for reconstructed apis.
  name: IBM API Connect Reconstructed APIs API
  phrasing_intents:
  - id: api_call_record_process
    intent: Process cloud-scoped API call records
    question: How do I process API call records that were not scoped to an organization?
  - id: api_call_record_cloudclear
    intent: Clear API call records not scoped to an org
    question: How do I wipe all API call records that were not org-scoped?
  - id: api_call_record_processOrgCloudScope
    intent: Process cloud-scoped call records for an organization
    question: How do I process API call records for an organization from the cloud scope?
  - id: api_call_record_processOrgScope
    intent: Process an organization's API call records
    question: How do I process API call records for a pOrg in my own scope?
  - id: generated_api_create
    intent: Create a generated API object
    question: How do I create a generated API object from an OpenAPI document?
  - id: generated_api_listAll
    intent: List all generated APIs in an organization
    question: Which generated APIs exist across all collections in my organization?
  - id: generated_api_clearAll
    intent: Clear all generated APIs in an organization
    question: How do I clear every generated API object in an organization?
  - id: generated_api_list
    intent: List generated API objects by name
    question: What details are stored for a generated API object by name?
  phrasing_ops: 21
  slug: ibm-api-connect-reconstructed-apis-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Resource Service Status API from IBM API Connect — 1 operation(s) for resource service status.
  name: IBM API Connect Resource Service Status API
  phrasing_intents:
  - id: resource_service_status_list
    intent: List resource service status objects
    question: What is the status of each resource service in my API Connect organization?
  phrasing_ops: 1
  slug: ibm-api-connect-resource-service-status-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Rulesets and Rules API from IBM API Connect — 9 operation(s) for rulesets and rules.
  name: IBM API Connect Rulesets and Rules API
  phrasing_intents:
  - id: ruleset_list
    intent: List the rulesets in an organization
    question: Which governance rulesets exist in my API Connect organization?
  - id: ruleset_clear
    intent: Delete all user-created rulesets in an org
    question: How do I wipe every user-created ruleset from an organization?
  - id: ruleset_get
    intent: Download a ruleset as a file
    question: How do I download a ruleset to my local directory by name or id?
  - id: ruleset_update
    intent: Update a ruleset by name or id
    question: How do I change the description of an existing ruleset?
  - id: ruleset_del
    intent: Delete a ruleset by name or id
    question: How do I delete a single ruleset from an organization?
  - id: ruleset_create
    intent: Create a new ruleset
    question: How do I create a new governance ruleset in an organization?
  - id: ruleset_updateRuleset
    intent: Update a ruleset with a full object
    question: Can I replace a ruleset's definition with a full object?
  - id: ruleset_listAllFull
    intent: List all rulesets with their rules
    question: Can I see every ruleset in an organization along with all its rules?
  phrasing_ops: 19
  slug: ibm-api-connect-rulesets-and-rules-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Settings API from IBM API Connect — 2 operation(s) for settings.
  name: IBM API Connect Settings API
  phrasing_intents:
  - id: setting_singletonGet
    intent: Get the consumer settings
    question: What consumer settings are configured for my API Connect tenant?
  - id: setting_consumerCatalogEnabled
    intent: Check whether the consumer catalog is enabled
    question: Is the consumer catalog enabled in my API Connect tenant?
  phrasing_ops: 2
  slug: ibm-api-connect-settings-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Space Management API from IBM API Connect — 33 operation(s) for space management.
  name: IBM API Connect Space Management API
  phrasing_intents:
  - id: task_history_listSpaceScope
    intent: List task histories in a space
    question: What tasks have run in a developer portal space?
  - id: task_history_getSpaceScope
    intent: Get a task history entry in a space
    question: What happened in one specific task run in my API provider space?
  - id: space_create
    intent: Create a space in a catalog
    question: How do I create a new space in a catalog?
  - id: space_list
    intent: List spaces in a catalog
    question: Which spaces exist in a catalog?
  - id: space_clear
    intent: Delete all spaces from a catalog
    question: How do I wipe every space out of a catalog?
  - id: space_get
    intent: Get a space
    question: How do I look up one space by name?
  - id: space_update
    intent: Update a space
    question: How do I rename a space?
  - id: space_del
    intent: Delete a space
    question: How do I delete a single space?
  phrasing_ops: 51
  slug: ibm-api-connect-space-management-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Space Resource API from IBM API Connect — 6 operation(s) for space resource.
  name: IBM API Connect Space Resource API
  phrasing_intents:
  - id: subscription_listSpaceScope
    intent: List subscriptions in a space
    question: Which subscriptions have been granted to applications in my organization's space?
  - id: subscription_createAppScopeSpaceInitiated
    intent: Subscribe an application to a product in a space
    question: How do I subscribe an application to a product in a space?
  - id: subscription_listAppScopeSpaceInitiated
    intent: List subscriptions an application has in a space
    question: What subscriptions has a particular application in my space?
  - id: subscription_clearAppScopeSpaceInitiated
    intent: Clear all subscriptions an application has in a space
    question: How do I remove every subscription an application has in a space?
  - id: subscription_getAppScopeSpaceInitiated
    intent: Get an application's subscription in a space
    question: What plan is an application subscribed to in a space?
  - id: subscription_updateAppScopeSpaceInitiated
    intent: Update an application's subscription in a space
    question: How do I change the plan of an application's subscription in a space?
  - id: subscription_delAppScopeSpaceInitiated
    intent: Delete an application's subscription in a space
    question: How do I delete one subscription an application has in a space?
  - id: credential_listSpaceScope
    intent: List credentials in a space
    question: Which credentials are defined in my organization's space?
  phrasing_ops: 14
  slug: ibm-api-connect-space-resource-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Space Resources API from IBM API Connect — 44 operation(s) for space resources.
  name: IBM API Connect Space Resources API
  slug: ibm-api-connect-space-resources-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Space Settings API from IBM API Connect — 30 operation(s) for space settings.
  name: IBM API Connect Space Settings API
  phrasing_intents:
  - id: configured_gateway_service_createSpaceScope
    intent: Add a gateway service to a space
    question: How do I add a new gateway service to an API Connect space?
  - id: configured_gateway_service_listSpaceScope
    intent: List configured gateway services in a space
    question: Which gateway services are configured in my API Connect space?
  - id: configured_gateway_service_clearSpaceScope
    intent: Remove all gateway services from a space
    question: Can I clear every gateway service from a space at once?
  - id: configured_gateway_service_getSpaceScope
    intent: Get one gateway service in a space
    question: What URL and state does one gateway service in my space have?
  - id: configured_gateway_service_delSpaceScope
    intent: Remove a gateway service from a space
    question: How do I remove one gateway service from a space?
  - id: configured_gateway_service_downloadLogsSpaceScope
    intent: Download logs for a gateway service
    question: Can I download the logs for a configured gateway service?
  - id: configured_api_user_registry_createSpaceScope
    intent: Add an API user registry to a space
    question: How do I add a user registry to an API Connect space?
  - id: configured_api_user_registry_listSpaceScope
    intent: List configured API user registries in a space
    question: Which user registries are configured in my API Connect space?
  phrasing_ops: 57
  slug: ibm-api-connect-space-settings-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The User API from IBM API Connect — 1 operation(s) for user.
  name: IBM API Connect User API
  phrasing_intents:
  - id: user_registry_identityProviderListCatalog
    intent: List identity providers in the consumer realm
    question: Which identity providers are configured in the consumer realm?
  phrasing_ops: 1
  slug: ibm-api-connect-user-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Validation API from IBM API Connect — 6 operation(s) for validation.
  name: IBM API Connect Validation API
  phrasing_intents:
  - id: compliance_validate
    intent: Validate an OpenAPI or product against rulesets
    question: How do I validate an OpenAPI document against a set of rules?
  - id: compliance_validateOrgScope
    intent: Validate an OpenAPI or product in an organization
    question: How do I validate an API or product within my organization?
  - id: compliance_validateAll
    intent: Validate all APIs or products in an organization
    question: How do I validate every API and product in my organization at once?
  - id: compliance_scanOrgScope
    intent: Scan OpenAPI documents in an organization
    question: How do I scan OpenAPI documents in my organization?
  - id: compliance_rescanOrgScope
    intent: Re-scan an existing OpenAPI scan
    question: How do I re-run a scan I already ran on my OpenAPI documents?
  - id: compliance_validateCustomOrgScope
    intent: Validate an OpenAPI document with custom rules
    question: How do I test that my custom rules work by validating an OpenAPI document?
  phrasing_ops: 6
  slug: ibm-api-connect-validation-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Webhooks API from IBM API Connect — 22 operation(s) for webhooks.
  name: IBM API Connect Webhooks API
  slug: ibm-api-connect-webhooks-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Order API from IBM API Connect — 1 operation(s) for order.
  name: IBM API Connect Order API
  phrasing_intents:
  - id: getByOrderNumber
    intent: Get an order by number
    question: How do I look up the details of an order using its number?
  phrasing_ops: 1
  slug: ibm-api-connect-order-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Consumer Management API from IBM API Connect — 65 operation(s) for consumer management.
  name: IBM API Connect Consumer Management API
  slug: ibm-api-connect-consumer-management-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The My Resources API from IBM API Connect — 12 operation(s) for my resources.
  name: IBM API Connect My Resources API
  phrasing_intents:
  - id: me_singletonGet
    intent: Get my API Connect profile
    question: What email and name are on my API Connect account?
  - id: me_singletonUpdate
    intent: Update my API Connect profile
    question: How do I change the name on my API Connect account?
  - id: me_singletonDel
    intent: Delete my API Connect account
    question: How do I permanently delete my API Connect account?
  - id: me_changePassword
    intent: Change my API Connect password
    question: How do I change the password on my API Connect account?
  - id: me_resetPassword
    intent: Reset my API Connect password
    question: How do I reset my API Connect password if I forgot it?
  - id: me_signOut
    intent: Sign out of API Connect
    question: How do I sign out of API Connect?
  - id: my_permission_list
    intent: List my access permissions
    question: Which API permissions have I been granted through API Connect?
  - id: my_org_create
    intent: Create an API Connect organization
    question: How do I create a new organization in API Connect?
  phrasing_ops: 15
  slug: ibm-api-connect-my-resources-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Oauth2 Action API from IBM API Connect — 1 operation(s) for oauth2 action.
  name: IBM API Connect Oauth2 Action API
  phrasing_intents:
  - id: oauth2_redirect_get
    intent: Handle an OAuth2 redirect callback
    question: What does the authorization provider return after I approve an OAuth2 login?
  - id: oauth2_redirect_post
    intent: Send an OAuth2 redirect response
    question: Can I POST the authorization code back to the redirect endpoint?
  phrasing_ops: 2
  slug: ibm-api-connect-oauth2-action-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Organization Management API from IBM API Connect — 40 operation(s) for organization management.
  name: IBM API Connect Organization Management API
  slug: ibm-api-connect-organization-management-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Organization Resources API from IBM API Connect — 85 operation(s) for organization resources.
  name: IBM API Connect Organization Resources API
  slug: ibm-api-connect-organization-resources-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Portal API from IBM API Connect — 128 operation(s) for portal.
  name: IBM API Connect Portal API
  phrasing_intents:
  - id: api_list
    intent: List APIs in a developer portal catalog
    question: Which APIs are published in my developer portal catalog?
  - id: api_get
    intent: Get one API from a developer portal
    question: How do I fetch the details of a single API from the portal?
  - id: api_getDocument
    intent: Download an API's full document from the portal
    question: Can I download the complete portal document for an API?
  - id: api_addAttachment
    intent: Add an attachment to an API
    question: How do I attach a file to an API in the portal?
  - id: api_addTag
    intent: Tag an API in the portal
    question: How do I tag an API so it shows up under a category?
  - id: api_setIcon
    intent: Set an icon for an API
    question: How do I upload a custom icon for an API?
  - id: apic_config_get
    intent: Get the developer portal configuration
    question: What configuration does the developer portal hold?
  - id: application_list
    intent: List applications in a developer portal catalog
    question: Which applications are published in my developer portal catalog?
  phrasing_ops: 145
  slug: ibm-api-connect-portal-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The Products and APIs API from IBM API Connect — 81 operation(s) for products and apis.
  name: IBM API Connect Products and APIs API
  slug: ibm-api-connect-products-and-apis-api
- baseURL: https://{platform-api-endpoint}/api
  baseurl_source: declared
  description: The User Management API from IBM API Connect — 27 operation(s) for user management.
  name: IBM API Connect User Management API
  phrasing_intents:
  - id: oauth2_token
    intent: Exchange credentials for an OAuth token
    question: How do I get an access token for the API Connect admin API?
  - id: oauth2_authorize
    intent: Start the OAuth authorization flow
    question: Where do I send a user to log in to my API Connect organization?
  - id: user_registry_list
    intent: List user registries
    question: Which user registries exist across the whole platform?
  - id: user_registry_get
    intent: Get a user registry by name or id
    question: How do I look up a user registry's configuration by its name?
  - id: user_get
    intent: Get a user in a user registry
    question: How do I fetch one user's details from a user registry?
  - id: user_signUp
    intent: Sign up a new user
    question: How do I register a new user through the API?
  - id: user_activate
    intent: Activate a user's sign-up
    question: How do I activate a user after they sign up?
  - id: user_requestPasswordReset
    intent: Send a password reset link
    question: How do I send a user a link to reset their password?
  phrasing_ops: 41
  slug: ibm-api-connect-user-management-api
artifact_total: 213
common:
- group: build
  href: https://artifacts.apis.io/ibm-api-connect/packages/ibm-api-connect-packages.yml
  title: ''
  type: SDKs
  url: packages/ibm-api-connect-packages.yml
- group: build
  href: https://artifacts.apis.io/ibm-api-connect/packages/ibm-api-connect-packages.yml
  title: ''
  type: Packages
  url: packages/ibm-api-connect-packages.yml
- group: agent
  href: https://artifacts.apis.io/ibm-api-connect/agentic-access/ibm-api-connect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ibm-api-connect-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ibm-api-connect/rules/ibm-api-connect-rules.yml
  title: ''
  type: Spectral
  url: rules/ibm-api-connect-rules.yml
- group: design
  href: https://artifacts.apis.io/ibm-api-connect/json-ld/ibm-api-connect-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ibm-api-connect-context.jsonld
- group: design
  href: https://artifacts.apis.io/ibm-api-connect/vocabulary/ibm-api-connect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ibm-api-connect-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ibm-api-connect/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ibm-api-connect/data-model/ibm-api-connect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ibm-api-connect-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ibm-api-connect/security/ibm-api-connect-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ibm-api-connect-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ibm-api-connect/errors/ibm-api-connect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ibm-api-connect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ibm-api-connect/conformance/ibm-api-connect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ibm-api-connect-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ibm-api-connect/llms/ibm-api-connect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ibm-api-connect-llms.txt
- group: auth
  href: https://artifacts.apis.io/ibm-api-connect/well-known/ibm-api-connect-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ibm-api-connect-security.txt
- group: agent
  href: https://artifacts.apis.io/ibm-api-connect/well-known/ibm-api-connect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ibm-api-connect-well-known.yml
- group: other
  href: https://artifacts.apis.io/ibm-api-connect/hosts/ibm-api-connect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ibm-api-connect-hosts.yml
- group: other
  href: https://artifacts.apis.io/ibm-api-connect/vendors/ibm-api-connect-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ibm-api-connect-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ibm.com/
- group: auth
  href: https://artifacts.apis.io/ibm-api-connect/scopes/ibm-api-connect-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ibm-api-connect-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ibm-api-connect/authentication/ibm-api-connect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ibm-api-connect-authentication.yml
- group: other
  href: https://artifacts.apis.io/ibm-api-connect/capabilities/ibm-api-connect-capability-edges.yml
  title: IBM API Connect Business Capability Map
  type: CapabilityMap
  url: capabilities/ibm-api-connect-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ibm-api-connect/plans/ibm-api-connect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ibm-api-connect-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ibm-api-connect/rate-limits/ibm-api-connect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ibm-api-connect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ibm-api-connect/finops/ibm-api-connect-finops.yml
  title: ''
  type: FinOps
  url: finops/ibm-api-connect-finops.yml
- group: other
  href: https://artifacts.apis.io/ibm-api-connect/vendor-facets/ibm-api-connect-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/ibm-api-connect-vendor-facets.yml
- group: other
  title: Ibm
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: start
  title: ''
  type: Signup
  url: https://www.ibm.com/account/reg/signup?formid=urx-53961
- group: auth
  href: https://artifacts.apis.io/ibm-api-connect/security/ibm-api-connect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ibm-api-connect-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ibm-api-connect/security/ibm-api-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ibm-api-connect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ibm.com/products/api-connect
- group: docs
  title: ''
  type: Documentation
  url: https://www.ibm.com/docs/en/api-connect/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ibm.com/docs/en/api-connect/cloud/12.1.1_saas?topic=overview-getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://apic-api.apiconnect.ibmcloud.com/v12/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://apic-api.apiconnect.ibmcloud.com/llms.txt
- group: agent
  title: IBM API Connect 12.1.LATEST
  type: LLMsTxt
  url: https://apic-api.apiconnect.ibmcloud.com/v12/12.1.LATEST/openapi/llms.txt
- group: docs
  title: OpenAPI index (12.1.LATEST)
  type: OpenAPI
  url: https://apic-api.apiconnect.ibmcloud.com/v12/12.1.LATEST/openapi/index.json
- group: auth
  title: ''
  type: Authentication
  url: https://www.ibm.com/docs/en/api-connect/software/12.1.1?topic=reference-api-connect-rest-apis
- group: operate
  title: ''
  type: Support
  url: https://www.ibm.com/mysupport
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ibm.com/products/api-connect/pricing
- group: company
  title: ''
  type: Blog
  url: https://developer.ibm.com/blogs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ibm.com/docs/en/api-connect/cloud/12.1.1_saas?topic=aceaso-whats-new-in-api-connect-enterprise-as-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ibm-apiconnect
- group: operate
  title: ''
  type: Community
  url: https://community.ibm.com/community/user/integration/communities/community-home?CommunityKey=2106cca0-a9f9-45c6-9b28-01a28f39ce47
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/ibm-api-connect
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@IBMTechnology
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ibm.com/support/customer/csol/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ibm.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.platform.saas.ibm.com/status/overview
- group: design
  href: https://artifacts.apis.io/ibm-api-connect/rules/ibm-api-connect-rules.yml
  title: ''
  type: Rules
  url: rules/ibm-api-connect-rules.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/ibm-apiconnect/apic-mcp-server
- group: docs
  title: API Connect Flow Pilot (agent skills and MCP servers)
  type: Documentation
  url: https://www.ibm.com/docs/en/api-connect/software/12.1.1?topic=studio-api-connect-flow-pilot-api-development
- group: other
  title: APIs.json (hosted by IBM)
  type: APIsJSON
  url: https://apic-api.apiconnect.ibmcloud.com/apis.json
- group: other
  title: API Catalog (/.well-known/api-catalog)
  type: APICatalog
  url: https://apic-api.apiconnect.ibmcloud.com/.well-known/api-catalog
- group: agent
  href: https://artifacts.apis.io/ibm-api-connect/mcp/ibm-api-connect-apic-mcp-server.yml
  title: MCP Server (stdio)
  type: X-MCPManifest
  url: mcp/ibm-api-connect-apic-mcp-server.yml
created: '2026-03-16'
description: IBM API Connect is a comprehensive API management platform that enables organizations to create, secure, manage, share, monetize, and analyze APIs across multiple cloud environments. It offers a robust API gateway, developer portal, lifecycle management, strong governance, built-in security, and flexible deployment options, helping teams accelerate API development and delivery.
finops:
- has_sources: true
  method: derived
  name: IBM API Connect Finops
  primary_unit: ''
  service_category: ''
  slug: ibm-api-connect-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ibm-api-connect.png
json_schemas:
- name: Activation
  property_count: 22
  slug: ibm-api-connect-activation
- name: AnalyticsService
  property_count: 27
  slug: ibm-api-connect-analytics-service
- name: AnomalyDetectorCreateRequest
  property_count: 1
  slug: ibm-api-connect-anomaly-detector-create-request
- name: AnomalyDetectorTemplateRequest
  property_count: 2
  slug: ibm-api-connect-anomaly-detector-template-request
- name: AnomalyDetectorUpdateRequest
  property_count: 0
  slug: ibm-api-connect-anomaly-detector-update-request
- name: API_2
  property_count: 43
  slug: ibm-api-connect-api-2
- name: API
  property_count: 43
  slug: ibm-api-connect-api
- name: APICallRecordsProcessResult
  property_count: 1
  slug: ibm-api-connect-apicall-records-process-result
- name: APIKey
  property_count: 22
  slug: ibm-api-connect-apikey
- name: AppList
  property_count: 2
  slug: ibm-api-connect-app-list
- name: App
  property_count: 41
  slug: ibm-api-connect-app
- name: BulkResults
  property_count: 2
  slug: ibm-api-connect-bulk-results
- name: CatalogList
  property_count: 2
  slug: ibm-api-connect-catalog-list
- name: CatalogSetting
  property_count: 48
  slug: ibm-api-connect-catalog-setting
- name: CliResponse
  property_count: 3
  slug: ibm-api-connect-cli-response
- name: CloudAbout
  property_count: 3
  slug: ibm-api-connect-cloud-about
- name: CloudSetting
  property_count: 47
  slug: ibm-api-connect-cloud-setting
- name: CloudTopology
  property_count: 5
  slug: ibm-api-connect-cloud-topology
- name: ComplianceRequest
  property_count: 7
  slug: ibm-api-connect-compliance-request
- name: ComplianceResult
  property_count: 3
  slug: ibm-api-connect-compliance-result
- name: ComplianceResults
  property_count: 3
  slug: ibm-api-connect-compliance-results
- name: ConfigSyncRequest
  property_count: 14
  slug: ibm-api-connect-config-sync-request
- name: ConfiguredAPIUserRegistry
  property_count: 33
  slug: ibm-api-connect-configured-apiuser-registry
- name: ConfiguredGatewayService
  property_count: 57
  slug: ibm-api-connect-configured-gateway-service
- name: ConfiguredHttpTransportSecurityAlias
  property_count: 21
  slug: ibm-api-connect-configured-http-transport-security-alias
- name: ConfiguredJwtProvider
  property_count: 24
  slug: ibm-api-connect-configured-jwt-provider
- name: ConfiguredOauthProvider
  property_count: 31
  slug: ibm-api-connect-configured-oauth-provider
- name: ConfiguredProgrammingPackage
  property_count: 19
  slug: ibm-api-connect-configured-programming-package
- name: ConfiguredTLSClientProfile
  property_count: 29
  slug: ibm-api-connect-configured-tlsclient-profile
- name: ConsumerCatalogEnabled
  property_count: 1
  slug: ibm-api-connect-consumer-catalog-enabled
- name: CreateProjectFilesOrgScopeRequest
  property_count: 2
  slug: ibm-api-connect-create-project-files-org-scope-request
- name: CreateProjectFilesOrgScopeResponse
  property_count: 3
  slug: ibm-api-connect-create-project-files-org-scope-response
- name: CredentialList
  property_count: 2
  slug: ibm-api-connect-credential-list
- name: Credential
  property_count: 18
  slug: ibm-api-connect-credential
- name: DataSourceLimit
  property_count: 2
  slug: ibm-api-connect-data-source-limit
- name: DataSourceList
  property_count: 2
  slug: ibm-api-connect-data-source-list
- name: DataSource
  property_count: 18
  slug: ibm-api-connect-data-source
- name: DiscoveredAPI
  property_count: 30
  slug: ibm-api-connect-discovered-api
- name: DiscoveredAPICalls
  property_count: 1
  slug: ibm-api-connect-discovered-apicalls
- name: DiscoveredAPIFiltersResult
  property_count: 1
  slug: ibm-api-connect-discovered-apifilters-result
- name: DiscoveredAPIList
  property_count: 2
  slug: ibm-api-connect-discovered-apilist
- name: DiscoveredAPIMultipartRequest
  property_count: 1
  slug: ibm-api-connect-discovered-apimultipart-request
- name: DraftAPI
  property_count: 20
  slug: ibm-api-connect-draft-api
- name: DraftList
  property_count: 3
  slug: ibm-api-connect-draft-list
- name: DraftProductMultipart
  property_count: 5
  slug: ibm-api-connect-draft-product-multipart
- name: DraftProduct
  property_count: 17
  slug: ibm-api-connect-draft-product
- name: EmailProviderOrgOwners
  property_count: 5
  slug: ibm-api-connect-email-provider-org-owners
- name: Extension
  property_count: 19
  slug: ibm-api-connect-extension
- name: GatewayPortingAssessmentActionRequest
  property_count: 3
  slug: ibm-api-connect-gateway-porting-assessment-action-request
- name: GatewayPortingAssessmentBulkActionRequest
  property_count: 1
  slug: ibm-api-connect-gateway-porting-assessment-bulk-action-request
- name: GatewayPortingAssessmentCopyApisToProjectRequest
  property_count: 6
  slug: ibm-api-connect-gateway-porting-assessment-copy-apis-to-project-request
- name: GatewayPortingAssessmentCreateProjectRequest
  property_count: 9
  slug: ibm-api-connect-gateway-porting-assessment-create-project-request
- name: GatewayPortingAssessmentDownloadProjectScaffoldingFilesRequest
  property_count: 9
  slug: ibm-api-connect-gateway-porting-assessment-download-project-scaffolding-files-request
- name: GatewayPortingAssessmentListCatalogsResponse
  property_count: 2
  slug: ibm-api-connect-gateway-porting-assessment-list-catalogs-response
- name: GatewayScanCreateRequest
  property_count: 12
  slug: ibm-api-connect-gateway-scan-create-request
- name: GatewayService
  property_count: 45
  slug: ibm-api-connect-gateway-service
- name: GeneratedAPI
  property_count: 18
  slug: ibm-api-connect-generated-api
- name: GeneratedAPIList
  property_count: 2
  slug: ibm-api-connect-generated-apilist
- name: GlobalPolicyPosthook
  property_count: 17
  slug: ibm-api-connect-global-policy-posthook
- name: GlobalPolicy
  property_count: 26
  slug: ibm-api-connect-global-policy
- name: Group_2
  property_count: 19
  slug: ibm-api-connect-group-2
- name: Group
  property_count: 19
  slug: ibm-api-connect-group
- name: IdentityProviderList
  property_count: 2
  slug: ibm-api-connect-identity-provider-list
- name: IntegrationList
  property_count: 2
  slug: ibm-api-connect-integration-list
- name: Integration
  property_count: 17
  slug: ibm-api-connect-integration
- name: InvitationAccept
  property_count: 7
  slug: ibm-api-connect-invitation-accept
- name: InvitationRegister
  property_count: 7
  slug: ibm-api-connect-invitation-register
- name: Invitation
  property_count: 18
  slug: ibm-api-connect-invitation
- name: ItopsplatformList
  property_count: 2
  slug: ibm-api-connect-itopsplatform-list
- name: Itopsplatform
  property_count: 16
  slug: ibm-api-connect-itopsplatform
- name: JwtProvider
  property_count: 18
  slug: ibm-api-connect-jwt-provider
- name: Keystore
  property_count: 21
  slug: ibm-api-connect-keystore
- name: LogSpec
  property_count: 12
  slug: ibm-api-connect-log-spec
- name: McpServerList
  property_count: 2
  slug: ibm-api-connect-mcp-server-list
- name: McpServer
  property_count: 14
  slug: ibm-api-connect-mcp-server
- name: Me
  property_count: 15
  slug: ibm-api-connect-me
- name: MemberInvitation
  property_count: 21
  slug: ibm-api-connect-member-invitation
- name: Member
  property_count: 21
  slug: ibm-api-connect-member
- name: MyPermissionList
  property_count: 2
  slug: ibm-api-connect-my-permission-list
- name: NotificationCreateRequest
  property_count: 3
  slug: ibm-api-connect-notification-create-request
- name: NotificationLanguageList
  property_count: 2
  slug: ibm-api-connect-notification-language-list
- name: NotificationLanguage
  property_count: 23
  slug: ibm-api-connect-notification-language
- name: NotificationStyle
  property_count: 16
  slug: ibm-api-connect-notification-style
- name: NotificationTemplateList
  property_count: 2
  slug: ibm-api-connect-notification-template-list
- name: NotificationTemplate
  property_count: 21
  slug: ibm-api-connect-notification-template
- name: OauthProvider
  property_count: 25
  slug: ibm-api-connect-oauth-provider
- name: OauthRedirect
  property_count: 5
  slug: ibm-api-connect-oauth-redirect
- name: Org_2
  property_count: 15
  slug: ibm-api-connect-org-2
- name: Org
  property_count: 32
  slug: ibm-api-connect-org
- name: OrgSetting
  property_count: 18
  slug: ibm-api-connect-org-setting
- name: OriginatedTaskList
  property_count: 2
  slug: ibm-api-connect-originated-task-list
- name: PaymentMethodTypeList
  property_count: 2
  slug: ibm-api-connect-payment-method-type-list
- name: PaymentMethodType
  property_count: 12
  slug: ibm-api-connect-payment-method-type
- name: PlanList
  property_count: 2
  slug: ibm-api-connect-plan-list
- name: Plan
  property_count: 20
  slug: ibm-api-connect-plan
- name: Policy
  property_count: 25
  slug: ibm-api-connect-policy
- name: PortalChatbot
  property_count: 5
  slug: ibm-api-connect-portal-chatbot
- name: PrimaryEventList
  property_count: 2
  slug: ibm-api-connect-primary-event-list
- name: PrimaryEvent
  property_count: 21
  slug: ibm-api-connect-primary-event
- name: Product_2
  property_count: 43
  slug: ibm-api-connect-product-2
- name: Product
  property_count: 43
  slug: ibm-api-connect-product
- name: ProjectFileList
  property_count: 2
  slug: ibm-api-connect-project-file-list
- name: ProjectFile
  property_count: 17
  slug: ibm-api-connect-project-file
- name: ProjectList
  property_count: 2
  slug: ibm-api-connect-project-list
- name: Project
  property_count: 12
  slug: ibm-api-connect-project
- name: PromotionResult
  property_count: 2
  slug: ibm-api-connect-promotion-result
- name: QueryRequest
  property_count: 6
  slug: ibm-api-connect-query-request
- name: QueryTransferOwnerRequest
  property_count: 1
  slug: ibm-api-connect-query-transfer-owner-request
- name: QueryUpdateRequest
  property_count: 4
  slug: ibm-api-connect-query-update-request
- name: QuotaList
  property_count: 2
  slug: ibm-api-connect-quota-list
- name: Quota
  property_count: 17
  slug: ibm-api-connect-quota
- name: RateLimitNotificationReport
  property_count: 1
  slug: ibm-api-connect-rate-limit-notification-report
- name: RegistrationList
  property_count: 2
  slug: ibm-api-connect-registration-list
- name: Registration
  property_count: 17
  slug: ibm-api-connect-registration
- name: ResourceServiceStatusList
  property_count: 2
  slug: ibm-api-connect-resource-service-status-list
- name: Role
  property_count: 20
  slug: ibm-api-connect-role
- name: Rule
  property_count: 21
  slug: ibm-api-connect-rule
- name: RulesetRequest
  property_count: 7
  slug: ibm-api-connect-ruleset-request
- name: RulesetResponseList
  property_count: 2
  slug: ibm-api-connect-ruleset-response-list
- name: Ruleset
  property_count: 20
  slug: ibm-api-connect-ruleset
- name: RulesetsByDocumentsRequest
  property_count: 5
  slug: ibm-api-connect-rulesets-by-documents-request
- name: RulesetsByDocumentsResponseList
  property_count: 3
  slug: ibm-api-connect-rulesets-by-documents-response-list
- name: Scan
  property_count: 29
  slug: ibm-api-connect-scan
- name: ScheduledReportCreateRequest
  property_count: 7
  slug: ibm-api-connect-scheduled-report-create-request
- name: ScheduledReportUpdateRequest
  property_count: 12
  slug: ibm-api-connect-scheduled-report-update-request
- name: ScrollRequest
  property_count: 3
  slug: ibm-api-connect-scroll-request
- name: Service
  property_count: 13
  slug: ibm-api-connect-service
- name: Setting
  property_count: 6
  slug: ibm-api-connect-setting
- name: SettingsBody
  property_count: 6
  slug: ibm-api-connect-settings-body
- name: Space
  property_count: 28
  slug: ibm-api-connect-space
- name: StrategyList
  property_count: 2
  slug: ibm-api-connect-strategy-list
- name: Strategy
  property_count: 29
  slug: ibm-api-connect-strategy
- name: SubscriberEventList
  property_count: 2
  slug: ibm-api-connect-subscriber-event-list
- name: SubscriberEvent
  property_count: 21
  slug: ibm-api-connect-subscriber-event
- name: SubscriptionList
  property_count: 2
  slug: ibm-api-connect-subscription-list
- name: Subscription
  property_count: 25
  slug: ibm-api-connect-subscription
- name: TaskHistory
  property_count: 28
  slug: ibm-api-connect-task-history
- name: TaskQueue
  property_count: 20
  slug: ibm-api-connect-task-queue
- name: Task
  property_count: 27
  slug: ibm-api-connect-task
- name: Team
  property_count: 20
  slug: ibm-api-connect-team
- name: TLSClientProfile
  property_count: 37
  slug: ibm-api-connect-tlsclient-profile
- name: TLSServerProfile
  property_count: 22
  slug: ibm-api-connect-tlsserver-profile
- name: User_2
  property_count: 23
  slug: ibm-api-connect-user-2
- name: UserGroupList
  property_count: 2
  slug: ibm-api-connect-user-group-list
- name: UserGroup
  property_count: 16
  slug: ibm-api-connect-user-group
- name: UserInformation
  property_count: 4
  slug: ibm-api-connect-user-information
- name: UserRegistry_2
  property_count: 18
  slug: ibm-api-connect-user-registry-2
- name: UserRegistry
  property_count: 38
  slug: ibm-api-connect-user-registry
- name: User
  property_count: 31
  slug: ibm-api-connect-user
- name: ValidationPublishMultipart
  property_count: 3
  slug: ibm-api-connect-validation-publish-multipart
- name: ValidationResults
  property_count: 4
  slug: ibm-api-connect-validation-results
- name: Webhook
  property_count: 31
  slug: ibm-api-connect-webhook
- name: WsdlServices
  property_count: 2
  slug: ibm-api-connect-wsdl-services
jsonld:
- class_count: 120
  name: Ibm Api Connect Context
  property_count: 428
  slug: ibm-api-connect-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-10-15'
name: IBM API Connect
nav: Providers
network: true
overview: 'IBM API Connect publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Platform - Cloud Management API, Analytics API, Consumer Analytics API, and 41 more. Tagged areas include API Gateway, API Management, Developer Portal, Developer Tools, and IBM.


  The IBM API Connect catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IBM API Connect''s developer surface includes authentication, signup flow, documentation, getting-started guide, API reference, support, pricing, and 46 more developer resources.'
plans:
- name: IBM API Connect Plans Pricing
  plan_count: 6
  slug: ibm-api-connect-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: IBM API Connect Rate Limits
  slug: ibm-api-connect-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: IBM API Connect API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: ibm-api-connect-rules
scopes:
- name: IBM API Connect Scopes
  scope_count: 35
  slug: ibm-api-connect-scopes
  summary_line: 35 scopes · password/authorizationCode/implicit/clientCredentials
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.08
  coverage:
    artifact_dirs: 40
    catalog_earned: 80.3
    catalog_earned_first_party: 24.0
    catalog_gap: 34.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 8.3
    contract_quality: 60.0
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 71.4
  previous_composite: 62.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 2.3
      total: 44
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ibm-api-connect/ibm-api-connect-2026-06-20T183145.png
security:
- kind: authentication
  name: IBM API Connect Authentication
  slug: ibm-api-connect-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: IBM API Connect Domain Security
  slug: ibm-api-connect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IBM API Connect Vulnerability Disclosure
  slug: ibm-api-connect-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 5
skills:
- name: ibm-api-connect-configured-xslt-transformation-alias-create
  slug: ibm-api-connect-configured-xslt-transformation-alias-create-
  url: https://artifacts.apis.io/ibm-api-connect/skills/ibm-api-connect-configured-xslt-transformation-alias-create-.md
- name: ibm-api-connect-configured-xslt-transformation-alias-create
  slug: ibm-api-connect-configured-xslt-transformation-alias-create
  url: https://artifacts.apis.io/ibm-api-connect/skills/ibm-api-connect-configured-xslt-transformation-alias-create.md
- name: ibm-api-connect-create-get-xslt-alias
  slug: ibm-api-connect-create-get-xslt-alias
  url: https://artifacts.apis.io/ibm-api-connect/skills/ibm-api-connect-create-get-xslt-alias.md
- name: ibm-api-connect-create-list-apps
  slug: ibm-api-connect-create-list-apps
  url: https://artifacts.apis.io/ibm-api-connect/skills/ibm-api-connect-create-list-apps.md
- name: ibm-api-connect-list-product-by-name-version
  slug: ibm-api-connect-list-product-by-name-version
  url: https://artifacts.apis.io/ibm-api-connect/skills/ibm-api-connect-list-product-by-name-version.md
slug: ibm-api-connect
tags:
- API Gateway
- API Management
- Developer Portal
- Developer Tools
- IBM
website: https://www.ibm.com/products/api-connect
---
