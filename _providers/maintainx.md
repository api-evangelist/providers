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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 128
  human_in_the_loop: 0
  name: MaintainX Agentic Access
  operation_count: 195
  slug: maintainx-agentic-access
  summary_line: 195 operations · 128 acting
api_count: 1
apis:
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Asset Criticalities
  name: MaintainX Asset Criticalities API
  phrasing_intents:
  - id: getAssetcriticalities
    intent: List asset criticality levels
    question: What criticality levels are defined for my assets?
  - id: getAssetcriticalitiesById
    intent: Get an asset criticality
    question: What does a specific asset criticality level define?
  phrasing_ops: 2
  slug: maintainx-asset-criticalities-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Asset Custom Statuses
  name: MaintainX Asset Custom Statuses API
  phrasing_intents:
  - id: postAssetcustomstatuses
    intent: Create an asset custom status
    question: How do I add a new custom status type for assets?
  - id: getAssetcustomstatuses
    intent: List asset custom statuses
    question: What custom statuses are defined for assets in my organization?
  - id: getAssetcustomstatusesById
    intent: Get an asset custom status
    question: What label and base status does a specific asset custom status have?
  - id: patchAssetcustomstatusesById
    intent: Update an asset custom status
    question: Can I rename an existing asset custom status?
  - id: deleteAssetcustomstatusesById
    intent: Delete an asset custom status
    question: How do I remove a custom status type from assets?
  phrasing_ops: 5
  slug: maintainx-asset-custom-statuses-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Asset Statuses
  name: MaintainX Asset Statuses API
  phrasing_intents:
  - id: getAssetstatuses
    intent: List asset statuses
    question: What statuses can an asset be in?
  - id: patchAssetstatusesById
    intent: Set an asset's status
    question: How do I mark an asset as down?
  phrasing_ops: 2
  slug: maintainx-asset-statuses-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Assets
  name: MaintainX Assets API
  phrasing_intents:
  - id: postAssets
    intent: Create an asset
    question: How do I add a new piece of equipment to MaintainX?
  - id: getAssets
    intent: List assets
    question: Which assets are in a particular location?
  - id: getAssetsExternalByExternalId
    intent: Get an asset by external ID
    question: How do I look up an asset using the ID from my ERP?
  - id: patchAssetsExternalByExternalId
    intent: Upsert an asset by external ID
    question: How do I create or update an asset using my own external ID?
  - id: deleteAssetsExternalByExternalId
    intent: Delete an asset by external ID
    question: How do I remove an asset when I know its external ID?
  - id: getAssetsById
    intent: Get an asset
    question: What details are stored for a specific asset?
  - id: patchAssetsById
    intent: Update an asset
    question: How do I change the location or team on an existing asset?
  - id: deleteAssetsById
    intent: Delete an asset
    question: How do I delete an asset from my inventory?
  phrasing_ops: 12
  slug: maintainx-assets-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Categories
  name: MaintainX Categories API
  phrasing_intents:
  - id: postCategories
    intent: Create an asset category
    question: How do I create a new category for organizing assets?
  - id: getCategories
    intent: List asset categories
    question: What categories are available for organizing assets?
  - id: getCategoriesById
    intent: Get an asset category
    question: What label and description does a specific category have?
  - id: patchCategoriesById
    intent: Update an asset category
    question: Can I rename an existing category?
  - id: deleteCategoriesById
    intent: Delete an asset category
    question: How do I delete a category I no longer use?
  phrasing_ops: 5
  slug: maintainx-categories-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Conversations
  name: MaintainX Conversations API
  phrasing_intents:
  - id: getConversations
    intent: List conversations
    question: How do I list conversations in a MaintainX organization?
  - id: getConversationsByIdMembers
    intent: List members of a conversation
    question: Who are the members of a conversation?
  - id: postConversationsByIdMessages
    intent: Send a message to a conversation
    question: How do I post a message to a conversation?
  phrasing_ops: 3
  slug: maintainx-conversations-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Custom Fields
  name: MaintainX Custom Fields API
  phrasing_intents:
  - id: postCustomfieldsByEntity
    intent: Create a custom field on an entity
    question: How do I add a custom field to work orders?
  - id: getCustomfieldsByEntity
    intent: List custom fields on an entity
    question: What custom fields are defined on work orders?
  - id: patchCustomfieldsByEntityById
    intent: Edit a custom field
    question: How do I rename or reposition an existing custom field?
  - id: deleteCustomfieldsByEntityById
    intent: Delete a custom field
    question: How do I remove a custom field from an entity?
  phrasing_ops: 4
  slug: maintainx-custom-fields-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Locations
  name: MaintainX Locations API
  phrasing_intents:
  - id: postLocations
    intent: Create a location
    question: How do I add a new location to MaintainX?
  - id: getLocations
    intent: List locations
    question: Which locations are set up in my organization?
  - id: getLocationsExternalByExternalId
    intent: Get a location by external ID
    question: How do I look up a location using the ID from my ERP?
  - id: patchLocationsExternalByExternalId
    intent: Upsert a location by external ID
    question: How do I create or update a location using an external ID?
  - id: deleteLocationsExternalByExternalId
    intent: Delete a location by external ID
    question: How do I remove a location that was imported from my ERP?
  - id: getLocationsById
    intent: Get a location
    question: How do I see the details of one location?
  - id: patchLocationsById
    intent: Update a location
    question: How do I change a location's address or barcode?
  - id: deleteLocationsById
    intent: Delete a location
    question: How do I remove a location from my accounts?
  phrasing_ops: 11
  slug: maintainx-locations-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Preventive Maintenance Plans
  name: MaintainX Maintenance Plans API
  phrasing_intents:
  - id: postMaintenanceplans
    intent: Create a maintenance plan
    question: How do I schedule recurring work orders for an asset?
  - id: getMaintenanceplans
    intent: List maintenance plans
    question: Which recurring maintenance plans are set up for my assets?
  - id: postMaintenanceplansWorkorderblueprints
    intent: Create a maintenance plan work order blueprint
    question: How do I define the steps and time estimate for work orders generated by a maintenance plan?
  - id: getMaintenanceplansById
    intent: Get a maintenance plan
    question: What recurrence and work order blueprint does a specific maintenance plan use?
  - id: patchMaintenanceplansById
    intent: Update a maintenance plan
    question: How do I change the recurrence or work order blueprint of an existing maintenance plan?
  - id: deleteMaintenanceplansById
    intent: Delete a maintenance plan
    question: How do I remove a maintenance plan I no longer need?
  phrasing_ops: 6
  slug: maintainx-maintenance-plans-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Manufacturers and Models
  name: MaintainX Manufacturers API
  phrasing_intents:
  - id: getManufacturers
    intent: List equipment manufacturers
    question: Which equipment manufacturers are registered in my organization?
  - id: postManufacturers
    intent: Create an equipment manufacturer
    question: How do I add a new equipment manufacturer to MaintainX?
  - id: getManufacturersById
    intent: Get an equipment manufacturer
    question: What details are stored for one equipment manufacturer?
  - id: getModels
    intent: List equipment models
    question: Which equipment models are available in my organization?
  - id: postModels
    intent: Create an equipment model
    question: How do I register a new equipment model?
  - id: getModelsById
    intent: Get an equipment model
    question: What details are stored for one equipment model?
  phrasing_ops: 6
  slug: maintainx-manufacturers-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Meter Readings
  name: MaintainX Meter Readings API
  phrasing_intents:
  - id: postMeterreadings
    intent: Create meter readings in bulk
    question: How do I send a batch of meter readings from my IoT meters?
  - id: getMeterreadingsById
    intent: Get one meter reading
    question: What values were recorded in a specific meter reading?
  phrasing_ops: 2
  slug: maintainx-meter-readings-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Meter Triggers
  name: MaintainX Meter Triggers API
  phrasing_intents:
  - id: postMetertriggers
    intent: Create a meter trigger
    question: How do I create a trigger that opens a work order when a meter hits a threshold?
  - id: getMetertriggers
    intent: List meter triggers
    question: Which meters have triggers set up to generate work orders?
  - id: getMetertriggersById
    intent: Get a meter trigger
    question: What meters and thresholds does a specific meter trigger use?
  - id: patchMetertriggersById
    intent: Update a meter trigger
    question: Can I change the meters or thresholds on an existing meter trigger?
  - id: deleteMetertriggersById
    intent: Delete a meter trigger
    question: How do I stop a meter trigger from creating work orders?
  - id: putMetertriggersByIdThumbnailByFilename
    intent: Set a meter trigger's work order template thumbnail
    question: How do I upload a thumbnail image for a meter trigger's work order template?
  - id: patchMetertriggersByIdWorkordertemplates
    intent: Update a meter trigger's work order template
    question: Can I change the procedure template used by a meter trigger's work order template?
  - id: putMetertriggersByIdWorkordertemplatesAttachmentsByFilename
    intent: Replace an attachment on a work order template
    question: How do I swap an existing attachment on a work order template?
  phrasing_ops: 9
  slug: maintainx-meter-triggers-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Meters
  name: MaintainX Meters API
  phrasing_intents:
  - id: postMeters
    intent: Create a meter
    question: How do I create a meter for an asset?
  - id: getMeters
    intent: List meters
    question: Which meters are attached to a given asset?
  - id: getMetersById
    intent: Get a meter
    question: What unit and reading frequency does a meter have?
  - id: patchMetersById
    intent: Update a meter
    question: Can I change the unit of an existing meter?
  - id: deleteMetersById
    intent: Delete a meter
    question: How do I remove a meter?
  phrasing_ops: 5
  slug: maintainx-meters-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: OpenAPI Specification Documentation
  name: MaintainX OpenAPI Documentation API
  phrasing_intents:
  - id: getVersions
    intent: List available API versions
    question: Which versions of the MaintainX API are available?
  phrasing_ops: 1
  slug: maintainx-openapi-documentation-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Organizations
  name: MaintainX Organizations API
  phrasing_intents:
  - id: getOrganizations
    intent: List my organizations
    question: Which organizations do I have access to?
  phrasing_ops: 1
  slug: maintainx-organizations-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Part Transfer Requests
  name: MaintainX Part Transfer Requests API
  phrasing_intents:
  - id: postParttransferrequests
    intent: Request a transfer of parts
    question: How do I request a transfer of parts from one organization to another?
  - id: getParttransferrequests
    intent: List part transfer requests
    question: Which parts have been requested for transfer between organizations?
  - id: getParttransferrequestsById
    intent: Get a part transfer request
    question: What are the details of one part transfer request?
  - id: patchParttransferrequestsById
    intent: Update a part transfer request
    question: How do I approve or decline a part transfer request?
  phrasing_ops: 4
  slug: maintainx-part-transfer-requests-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Parts
  name: MaintainX Parts API
  phrasing_intents:
  - id: postParts
    intent: Create a part
    question: How do I add a new spare part to MaintainX?
  - id: getParts
    intent: List parts
    question: Which spare parts are in stock across my organization?
  - id: getPartsExternalByExternalId
    intent: Get a part by external ID
    question: How do I look up a part using the ID from my ERP?
  - id: patchPartsExternalByExternalId
    intent: Upsert a part by external ID
    question: How do I create a part or update it if it already exists, keyed on my external ID?
  - id: deletePartsExternalByExternalId
    intent: Delete a part by external ID
    question: Can I remove a part from MaintainX using its external ID?
  - id: getPartsById
    intent: Get a part
    question: How do I see the details of one part?
  - id: patchPartsById
    intent: Update a part
    question: How do I change the unit cost of an existing part?
  - id: deletePartsById
    intent: Delete a part
    question: How do I delete a part by its internal ID?
  phrasing_ops: 11
  slug: maintainx-parts-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Procedure Template Rows
  name: MaintainX Procedure Template Rows API
  phrasing_intents:
  - id: patchProceduretemplaterowsById
    intent: Update a procedure template row
    question: Can I change the label or description of a procedure template row?
  - id: deleteProceduretemplaterowsById
    intent: Delete a procedure template row
    question: How do I delete a row from a procedure template?
  - id: deleteProceduretemplaterowsByIdAttachments
    intent: Remove an attachment from a procedure template row
    question: How do I remove an attachment from a procedure template row?
  - id: putProceduretemplaterowsByIdAttachmentsByFilename
    intent: Replace a procedure template row attachment
    question: How do I upload a new file as an attachment on a procedure template row?
  phrasing_ops: 4
  slug: maintainx-procedure-template-rows-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Procedure Templates
  name: MaintainX Procedure Templates API
  phrasing_intents:
  - id: postProceduretemplates
    intent: Create a procedure template
    question: How do I save a reusable procedure template for work order steps?
  - id: getProceduretemplates
    intent: List procedure templates
    question: What procedure templates are available for creating work orders?
  - id: getProceduretemplatesById
    intent: Get a procedure template
    question: What steps and fields does a specific procedure template contain?
  - id: patchProceduretemplatesById
    intent: Update a procedure template
    question: How do I rename a procedure template or change its steps?
  - id: deleteProceduretemplatesById
    intent: Delete a procedure template
    question: How do I delete a procedure template I no longer use?
  phrasing_ops: 5
  slug: maintainx-procedure-templates-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Purchase Orders
  name: MaintainX Purchase Orders API
  phrasing_intents:
  - id: postPurchaseorders
    intent: Create a purchase order
    question: How do I create a purchase order for a vendor?
  - id: getPurchaseorders
    intent: List purchase orders
    question: Which purchase orders have been created or updated recently?
  - id: getPurchaseordersById
    intent: Get a purchase order
    question: What items and costs are on a specific purchase order?
  - id: patchPurchaseordersById
    intent: Update a purchase order
    question: Can I change the due date or vendor on an existing purchase order?
  - id: deletePurchaseordersById
    intent: Delete a purchase order
    question: How do I delete a purchase order?
  - id: putPurchaseordersByIdAttachmentsByFilename
    intent: Replace a purchase order attachment
    question: How do I upload a new file as an attachment to a purchase order?
  - id: deletePurchaseordersByIdAttachmentsByFilename
    intent: Remove a purchase order attachment
    question: How do I remove an attachment from a purchase order?
  - id: postPurchaseordersByIdComments
    intent: Comment on a purchase order
    question: How do I add a comment to a purchase order?
  phrasing_ops: 12
  slug: maintainx-purchase-orders-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Root Cause Analysis Reports
  name: MaintainX Root Cause Analysis Reports API
  phrasing_intents:
  - id: getRootcauseanalysisreports
    intent: List root cause analysis reports
    question: Which root cause analysis reports have been filed?
  - id: getRootcauseanalysisreportsById
    intent: Get a root cause analysis report
    question: What did a specific root cause analysis report find?
  phrasing_ops: 2
  slug: maintainx-root-cause-analysis-reports-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: <h1>Webhooks in MaintainX</h1> <h2>What are Webhooks?</h2> <p>Webhooks are HTTP callbacks that allow different systems to communicate with each other in real-time. They're like automated messengers th
  name: MaintainX Subscriptions & Webhooks API
  phrasing_intents:
  - id: postSubscriptions
    intent: Create a new subscription
    question: How do I create an annual subscription for a customer?
  - id: getSubscriptionsById
    intent: Get a webhook subscription
    question: What event type and URL does a given webhook subscription use?
  - id: patchSubscriptionsById
    intent: Update a webhook subscription
    question: Can I change the URL a webhook subscription posts to?
  - id: deleteSubscriptionsById
    intent: Remove a webhook subscription
    question: How do I unsubscribe from webhooks by removing the subscription?
  - id: getSubscriptionsByIdSecret
    intent: Get a webhook subscription's secret
    question: Where do I find the signing secret for a webhook subscription?
  phrasing_ops: 5
  slug: maintainx-subscriptions-webhooks-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Teams
  name: MaintainX Teams API
  phrasing_intents:
  - id: postTeams
    intent: Create a maintenance team
    question: How do I create a new maintenance team?
  - id: getTeams
    intent: List maintenance teams
    question: Which maintenance teams exist in my organization?
  - id: getTeamsById
    intent: Get a maintenance team
    question: What are the details of one maintenance team?
  - id: patchTeamsById
    intent: Update a team
    question: Can I rename a team without triggering its webhooks?
  - id: deleteTeamsById
    intent: Delete a maintenance team
    question: How do I delete a maintenance team?
  - id: postTeamsByIdMembers
    intent: Add a user to a team
    question: How do I add a technician to a maintenance team?
  - id: getTeamsByIdMembers
    intent: List a team's members
    question: Who are the members of a maintenance team?
  - id: patchTeamsByTeamIdMembersByUserId
    intent: Change a team member's role
    question: Can I change a technician's role within a team?
  phrasing_ops: 9
  slug: maintainx-teams-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Users
  name: MaintainX Users API
  phrasing_intents:
  - id: postUsers
    intent: Create a user
    question: How do I add a new technician to my organization?
  - id: getUsers
    intent: List users in an organization
    question: Who are the users in my organization?
  - id: getUsersById
    intent: Get a user
    question: What role and hourly rate does a specific user have?
  - id: patchUsersById
    intent: Update a user
    question: How do I change a user's role or hourly rate?
  - id: deleteUsersById
    intent: Remove a user from the organization
    question: How do I delete a technician from my organization?
  - id: postUsersByIdMessages
    intent: Send a direct message to a user
    question: How do I message a technician directly?
  - id: postWorkShifts
    intent: Set daily work shifts for users
    question: How do I set a technician's daily shift capacity?
  phrasing_ops: 7
  slug: maintainx-users-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Vendors
  name: MaintainX Vendors API
  phrasing_intents:
  - id: postVendors
    intent: Create a vendor
    question: How do I add a new vendor to MaintainX?
  - id: getVendors
    intent: List vendors
    question: Which vendors are registered in my organization?
  - id: getVendorsById
    intent: Get a vendor
    question: What are the details of one vendor?
  - id: patchVendorsById
    intent: Update a vendor
    question: Can I rename an existing vendor?
  - id: deleteVendorsById
    intent: Delete a vendor
    question: How do I remove a vendor from my organization?
  - id: putVendorsByIdAttachmentsByFilename
    intent: Upload a vendor attachment
    question: How do I upload a document to a vendor?
  - id: deleteVendorsByIdAttachmentsByFilename
    intent: Remove a vendor attachment
    question: Can I delete a file attached to a vendor?
  - id: postVendorsByIdContacts
    intent: Add a contact to a vendor
    question: How do I add a contact to a vendor?
  phrasing_ops: 13
  slug: maintainx-vendors-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Work Orders
  name: MaintainX Work Orders API
  phrasing_intents:
  - id: postWorkorders
    intent: Create a work order
    question: How do I create a new maintenance work order?
  - id: getWorkorders
    intent: List work orders
    question: How do I list maintenance work orders assigned to a technician?
  - id: getWorkordersExternalByExternalId
    intent: Get a work order by external ID
    question: How do I look up a work order using an external ID?
  - id: patchWorkordersExternalByExternalId
    intent: Upsert a work order by external ID
    question: How do I create or update a work order using an external ID?
  - id: deleteWorkordersExternalByExternalId
    intent: Delete a work order by external ID
    question: How do I delete a work order using its external ID?
  - id: getWorkordersById
    intent: Get a work order by its ID
    question: How do I look up one maintenance work order by its MaintainX ID?
  - id: patchWorkordersById
    intent: Update a work order
    question: How do I change the due date or assignee of a work order?
  - id: deleteWorkordersById
    intent: Delete a work order
    question: How do I delete a work order by its ID?
  phrasing_ops: 22
  slug: maintainx-work-orders-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations for Work Permits
  name: MaintainX Work Permits API
  phrasing_intents:
  - id: postWorkPermitsByIdSign
    intent: Sign a work permit
    question: How do I sign a work permit with an external link?
  phrasing_ops: 1
  slug: maintainx-work-permits-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Work Request Portals
  name: MaintainX Work Request Portals API
  phrasing_intents:
  - id: postWorkrequestportals
    intent: Create a work request portal
    question: How do I let customers submit work requests through a portal?
  - id: getWorkrequestportals
    intent: List work request portals
    question: Which work request portals exist in my organization?
  - id: getWorkrequestportalsById
    intent: Get a work request portal
    question: What contact and location are set on a specific portal?
  - id: patchWorkrequestportalsById
    intent: Update a work request portal
    question: Can I change the welcome text on an existing portal?
  - id: deleteWorkrequestportalsById
    intent: Delete a work request portal
    question: How do I remove a portal we no longer use?
  phrasing_ops: 5
  slug: maintainx-work-request-portals-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Work Requests
  name: MaintainX Work Requests API
  phrasing_intents:
  - id: postWorkrequests
    intent: Create a work request
    question: How do I create a new work request for an asset?
  - id: getWorkrequests
    intent: List work requests
    question: How do I list work requests for an asset or location?
  - id: getWorkrequestsExternalByExternalId
    intent: Get a work request by external ID
    question: How do I look up a work request using its external ID?
  - id: patchWorkrequestsExternalByExternalId
    intent: Upsert a work request by external ID
    question: How do I create or update a work request using an external ID?
  - id: deleteWorkrequestsExternalByExternalId
    intent: Delete a work request by external ID
    question: How do I delete a work request using its external ID?
  - id: getWorkrequestsById
    intent: Retrieve a work request by its MaintainX ID
    question: Can I look up a single work request using its internal MaintainX ID?
  - id: deleteWorkrequestsById
    intent: Delete a work request by its MaintainX ID
    question: How do I permanently remove a work request using its internal ID?
  - id: patchWorkrequestsById
    intent: Update a work request
    question: How do I change the priority or approver team of an existing work request?
  phrasing_ops: 11
  slug: maintainx-work-requests-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Customers
  name: MaintainX Customers API
  phrasing_intents:
  - id: getCustomers
    intent: List customers
    question: Who are my customers?
  - id: postCustomers
    intent: Create a customer
    question: How do I add a new customer?
  - id: getCustomersById
    intent: Get a customer
    question: What details are stored for one customer?
  - id: patchCustomersById
    intent: Update a customer
    question: How do I rename an existing customer?
  phrasing_ops: 4
  slug: maintainx-customers-api
