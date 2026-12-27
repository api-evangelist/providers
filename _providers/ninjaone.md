---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 114
  human_in_the_loop: 6
  name: NinjaOne Agentic Access
  operation_count: 244
  slug: ninjaone-agentic-access
  summary_line: 244 operations · 114 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: The Asset Tags API from NinjaOne — 6 operation(s) for asset tags.
  name: NinjaOne Asset Tags API
  phrasing_intents:
  - id: batchUpdateTags
    intent: Add and remove tags on many assets
    question: How do I add a tag to a batch of devices and remove another tag from them?
  - id: getTags
    intent: List asset tags
    question: What asset tags have I created?
  - id: createTag
    intent: Create an asset tag
    question: How do I create a tag like Production Servers?
  - id: updateTag
    intent: Update an asset tag
    question: Can I rename an existing tag?
  - id: deleteTag
    intent: Delete an asset tag
    question: How do I delete a tag I no longer use?
  - id: deleteTags
    intent: Delete several asset tags
    question: Can I delete multiple tags at once?
  - id: mergeTags
    intent: Merge tags into one tag
    question: How do I combine several tags into a single tag?
  - id: setTagsForAsset
    intent: Set an asset's tags exactly
    question: How do I set the tags on a device to a specific list?
  phrasing_ops: 8
  slug: ninjaone-asset-tags-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Backup
  name: NinjaOne Backup API
  phrasing_intents:
  - id: getIntegrityCheckJobs
    intent: List backup integrity check jobs
    question: Which backup integrity check jobs have failed?
  - id: submitIntegrityCheckJob
    intent: Run a backup integrity check
    question: How do I check the integrity of a backup plan?
  - id: getBackupJobs
    intent: List backup jobs
    question: What backup jobs have run on a device?
  phrasing_ops: 3
  slug: ninjaone-backup-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Checklist Templates
  name: NinjaOne Checklist Templates API
  phrasing_intents:
  - id: archiveChecklistTemplate
    intent: Archive checklist templates
    question: How do I archive a checklist template?
  - id: getChecklistTemplates
    intent: List checklist templates
    question: Which checklist templates do we have?
  - id: updateChecklistTemplates
    intent: Update checklist templates
    question: How do I update several checklist templates at once?
  - id: createChecklistTemplates
    intent: Create checklist templates
    question: How do I create a new checklist template?
  - id: deleteChecklistTemplate
    intent: Delete a checklist template
    question: How do I permanently delete a checklist template?
  - id: deleteChecklistTemplates
    intent: Delete checklist templates by ID
    question: How do I delete several checklist templates by ID?
  - id: restoreChecklistTemplate
    intent: Restore checklist templates
    question: How do I restore checklist templates I archived?
  phrasing_ops: 7
  slug: ninjaone-checklist-templates-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Custom Fields
  name: NinjaOne Custom Fields API
  phrasing_intents:
  - id: getNodeAttributeSignedUrls
    intent: Get signed URLs for custom field values
    question: How do I download the values of custom fields on a device or user?
  phrasing_ops: 1
  slug: ninjaone-custom-fields-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: The Custom Tabs API from NinjaOne — 13 operation(s) for custom tabs.
  name: NinjaOne Custom Tabs API
  phrasing_intents:
  - id: createCustomTabPublicApi
    intent: Create a custom tab
    question: How do I add a custom tab to the end-user view?
  - id: getCustomTabPublicApi
    intent: Get a custom tab
    question: What items does a custom tab contain?
  - id: deleteUnmanagedDevicePublicApi_1
    intent: Delete a custom tab
    question: How do I remove a custom tab?
  - id: updateCustomTabPublicApi
    intent: Update a custom tab
    question: How do I change the items in an existing custom tab?
  - id: getTabHierarchyForEndUser
    intent: Get a tab with end-user extensions
    question: What does a custom tab look like to end users?
  - id: getTabHierarchyForOrganization
    intent: Get a tab with org and location extensions
    question: What does a custom tab look like to organizations and locations?
  - id: getTabHierarchyForRole
    intent: Get a tab with a role extension
    question: What does a custom tab look like to a specific role?
  - id: getTabSummaryForEndUser
    intent: List custom tabs for end users
    question: Which custom tabs are available to end users?
  phrasing_ops: 15
  slug: ninjaone-custom-tabs-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Devices
  name: NinjaOne Devices API
  phrasing_intents:
  - id: getDevice
    intent: Get a device's details
    question: What are the details of a specific device?
  - id: getDeviceActiveJobs
    intent: List jobs currently running on a device
    question: Which jobs are currently running on a device?
  - id: getDeviceActivities
    intent: Get a device's activity log
    question: What has happened on a device recently?
  - id: getDeviceAlerts
    intent: List active alerts on a device
    question: What active alerts are showing for a device?
  - id: getDeviceDiskDrives
    intent: Get a device's disk drives
    question: Which disk drives are on a device?
  - id: getDeviceInstalledOSPatches
    intent: Get OS patch installation history
    question: Which operating system patches have been installed on a device?
  - id: getDeviceInstalledSoftwarePatches
    intent: Get third-party software patch history
    question: What third-party software patches have been installed on a device?
  - id: getDeviceLastLoggedOnUser
    intent: Get the last user to log on to a device
    question: Who was the last person to log on to a device?
  phrasing_ops: 18
  slug: ninjaone-devices-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Document Templates
  name: NinjaOne Document Templates API
  phrasing_intents:
  - id: archiveDocumentTemplate
    intent: Archive a document template
    question: How do I archive a document template I no longer use?
  - id: archiveDocumentTemplates
    intent: Archive several document templates at once
    question: Can I archive multiple document templates in one request?
  - id: getDocumentTemplatesWithAttributes
    intent: List document templates with fields
    question: Which document templates exist in my account?
  - id: createDocumentTemplate
    intent: Create a document template
    question: How do I create a new document template for technicians?
  - id: getDocumentTemplate
    intent: Get a document template
    question: What fields and roles does a specific document template have?
  - id: updateDocumentTemplate
    intent: Update a document template
    question: How do I change the fields on an existing document template?
  - id: deleteDocumentTemplate
    intent: Delete a document template
    question: How do I permanently delete a document template?
  - id: restoreDocumentTemplate
    intent: Restore an archived document template
    question: How do I bring back a document template I archived?
  phrasing_ops: 9
  slug: ninjaone-document-templates-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Groups/Search
  name: NinjaOne Groups API
  phrasing_intents:
  - id: getGroupDeviceIds
    intent: Get the device IDs matching a group
    question: Which device IDs match a particular device group?
  phrasing_ops: 1
  slug: ninjaone-groups-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Knowledge Base Articles
  name: NinjaOne Knowledge Base Articles API
  phrasing_intents:
  - id: uploadTempAttachments
    intent: Upload temporary attachments for knowledge base
    question: How do I upload temporary files for a knowledge base article?
  - id: archiveKnowledgeBaseArticles
    intent: Archive knowledge base articles
    question: How do I archive knowledge base articles?
  - id: archiveKnowledgeBaseFolders
    intent: Archive knowledge base folders
    question: How do I archive a knowledge base folder?
  - id: createKnowledgeBaseArticles
    intent: Create knowledge base articles
    question: How do I create a new knowledge base article?
  - id: updateKnowledgeBaseArticles
    intent: Update knowledge base articles
    question: How do I edit an existing knowledge base article?
  - id: deleteKnowledgeBaseArticles
    intent: Delete knowledge base articles
    question: How do I permanently delete knowledge base articles?
  - id: deleteKnowledgeBaseFolders
    intent: Delete knowledge base folders
    question: How do I permanently delete knowledge base folders?
  - id: downloadKnowledgeBaseArticle
    intent: Download a knowledge base article
    question: How do I download a knowledge base article as a file?
  phrasing_ops: 19
  slug: ninjaone-knowledge-base-articles-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Location
  name: NinjaOne Location API
  phrasing_intents:
  - id: getNodeCustomFields_2
    intent: Get a location's custom fields
    question: What custom fields are defined for a location?
  - id: updateNodeAttributeValues_2
    intent: Update a location's custom field values
    question: How do I set custom field values on a location?
  phrasing_ops: 2
  slug: ninjaone-location-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Management
  name: NinjaOne Management API
  phrasing_intents:
  - id: createContact
    intent: Create a contact
    question: How do I add a new contact to an organization?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a contact from an organization?
  - id: updateContact
    intent: Update a contact
    question: How do I change an existing contact's email or phone number?
  - id: getCustomFieldsPolicyConditions
    intent: List custom field conditions on a policy
    question: What custom field conditions exist on a policy?
  - id: createCustomFieldsPolicyCondition
    intent: Add a custom field condition to a policy
    question: How do I require a custom field to match a value before triggering a policy?
  - id: getWindowsEventPolicyConditions
    intent: List Windows event conditions on a policy
    question: What Windows event conditions are on a policy?
  - id: createWindowsEventPolicyCondition
    intent: Add a Windows event condition to a policy
    question: How do I trigger a policy when a specific Windows event ID is logged?
  - id: deletePolicyCondition
    intent: Remove a condition from a policy
    question: How do I delete a condition from a policy?
  phrasing_ops: 45
  slug: ninjaone-management-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Organizations
  name: NinjaOne Organization API
  phrasing_intents:
  - id: getOrganizationLocations
    intent: List an organization's locations
    question: Which locations does my organization have?
  - id: getEndUsers
    intent: List an organization's end users
    question: Who are the end users in my organization?
  - id: getLocationUsage
    intent: Get backup usage for one location
    question: How much backup storage is used at a single location?
  - id: getNodeCustomFields_1
    intent: List an organization's custom fields
    question: What custom fields does my organization have?
  - id: updateNodeAttributeValues_1
    intent: Update an organization's custom field values
    question: How do I update the values of my organization's custom fields?
  - id: getOrganization
    intent: Get an organization's details
    question: What are the details of my organization, including policy mappings and locations?
  - id: getOrganizationDevices
    intent: List an organization's devices
    question: Which devices are in my organization?
  - id: getOrganizationLocationUsage
    intent: Get backup usage for all locations
    question: How much backup storage is used across all my locations?
  phrasing_ops: 8
  slug: ninjaone-organization-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Organization Checklists
  name: NinjaOne Organization Checklists API
  phrasing_intents:
  - id: archiveOrganizationChecklists
    intent: Archive organization checklists
    question: How do I archive several organization checklists at once?
  - id: getClientChecklists
    intent: List organization checklists
    question: Which organization checklists exist for my clients?
  - id: updateOrganizationChecklists
    intent: Update organization checklists
    question: How do I update several organization checklists in one request?
  - id: createOrganizationChecklists
    intent: Create organization checklists
    question: How do I create several organization checklists for my clients?
  - id: createOrganizationChecklistsFromTemplates
    intent: Create organization checklists from templates
    question: How do I create organization checklists from templates for an organization?
  - id: getClientChecklist
    intent: Get an organization checklist
    question: How do I view one organization checklist by its ID?
  - id: deleteClientChecklist
    intent: Delete an organization checklist
    question: How do I delete one organization checklist?
  - id: deleteClientChecklists
    intent: Delete several organization checklists
    question: How do I delete multiple organization checklists at once?
  phrasing_ops: 12
  slug: ninjaone-organization-checklists-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Organization Documents
  name: NinjaOne Organization Documents API
  phrasing_intents:
  - id: archiveClientDocument
    intent: Archive one organization document
    question: How do I archive a single organization document?
  - id: archiveMultiPageClientDocuments
    intent: Archive several organization documents
    question: Can I archive multiple organization documents at once?
  - id: createOrganizationDocument
    intent: Create an organization document from a template
    question: How do I create an organization document from a template?
  - id: getClientDocumentsWithAttributeValues
    intent: List organization documents with field values
    question: What documents exist in my organization with their field values?
  - id: createOrganizationDocuments
    intent: Create documents for the organization
    question: How do I upload documents for the whole organization?
  - id: updateOrganizationDocuments
    intent: Update organization documents
    question: Can I edit the organization's documents?
  - id: deleteClientDocument
    intent: Delete an archived organization document
    question: How do I permanently delete an archived organization document?
  - id: getClientDocumentSignedUrls
    intent: Get signed URLs for an organization document
    question: How do I get signed URLs to download an organization document?
  phrasing_ops: 12
  slug: ninjaone-organization-documents-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Queries
  name: NinjaOne Queries API
  phrasing_intents:
  - id: getAntivirusStatusReport
    intent: Report antivirus software status on devices
    question: Which devices have antivirus software installed and what state is it in?
  - id: getAntivirusThreats
    intent: List antivirus threats
    question: What antivirus threats have been found on my devices?
  - id: getComputerSystems
    intent: Get computer systems information for devices
    question: What computer systems information is available for my devices?
  - id: getCustomFieldsDetailedReport
    intent: Report custom fields with extra field info
    question: Can I get custom fields along with the details of each field?
  - id: getCustomFieldsReport
    intent: Report custom fields
    question: What custom field values are set on my devices?
  - id: getDeviceHealthReport
    intent: Summarize device health status
    question: Which devices are in good, warning or critical health?
  - id: getDeviceUsage
    intent: Report backup usage per device
    question: How much backup storage is each device using?
  - id: getDiskDrives
    intent: List physical disk drives
    question: What physical disk drives are installed on my devices?
  phrasing_ops: 24
  slug: ninjaone-queries-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Related Items
  name: NinjaOne Related Items API
  phrasing_intents:
  - id: createRelatedItem
    intent: Attach a file to an entity
    question: How do I attach a document to a ticket or device?
  - id: createRelatedItemForEntity
    intent: Link two entities together
    question: How do I link a ticket to a device?
  - id: createRelatedItemForEntity_1
    intent: Link an entity to many other entities
    question: Can I relate one entity to several others in one call?
  - id: createSecureRelatedItemForEntity
    intent: Link a secure value to an entity
    question: How do I store a password securely linked to a device or location?
  - id: deleteRelatedItem
    intent: Delete a related item
    question: How do I remove one related item?
  - id: deleteRelatedItems
    intent: Delete all related items for an entity
    question: How do I clear every attachment from an entity?
  - id: getAllRelatedItems
    intent: List all related items
    question: What attachments are linked across all entities?
  - id: getRelatedItemsForHostEntity
    intent: List attachments for an entity
    question: Which attachments are linked to a ticket?
  phrasing_ops: 11
  slug: ninjaone-related-items-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Core system Entities and Resources
  name: NinjaOne System API
  phrasing_intents:
  - id: getContacts
    intent: List contacts
    question: Who are the contacts in my NinjaOne account?
  - id: getContactById
    intent: Get a contact
    question: How do I look up one contact by ID?
  - id: getOrganizations
    intent: List organizations (brief)
    question: Which organizations are set up in my account?
  - id: getPolicies
    intent: List policies
    question: What policies are configured in my account?
  - id: getActiveJobs
    intent: List running jobs
    question: Which jobs are currently running?
  - id: getActivities
    intent: List the activity log
    question: What has happened in my account recently?
  - id: getAlerts
    intent: List active alerts
    question: What alerts are currently triggered?
  - id: getAutomationScripts
    intent: List automation scripts
    question: Which automation scripts are available?
  phrasing_ops: 24
  slug: ninjaone-system-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: ticketing
  name: NinjaOne Ticketing API
  phrasing_intents:
  - id: create
    intent: Create a support ticket
    question: How do I open a new support ticket for a device?
  - id: createComment
    intent: Comment on a ticket with files
    question: Can I attach files to a comment on a ticket?
  - id: getTicketById
    intent: Get a ticket
    question: What is the status of a specific ticket?
  - id: update
    intent: Update a ticket
    question: How do I change the status of an existing ticket?
  - id: getTicketLogEntriesByTicketId
    intent: List a ticket's log entries
    question: What changes have been logged on a ticket?
  - id: getTicketAttributes
    intent: List ticket attributes
    question: What attributes can I set on a ticket?
  - id: getContacts_1
    intent: List contacts
    question: Who are the contacts in my ticketing system?
  - id: getTicketFormById
    intent: Get a ticket form
    question: What fields does a specific ticket form have?
  phrasing_ops: 13
  slug: ninjaone-ticketing-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: The Unmanaged Devices API from NinjaOne — 2 operation(s) for unmanaged devices.
  name: NinjaOne Unmanaged Devices API
  phrasing_intents:
  - id: createUnmanagedDevicePublicApi
    intent: Add an unmanaged device
    question: How do I add a laptop or printer that isn't managed by NinjaOne?
  - id: updateUnmanagedDevicePublicApi
    intent: Update an unmanaged device
    question: Can I change the warranty end date on an unmanaged device?
  - id: deleteUnmanagedDevicePublicApi
    intent: Delete an unmanaged device
    question: How do I remove an unmanaged device I no longer track?
  phrasing_ops: 3
  slug: ninjaone-unmanaged-devices-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Users
  name: NinjaOne Users API
  phrasing_intents:
  - id: getEndUser
    intent: Get an end user's details
    question: What are the details of a specific end user?
  - id: getNodeCustomFields_3
    intent: List an end user's custom fields
    question: What custom fields are set on an end user?
  - id: updateNodeAttributeValues_3
    intent: Update an end user's custom field values
    question: How do I change the custom field values on an end user?
  - id: getTechnician
    intent: Get a technician's details
    question: What are the details of a specific technician?
  phrasing_ops: 4
  slug: ninjaone-users-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Vulnerability Management
  name: NinjaOne Vulnerability Management API
  phrasing_intents:
  - id: fetchAllScanGroups
    intent: List vulnerability scan groups
    question: What vulnerability scan groups exist in my account?
  - id: fetchScanGroupById
    intent: Get a vulnerability scan group
    question: How do I look up one vulnerability scan group by ID?
  - id: updateScanGroup
    intent: Upload a CSV to a vulnerability scan group
    question: How do I upload a CSV of machines and CVEs to a vulnerability scan group?
  phrasing_ops: 3
  slug: ninjaone-vulnerability-management-api