- baseURL: https://api.getmaintainx.com/v1
  baseurl_source: declared
  description: Operations on Rotation Schedules (custom work rotations)
  name: MaintainX Rotation Schedules API
  phrasing_intents:
  - id: getRotationschedules
    intent: List rotation schedules
    question: Which work rotation schedules are set up in my organization?
  - id: postRotationschedules
    intent: Create a custom work rotation
    question: How do I create a custom rotation schedule that assigns specific users?
  - id: getRotationschedulesById
    intent: Get a rotation schedule
    question: What days and users are in a particular rotation schedule?
  - id: deleteRotationschedulesById
    intent: Delete a rotation schedule
    question: How do I delete a rotation schedule and unassign everyone on it?
  - id: patchRotationschedulesById
    intent: Update a rotation schedule
    question: Can I change the days or start date of an existing rotation?
  - id: getRotationschedulesByIdAssignedusers
    intent: List users assigned to a rotation
    question: Which users are currently assigned to a rotation schedule?
  phrasing_ops: 6
  slug: maintainx-rotation-schedules-api
artifact_total: 72
asyncapis:
- description: ''
  name: Maintainx Webhooks
  slug: maintainx-webhooks
collections:
- collection_type: open
  name: MaintainX Asset Criticalities API
  slug: open-maintainx-asset-criticalities-api