- baseURL: https://app.ninjarmm.com/v2
  baseurl_source: declared
  description: Webhook Endpoints
  name: NinjaOne Webhooks API
  phrasing_intents:
  - id: configureWebhook
    intent: Set up or change the webhook URL
    question: How do I get NinjaOne activity notifications sent to my own URL?
  - id: disableWebhook
    intent: Disable the current app's webhook channel
    question: How do I turn off the webhook integration for my NinjaOne application?
  phrasing_ops: 2
  slug: ninjaone-webhooks-api
artifact_total: 58
asyncapis:
- description: ''
  name: Ninjaone Webhooks
  slug: ninjaone-webhooks
collections:
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags API
  slug: open-ninjaone-asset-tags-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags Backup API
  slug: open-ninjaone-backup-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags Checklist Templates API
  slug: open-ninjaone-checklist-templates-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags Custom Fields API
  slug: open-ninjaone-custom-fields-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags Custom Tabs API
  slug: open-ninjaone-custom-tabs-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags devices API
  slug: open-ninjaone-devices-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags Document Templates API
  slug: open-ninjaone-document-templates-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags groups API
  slug: open-ninjaone-groups-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags Knowledge Base Articles API
  slug: open-ninjaone-knowledge-base-articles-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags Location API
  slug: open-ninjaone-location-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags management API
  slug: open-ninjaone-management-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags organization API
  slug: open-ninjaone-organization-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags Organization Checklists API
  slug: open-ninjaone-organization-checklists-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags Organization Documents API
  slug: open-ninjaone-organization-documents-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags queries API
  slug: open-ninjaone-queries-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags Related Items API
  slug: open-ninjaone-related-items-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags system API
  slug: open-ninjaone-system-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags ticketing API
  slug: open-ninjaone-ticketing-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags Unmanaged Devices API
  slug: open-ninjaone-unmanaged-devices-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags Users API
  slug: open-ninjaone-users-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags Vulnerability Management API
  slug: open-ninjaone-vulnerability-management-api