- collection_type: open
  name: MaintainX Asset Criticalities Asset Custom Statuses API
  slug: open-maintainx-asset-custom-statuses-api
- collection_type: open
  name: MaintainX Asset Criticalities Asset Statuses API
  slug: open-maintainx-asset-statuses-api
- collection_type: open
  name: MaintainX Asset Criticalities Assets API
  slug: open-maintainx-assets-api
- collection_type: open
  name: MaintainX Asset Criticalities Categories API
  slug: open-maintainx-categories-api
- collection_type: open
  name: MaintainX Asset Criticalities Conversations API
  slug: open-maintainx-conversations-api
- collection_type: open
  name: MaintainX Asset Criticalities Custom Fields API
  slug: open-maintainx-custom-fields-api
- collection_type: open
  name: MaintainX Asset Criticalities Locations API
  slug: open-maintainx-locations-api
- collection_type: open
  name: MaintainX Asset Criticalities Maintenance Plans API
  slug: open-maintainx-maintenance-plans-api
- collection_type: open
  name: MaintainX Asset Criticalities Manufacturers API
  slug: open-maintainx-manufacturers-api
- collection_type: open
  name: MaintainX Asset Criticalities Meter Readings API
  slug: open-maintainx-meter-readings-api
- collection_type: open
  name: MaintainX Asset Criticalities Meter Triggers API
  slug: open-maintainx-meter-triggers-api
- collection_type: open
  name: MaintainX Asset Criticalities Meters API
  slug: open-maintainx-meters-api
- collection_type: open
  name: MaintainX Asset Criticalities OpenAPI Documentation API
  slug: open-maintainx-openapi-documentation-api
- collection_type: open
  name: MaintainX Asset Criticalities Organizations API
  slug: open-maintainx-organizations-api
- collection_type: open
  name: MaintainX Asset Criticalities Part Transfer Requests API
  slug: open-maintainx-part-transfer-requests-api
- collection_type: open
  name: MaintainX Asset Criticalities Parts API
  slug: open-maintainx-parts-api
- collection_type: open
  name: MaintainX Asset Criticalities Procedure Template Rows API
  slug: open-maintainx-procedure-template-rows-api
- collection_type: open
  name: MaintainX Asset Criticalities Procedure Templates API
  slug: open-maintainx-procedure-templates-api
- collection_type: open
  name: MaintainX Asset Criticalities Purchase Orders API
  slug: open-maintainx-purchase-orders-api
- collection_type: open
  name: MaintainX Asset Criticalities Root Cause Analysis Reports API
  slug: open-maintainx-root-cause-analysis-reports-api
- collection_type: open
  name: MaintainX Asset Criticalities Subscriptions & Webhooks API
  slug: open-maintainx-subscriptions-webhooks-api