- collection_type: open
  name: NinjaOne Public API 2.0 Asset Tags webhooks API
  slug: open-ninjaone-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/ninjaone/plans/ninjaone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ninjaone-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ninjaone/capabilities/ninjaone-capability-edges.yml
  title: NinjaOne Business Capability Map
  type: CapabilityMap
  url: capabilities/ninjaone-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ninjaone/overlays/ninjaone-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ninjaone-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/ninjaone/security/ninjaone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ninjaone-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ninjaone/security/ninjaone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ninjaone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ninjaone/security/ninjaone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ninjaone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ninjaone.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ninjaone.com/docs/application-programming-interface-api/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ninjaone.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://app.ninjarmm.com/apidocs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ninjaone.com/docs/application-programming-interface-api/public-api-operations/
- group: auth
  href: https://artifacts.apis.io/ninjaone/authentication/ninjaone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ninjaone-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ninjaone/scopes/ninjaone-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ninjaone-scopes.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ninjaone.com/pricing/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.ninjaone.com/roadmap/
- group: company
  title: ''
  type: Blog
  url: https://www.ninjaone.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ninjaone.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ninjaone.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ninjaone.com/
- group: design
  href: https://artifacts.apis.io/ninjaone/lifecycle/ninjaone-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ninjaone-lifecycle.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trustpage.ninjaone.com/