- collection_type: open
  name: MaintainX Asset Criticalities Teams API
  slug: open-maintainx-teams-api
- collection_type: open
  name: MaintainX Asset Criticalities Users API
  slug: open-maintainx-users-api
- collection_type: open
  name: MaintainX Asset Criticalities Vendors API
  slug: open-maintainx-vendors-api
- collection_type: open
  name: MaintainX Asset Criticalities Work Orders API
  slug: open-maintainx-work-orders-api
- collection_type: open
  name: MaintainX Asset Criticalities Work Permits API
  slug: open-maintainx-work-permits-api
- collection_type: open
  name: MaintainX Asset Criticalities Work Request Portals API
  slug: open-maintainx-work-request-portals-api
- collection_type: open
  name: MaintainX Asset Criticalities Work Requests API
  slug: open-maintainx-work-requests-api
common:
- group: commercial
  href: https://artifacts.apis.io/maintainx/plans/maintainx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maintainx-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/maintainx/overview
- group: other
  href: https://artifacts.apis.io/maintainx/capabilities/maintainx-capability-edges.yml
  title: MaintainX Business Capability Map
  type: CapabilityMap
  url: capabilities/maintainx-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.getmaintainx.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.getmaintainx.com/v1/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.getmaintainx.com/v1/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.getmaintainx.com/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api.getmaintainx.com/v1/docs
- group: operate
  title: ''
  type: Support
  url: https://help.getmaintainx.com
- group: company
  title: ''
  type: Blog
  url: https://www.getmaintainx.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maintainx
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getmaintainx.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.getmaintainx.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.getmaintainx.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getmaintainx.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getmaintainx.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getmaintainx.com
- group: operate
  href: https://artifacts.apis.io/maintainx/changelog/maintainx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/maintainx-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.getmaintainx.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getmaintainx.com
- group: auth
  title: ''
  type: Compliance
  url: https://www.getmaintainx.com/security
- group: agent
  href: https://artifacts.apis.io/maintainx/llms/maintainx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maintainx-llms.txt
- group: operate
  href: https://artifacts.apis.io/maintainx/rate-limits/maintainx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maintainx-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/maintainx/asyncapi/maintainx-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/maintainx-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/maintainx/mcp/maintainx-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/maintainx-mcp.yml
- group: design
  href: https://artifacts.apis.io/maintainx/conventions/maintainx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/maintainx-conventions.yml
- group: design
  href: https://artifacts.apis.io/maintainx/errors/maintainx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maintainx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maintainx/lifecycle/maintainx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/maintainx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/maintainx/conformance/maintainx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maintainx-conformance.yml
- group: design
  href: https://artifacts.apis.io/maintainx/data-model/maintainx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maintainx-data-model.yml