- group: auth
  title: ''
  type: Security
  url: https://www.ninjaone.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/ninjaone/mcp/ninjaone-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ninjaone-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ninjaone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/ninjaone/packages/ninjaone-packages.yml
  title: ''
  type: Packages
  url: packages/ninjaone-packages.yml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/ninjaone/ninjaone-api-workspace/collection/8gh1ujj/ninjaone-public-api-2-0
- group: agent
  href: https://artifacts.apis.io/ninjaone/llms/ninjaone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ninjaone-llms.txt
- group: agent
  href: https://artifacts.apis.io/ninjaone/well-known/ninjaone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ninjaone-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ninjaone/well-known/ninjaone-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ninjaone-security.txt
- group: commercial
  href: https://artifacts.apis.io/ninjaone/terms/ninjaone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ninjaone-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ninjaone/privacy/ninjaone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ninjaone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ninjaone/compliance/ninjaone-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ninjaone-compliance.yml
- group: other
  href: https://artifacts.apis.io/ninjaone/eligibility/ninjaone-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ninjaone-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ninjaone/ai-preferences/ninjaone-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ninjaone-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ninjaone/data-license/ninjaone-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ninjaone-data-license.yml
created: '2026-07-17'
description: NinjaOne is a unified IT operations and endpoint management platform for enterprise IT teams and managed service providers (MSPs), combining remote monitoring and management (RMM), endpoint management, patch management, remote access, backup, mobile device management, IT asset management, vulnerability management, endpoint security, IT documentation, and ticketing in a single cloud-native platform. Founded in 2013 as NinjaRMM, the company manages over five million endpoints across 30,000+ customers. The NinjaOne Public API 2.0 is an OAuth 2.0-secured REST API (client-credentials, authorization-code and refresh-token grants) that exposes organizations, devices, groups, queries, management actions, ticketing, users, locations, backup, custom fields, knowledge base, documents, checklists, vulnerability management, and webhooks for building integrations on top of the platform.
finops:
- has_sources: true
  method: derived
  name: NinjaOne Finops
  primary_unit: device/endpoint
  service_category: ''
  slug: ninjaone-finops
  template: false