- group: other
  href: https://artifacts.apis.io/maintainx/overlays/maintainx-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/maintainx-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/maintainx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/maintainx/security/maintainx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maintainx-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/maintainx/agentic-access/maintainx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maintainx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/maintainx/authentication/maintainx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maintainx-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/maintainx/terms/maintainx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maintainx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maintainx/privacy/maintainx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maintainx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maintainx/compliance/maintainx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/maintainx-compliance.yml
- group: other
  href: https://artifacts.apis.io/maintainx/eligibility/maintainx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maintainx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/maintainx/ai-preferences/maintainx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/maintainx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/maintainx/data-license/maintainx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/maintainx-data-license.yml
created: '2026-07-17'
description: MaintainX is a mobile-first computerized maintenance management system (CMMS) and enterprise asset management (EAM) platform for the industrial and frontline workforce. Teams use it to manage work orders, work requests, assets, parts inventory, purchase orders, meters, preventive maintenance plans, procedures, inspections, and vendors. The MaintainX REST API v1 (https://api.getmaintainx.com/v1) exposes all of these entities programmatically with Bearer (JWT) API-key authentication, cursor pagination, timestamp-based change polling, documented rate limits, and 46 webhook event types for real-time integration. Backed by Bain Capital Ventures and Bessemer Venture Partners.
finops:
- has_sources: true
  method: derived
  name: MaintainX Finops
  primary_unit: user
  service_category: ''
  slug: maintainx-finops
  template: false
image: https://cdn.prod.website-files.com/65ae6673d2c6ecb99ee249d1/682cc13bc85b61fe2f91f274_Website%20Open%20Graph%20Image%20(1).webp
layout: provider
modified: '2026-07-20'
name: MaintainX
nav: Providers
network: true
overview: 'MaintainX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Asset Criticalities API, Asset Custom Statuses API, Asset Statuses API, and 28 more. Tagged areas include Company, Physical AI, Maintenance, CMMS, and Asset Management.


  The MaintainX catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MaintainX''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: MaintainX Plans Pricing
  plan_count: 4
  slug: maintainx-plans-pricing
- name: MaintainX Price Estimates
  plan_count: 0
  slug: maintainx-price-estimates
random_paper: 9
rate_limits:
- limit_count: 6
  name: MaintainX Rate Limits
  slug: maintainx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: MaintainX API Rules
  rule_count: 68
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 10
  slug: maintainx-rules
score:
  band: exemplar
  composite: 73.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 65.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.97
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 65.2
    developer_ergonomics: 54.1
    discoverability: 73.2
    operational_transparency: 83.3
  previous_composite: 73.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 31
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
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/maintainx/maintainx-2026-07-25T225951.png
security:
- kind: authentication
  name: MaintainX Authentication
  slug: maintainx-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MaintainX Domain Security
  slug: maintainx-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: MaintainX Trust Center
  slug: maintainx-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2022, GDPR
skill_count: 2
skills:
- name: Create and track a MaintainX work order
  slug: maintainx-create-work-order
  url: https://artifacts.apis.io/maintainx/skills/maintainx-create-work-order.md
- name: Subscribe to MaintainX webhooks and verify payloads
  slug: maintainx-subscribe-webhooks
  url: https://artifacts.apis.io/maintainx/skills/maintainx-subscribe-webhooks.md
slug: maintainx
tags:
- Company
- Physical AI
- Maintenance
- CMMS
- Asset Management
- Work Orders
- Field Service Management
- Manufacturing
- Preventive Maintenance
- IoT
website: https://www.getmaintainx.com/
---