image: https://www.ninjaone.com/wp-content/uploads/2026/01/homepage-repositioning-social-share-1024x535.jpg
layout: provider
modified: '2026-07-20'
name: NinjaOne
nav: Providers
network: true
overview: 'NinjaOne publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Asset Tags API, Backup API, Checklist Templates API, and 19 more. Tagged areas include Company, Developer Tools, IT Management, RMM, and Endpoint Management.


  The NinjaOne catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  NinjaOne''s developer surface includes documentation, API reference, getting-started guide, authentication, pricing, engineering blog, and 29 more developer resources.'
plans:
- name: NinjaOne Plans Pricing
  plan_count: 1
  slug: ninjaone-plans-pricing
- name: NinjaOne Price Estimates
  plan_count: 0
  slug: ninjaone-price-estimates
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: NinjaOne API Rules
  rule_count: 53
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 11
  slug: ninjaone-rules
scopes:
- name: NinjaOne Scopes
  scope_count: 4
  slug: ninjaone-scopes
  summary_line: 4 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.7
  coverage:
    artifact_dirs: 39
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 49.7
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/ninjaone/ninjaone-2026-08-07T185326.png
security:
- kind: authentication
  name: NinjaOne Authentication
  slug: ninjaone-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: NinjaOne Domain Security
  slug: ninjaone-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: NinjaOne Vulnerability Disclosure
  slug: ninjaone-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: NinjaOne Trust Center
  slug: ninjaone-trust-center
  summary_line: HIPAA, FedRAMP, GDPR
skill_count: 3
skills:
- name: Configure activity webhooks
  slug: ninjaone-configure-webhook
  url: https://artifacts.apis.io/ninjaone/skills/ninjaone-configure-webhook.md
- name: Create and comment on a helpdesk ticket
  slug: ninjaone-create-ticket
  url: https://artifacts.apis.io/ninjaone/skills/ninjaone-create-ticket.md
- name: Inventory organizations and devices
  slug: ninjaone-inventory-devices
  url: https://artifacts.apis.io/ninjaone/skills/ninjaone-inventory-devices.md
slug: ninjaone
tags:
- Company
- Developer Tools
- IT Management
- RMM
- Endpoint Management
- MSP
- IT Operations
- Monitoring
- Automation
- Ticketing
website: https://www.ninjaone.com/
---
