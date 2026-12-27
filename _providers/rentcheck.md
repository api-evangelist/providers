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
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Account Settings API from RentCheck — 9 operation(s) for account settings.
  name: RentCheck Account Settings API
  phrasing_intents:
  - id: deleteV1AccountSettingsEmailCustomizationsByCustomizationId
    intent: Delete an email customization
    question: Can I remove a custom inspection email so it falls back to the platform default?
  - id: getV1AccountSettingsEmailCustomizationsByCustomizationId
    intent: Get one email customization
    question: Can I see the subject merge tags rendered for a single email customization?
  - id: getV1AccountSettingsEmailCustomizations
    intent: List email customizations
    question: Which inspection templates have custom emails on my account?
  - id: postV1AccountSettingsEmailCustomizations
    intent: Create or update inspection email customizations
    question: How do I customize the inspection report email for several templates?
  - id: postV1AccountSettingsEmailCustomizationsTestEmail
    intent: Send a test inspection email
    question: Can I preview how a custom inspection email will look before saving it?
  - id: getV1AccountSettings
    intent: Get account inspection settings
    question: What inspection settings are configured on my subscription?
  - id: putV1AccountSettings
    intent: Update account inspection settings
    question: Can I turn on auto-approval for inspections on certain templates?
  - id: deleteV1AccountSettingsRooms
    intent: Delete custom rooms
    question: Can I remove custom rooms from a property type?
  phrasing_ops: 14
  slug: rentcheck-account-settings-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Automations API from RentCheck — 2 operation(s) for automations.
  name: RentCheck Automations API
  phrasing_intents:
  - id: postV1Automations
    intent: Create an inspection automation
    question: How do I create an automation that runs when a tenant moves out?
  - id: getV1Automations
    intent: List inspection automations
    question: Which inspection automations are set up on my subscription?
  - id: deleteV1AutomationsByAutomationId
    intent: Delete an automation
    question: How do I delete an automation I no longer need?
  - id: getV1AutomationsByAutomationId
    intent: Get an automation
    question: What trigger and template does a specific automation use?
  - id: putV1AutomationsByAutomationId
    intent: Update an automation
    question: How do I turn an automation on or off?
  phrasing_ops: 5
  slug: rentcheck-automations-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Buildings API from RentCheck — 3 operation(s) for buildings.
  name: RentCheck Buildings API
  phrasing_intents:
  - id: postV1Buildings
    intent: Create a building
    question: How do I add a new apartment building to RentCheck?
  - id: deleteV1Buildings
    intent: Delete buildings
    question: How do I remove several buildings from RentCheck at once?
  - id: getV1BuildingsByBuildingId
    intent: Get a building
    question: What are the details of one building?
  - id: putV1BuildingsByBuildingId
    intent: Update a building
    question: How do I change a building's address or number of floors?
  - id: putV1PropertiesByPropertyIdMergeByTargetPropertyId
    intent: Merge two properties
    question: How do I merge one property into another?
  phrasing_ops: 5
  slug: rentcheck-buildings-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Chargebee API from RentCheck — 3 operation(s) for chargebee.
  name: RentCheck Chargebee API
  phrasing_intents:
  - id: getV1ChargebeeAddons
    intent: List Chargebee addons
    question: Which add-on products are set up in Chargebee for RentCheck?
  - id: getV1ChargebeePlans
    intent: List Chargebee plans
    question: What subscription plans are configured in Chargebee?
  - id: getV1ChargebeeSubscriptionsBySubscriptionId
    intent: Get a Chargebee subscription
    question: How do I look up a Chargebee subscription by its ID?
  phrasing_ops: 3
  slug: rentcheck-chargebee-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Communities API from RentCheck — 3 operation(s) for communities.
  name: RentCheck Communities API
  phrasing_intents:
  - id: postV1Communities
    intent: Create a community
    question: How do I add a new property as a community?
  - id: deleteV1Communities
    intent: Delete communities
    question: Can I delete several communities in one request?
  - id: getV1CommunitiesByCommunityId
    intent: Get a community
    question: What address and zip code does a community have?
  - id: putV1CommunitiesByCommunityId
    intent: Update a community
    question: How do I change a community's address?
  - id: putV1PropertiesByPropertyIdMergeByTargetPropertyId
    intent: Merge two properties
    question: How do I combine two properties into one?
  phrasing_ops: 5
  slug: rentcheck-communities-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Dashboard API from RentCheck — 2 operation(s) for dashboard.
  name: RentCheck Dashboard API
  phrasing_intents:
  - id: getV1Dashboard
    intent: Get inspection stats and to-do summary
    question: How many inspections are overdue across my properties?
  - id: getV1DashboardByTodoItem
    intent: Get a dashboard to-do item
    question: What is the status of a specific to-do item on my dashboard?
  phrasing_ops: 2
  slug: rentcheck-dashboard-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The File Requests API from RentCheck — 2 operation(s) for file requests.
  name: RentCheck File Requests API
  phrasing_intents:
  - id: postV1FileRequests
    intent: Request a PDF or ZIP report
    question: How do I export a report as a PDF or ZIP file?
  - id: getV1FileRequests
    intent: List my file requests
    question: Which PDF or ZIP report generation jobs have I started?
  - id: getV1FileRequestsByFileRequestId
    intent: Check a report generation job
    question: Has my PDF report finished generating yet?
  phrasing_ops: 3
  slug: rentcheck-file-requests-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Filter Segments API from RentCheck — 2 operation(s) for filter segments.
  name: RentCheck Filter Segments API
  phrasing_intents:
  - id: postV2FilterSegments
    intent: Create a saved filter segment
    question: How do I save a custom filter for inspections as a named segment?
  - id: getV2FilterSegments
    intent: List saved filter segments
    question: Which saved filter segments do I have in RentCheck?
  - id: deleteV2FilterSegmentsByFilterSegmentId
    intent: Delete a saved filter segment
    question: How do I delete a saved filter segment I no longer use?
  - id: putV2FilterSegmentsByFilterSegmentId
    intent: Update a saved filter segment
    question: How do I change the filters or color of a saved segment?
  phrasing_ops: 4
  slug: rentcheck-filter-segments-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Inspection Features API from RentCheck — 13 operation(s) for inspection features.
  name: RentCheck Inspection Features API
  phrasing_intents:
  - id: getV1InspectionsByInspectionIdFeatures
    intent: List features of an inspection (v1)
    question: What features were recorded in an inspection using the v1 API?
  - id: getV1InspectionsByInspectionIdFeaturesByFeatureId
    intent: Get one feature of an inspection (v1)
    question: How do I read a single feature from an inspection with the v1 API?
  - id: putV1FeaturesByFeatureIdRotatePhoto
    intent: Rotate a feature's photo
    question: Can I rotate the photo on an inspection feature?
  - id: getV1InspectionsByInspectionIdFeaturesByFeatureIdMetadata
    intent: Get AI image metadata for a feature (v1)
    question: What damage items did AI infer on an inspection feature?
  - id: putV1InspectionsByInspectionIdFeaturesByFeatureIdMetadataByMetadataId
    intent: Update image metadata for a feature (v1)
    question: Can I correct the AI-inferred damage items on a feature?
  - id: postV2InspectionsByInspectionIdFeaturesByFeatureIdReviewApprove
    intent: Approve a feature review
    question: How do I approve a review request on an inspection feature?
  - id: postV2InspectionsByInspectionIdFeaturesByFeatureIdFlags
    intent: Add a maintenance flag to a feature
    question: How do I flag a maintenance issue on an inspection feature?
  - id: deleteV2InspectionsByInspectionIdFeaturesByFeatureIdFlagsByFlagId
    intent: Remove a maintenance flag
    question: How do I remove a maintenance flag from an inspection feature?
  phrasing_ops: 15
  slug: rentcheck-inspection-features-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Inspections API from RentCheck — 26 operation(s) for inspections.
  name: RentCheck Inspections API
  phrasing_intents:
  - id: postV1InspectionsByInspectionIdEvents
    intent: Record an event on an inspection
    question: How do I record a reminder send or reviewer note on an inspection?
  - id: getV1InspectionsByInspectionIdEvents
    intent: Get an inspection's timeline of events
    question: What happened during an inspection's timeline, like reminders and reviewer notes?
  - id: postV1InspectionsByInspectionIdRate
    intent: Rate an inspection
    question: How do I give a performer a rating and feedback on an inspection?
  - id: postV1InspectionsByInspectionIdReject
    intent: Reject an inspection with a note
    question: How do I send an inspection back with a note and a new due date?
  - id: postV1InspectionsReminders
    intent: Remind performers about inspections
    question: How do I send email or SMS reminders about inspection invites?
  - id: postV1InspectionsByInspectionIdScan
    intent: Queue a manual AI damage scan
    question: How do I get a completed inspection scanned for damage with the AI?
  - id: postV1InspectionsByInspectionIdShare
    intent: Email an inspection PDF
    question: How do I email a copy of an inspection report to someone?
  - id: postV1InspectionsByInspectionIdSign
    intent: Sign an inspection
    question: How do I attach a signature to an inspection?
  phrasing_ops: 32
  slug: rentcheck-inspections-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Inspections Templates API from RentCheck — 4 operation(s) for inspections templates.
  name: RentCheck Inspections Templates API
  phrasing_intents:
  - id: postV1InspectionTemplates
    intent: Create an inspection template
    question: How do I create a new inspection template for a property type?
  - id: getV1InspectionTemplates
    intent: List inspection templates
    question: Which move-in and move-out inspection templates are available to me?
  - id: deleteV1InspectionTemplatesByInspectionTemplateId
    intent: Delete an inspection template
    question: What happens to inspections when I delete the template they use?
  - id: getV1InspectionTemplatesByInspectionTemplateId
    intent: Get an inspection template
    question: What sections and settings does a particular inspection template have?
  - id: putV1InspectionTemplatesByInspectionTemplateId
    intent: Update an inspection template
    question: How do I rename an inspection template or change its description?
  - id: putV1InspectionTemplatesByInspectionTemplateIdAutomations
    intent: Turn fast-track on an inspection template
    question: Can I enable fast-track for an existing inspection template?
  - id: putV1InspectionTemplatesByInspectionTemplateIdPermissionGroups
    intent: Replace the permission groups on a template
    question: How do I change who can access an inspection template?
  phrasing_ops: 7
  slug: rentcheck-inspections-templates-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Inspections V2 API from RentCheck — 2 operation(s) for inspections v2.
  name: RentCheck Inspections V2 API
  phrasing_intents:
  - id: postV2Inspections
    intent: Create an inspection
    question: How do I send a move-in inspection to a tenant?
  - id: getV2Inspections
    intent: List property inspections
    question: Which inspections are still due or in review?
  - id: getV2InspectionsCreators
    intent: List users who created inspections
    question: Who has created inspections I can see?
  phrasing_ops: 3
  slug: rentcheck-inspections-v2-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Integrations API from RentCheck — 1 operation(s) for integrations.
  name: RentCheck Integrations API
  phrasing_intents:
  - id: postV1IntegrationsRentcheck
    intent: Rotate RentCheck API credentials
    question: How do I rotate my RentCheck API credentials?
  - id: getV1IntegrationsRentcheck
    intent: Get RentCheck API credentials
    question: Where do I find the app ID and secret for RentCheck API?
  phrasing_ops: 2
  slug: rentcheck-integrations-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The LatchelProxy API from RentCheck — 6 operation(s) for latchelproxy.
  name: RentCheck LatchelProxy API
  phrasing_intents:
  - id: getV1LatchelByOrgIdProperties
    intent: List properties in a Latchel org
    question: Which properties are set up in my Latchel organization?
  - id: getV1LatchelByOrgIdTenants
    intent: List tenants in a Latchel org
    question: Who are the tenants in my Latchel organization?
  - id: getV1LatchelByOrgIdVendorCompanies
    intent: List vendor companies in a Latchel org
    question: Which vendor companies are in my Latchel organization?
  - id: getV1LatchelByOrgIdVendorCompaniesPrioritized
    intent: List prioritized vendor companies in a Latchel org
    question: Which vendor companies are prioritized in my Latchel organization?
  - id: getV1LatchelByOrgIdPropertiesById
    intent: Get a Latchel property
    question: How do I look up one property in my Latchel organization?
  - id: getV1LatchelByOrgIdPropertiesByIdVendorCompanies
    intent: List a property's prioritized vendors
    question: Which vendors are prioritized for a specific property?
  phrasing_ops: 6
  slug: rentcheck-latchelproxy-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Leases API from RentCheck — 9 operation(s) for leases.
  name: RentCheck Leases API
  phrasing_intents:
  - id: postV2ResidentsByResidentIdLeases
    intent: Create a lease for a resident
    question: How do I add a new lease for a tenant?
  - id: getV2ResidentsByResidentIdLeases
    intent: List a resident's leases
    question: Which leases does a particular resident have on file?
  - id: deleteV2ResidentsByResidentIdLeasesByLeaseId
    intent: Delete a resident's lease
    question: How do I remove a lease from a resident's account?
  - id: getV2ResidentsByResidentIdLeasesByLeaseId
    intent: Get one lease for a resident
    question: What are the details of a specific lease a resident has?
  - id: putV2ResidentsByResidentIdLeasesByLeaseId
    intent: Update a resident's lease
    question: Can I change the rent or end date on a tenant's lease?
  - id: patchV2ResidentsByResidentIdLeasesByLeaseIdMoveIn
    intent: Mark a resident's lease as moved in
    question: How do I mark a tenant's lease as current when they move in?
  - id: patchV2ResidentsByResidentIdLeasesByLeaseIdMoveOut
    intent: Mark a resident's lease as moved out
    question: How do I record that a tenant has moved out of a unit?
  - id: getV1PropertiesByPropertyIdLeases
    intent: List leases on a property
    question: Which leases are currently on a given unit?
  phrasing_ops: 14
  slug: rentcheck-leases-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Maintenance Flags API from RentCheck — 3 operation(s) for maintenance flags.
  name: RentCheck Maintenance Flags API
  phrasing_intents:
  - id: getV1InspectionsByInspectionIdFeaturesByFeatureIdMaintenanceFlags
    intent: List maintenance flags on an inspection feature
    question: Which maintenance flags are set on a specific feature of an inspection?
  - id: getV1InspectionsByInspectionIdMaintenanceFlags
    intent: List maintenance flags on an inspection
    question: What maintenance flags are set across an entire inspection?
  - id: getV1InspectionsByInspectionIdFeaturesByFeatureIdMaintenanceFlagsByMaintenanceFlagId
    intent: Get one maintenance flag on an inspection feature
    question: How do I read a single maintenance flag on an inspection feature?
  phrasing_ops: 3
  slug: rentcheck-maintenance-flags-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Maintenance Reports API from RentCheck — 2 operation(s) for maintenance reports.
  name: RentCheck Maintenance Reports API
  phrasing_intents:
  - id: postV1MaintenanceReports
    intent: Create a maintenance report
    question: How do I file a maintenance report for a property?
  - id: deleteV1MaintenanceReports
    intent: Delete maintenance reports
    question: How do I delete maintenance reports?
  - id: getV1MaintenanceReportsByMaintenanceReportId
    intent: Get a maintenance report
    question: How do I view a maintenance report?
  phrasing_ops: 3
  slug: rentcheck-maintenance-reports-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Maintenance Reports V2 API from RentCheck — 1 operation(s) for maintenance reports v2.
  name: RentCheck Maintenance Reports V2 API
  phrasing_intents:
  - id: getV2MaintenanceReports
    intent: List maintenance reports
    question: Which maintenance reports have been filed on a property?
  phrasing_ops: 1
  slug: rentcheck-maintenance-reports-v2-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Permission Groups API from RentCheck — 2 operation(s) for permission groups.
  name: RentCheck Permission Groups API
  phrasing_intents:
  - id: postV1PermissionGroups
    intent: Create a permission group
    question: How do I create a new permission group for a team?
  - id: deleteV1PermissionGroups
    intent: Delete permission groups
    question: How do I remove several permission groups at once?
  - id: getV1PermissionGroups
    intent: List permission groups
    question: Which permission groups exist on my subscription?
  - id: getV1PermissionGroupsById
    intent: Get a permission group
    question: What users and templates belong to a permission group?
  - id: putV1PermissionGroupsById
    intent: Update a permission group
    question: How do I change the users or templates in an existing permission group?
  phrasing_ops: 5
  slug: rentcheck-permission-groups-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Properties V2 API from RentCheck — 4 operation(s) for properties v2.
  name: RentCheck Properties V2 API
  phrasing_intents:
  - id: getV2PropertiesBuildings
    intent: List buildings
    question: Which buildings in my portfolio have no completed inspections?
  - id: getV2PropertiesCommunities
    intent: List communities
    question: What communities have been inspected recently?
  - id: getV2PropertiesByPropertyId
    intent: Get a property by ID
    question: How do I look up one unit, building or community by its ID?
  - id: getV2PropertiesUnits
    intent: List units
    question: Which units in my team have no inspections?
  phrasing_ops: 4
  slug: rentcheck-properties-v2-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Properties V3 API from RentCheck — 4 operation(s) for properties v3.
  name: RentCheck Properties V3 API
  phrasing_intents:
  - id: getV3PropertiesBuildings
    intent: List buildings
    question: Which buildings are in my portfolio?
  - id: getV3PropertiesCommunities
    intent: List communities
    question: Which communities do I manage?
  - id: getV3PropertiesUnits
    intent: List units
    question: Which units are in my buildings?
  - id: getV3PropertiesPermissions
    intent: Get my property permissions
    question: What can I do with my properties in the app?
  phrasing_ops: 4
  slug: rentcheck-properties-v3-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Residents (deprecated) API from RentCheck — 3 operation(s) for residents (deprecated).
  name: RentCheck Residents (deprecated) API
  phrasing_intents:
  - id: postV1Residents
    intent: Create a resident via the v1 endpoint
    question: How do I add a new resident to a property using the older v1 residents endpoint?
  - id: getV1ResidentsByResidentId
    intent: Get a resident with the v1 endpoint
    question: What does the v1 residents endpoint return for one resident?
  - id: putV1ResidentsByResidentId
    intent: Update a resident with the v1 endpoint
    question: How do I update an existing resident's email with the v1 residents endpoint?
  - id: postV1ZapierResidents
    intent: Create a resident from a Zapier trigger
    question: How does a Zapier trigger create a resident from a property address and postal code?
  phrasing_ops: 4
  slug: rentcheck-residents-deprecated-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Residents V2 API from RentCheck — 2 operation(s) for residents v2.
  name: RentCheck Residents V2 API
  phrasing_intents:
  - id: postV2Residents
    intent: Create a resident
    question: How do I add a new tenant contact for inspections?
  - id: getV2Residents
    intent: List residents
    question: Which tenants are on my properties?
  - id: deleteV2ResidentsById
    intent: Delete a resident
    question: How do I remove a tenant contact?
  - id: getV2ResidentsById
    intent: Get a resident
    question: What contact details are on file for a tenant?
  - id: putV2ResidentsById
    intent: Update a resident
    question: How do I correct a tenant's phone number?
  phrasing_ops: 5
  slug: rentcheck-residents-v2-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Residents V3 API from RentCheck — 1 operation(s) for residents v3.
  name: RentCheck Residents V3 API
  phrasing_intents:
  - id: getV3Residents
    intent: List residents with v3 filters
    question: Which residents are currently living at a property?
  phrasing_ops: 1
  slug: rentcheck-residents-v3-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Subscriptions API from RentCheck — 6 operation(s) for subscriptions.
  name: RentCheck Subscriptions API
  phrasing_intents:
  - id: postV1SubscriptionsTrial
    intent: Start a free trial subscription
    question: How do I start a free trial for my property portfolio?
  - id: getV1SubscriptionsMe
    intent: Get my subscription plan and billing
    question: What plan is my account on and when does it renew?
  - id: getV1SubscriptionsInvoicesByInvoiceIdGetDownloadUrl
    intent: Get a download link for an invoice
    question: Can I download the PDF of a past invoice?
  - id: getV1SubscriptionsInvoices
    intent: List my invoices
    question: Which invoices have been sent to my account?
  - id: postV1SubscriptionsMeRequests
    intent: Request a plan change
    question: How do I ask for a different plan or trial?
  - id: putV1Subscriptions
    intent: Change my plan or addons
    question: Can I switch to a different plan or add addons?
  phrasing_ops: 6
  slug: rentcheck-subscriptions-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Teams API from RentCheck — 11 operation(s) for teams.
  name: RentCheck Teams API
  phrasing_intents:
  - id: postV1TeamsInvitesAccept
    intent: Accept all pending team invites
    question: How do I accept every team invitation I've been sent at once?
  - id: postV1TeamsByTeamIdInvites
    intent: Invite users to a team
    question: How do I invite several people to a team?
  - id: getV1TeamsByTeamIdInvites
    intent: List pending invites to a team
    question: Which users have been invited to a team but haven't accepted yet?
  - id: deleteV1UsersByUserIdInvites
    intent: Cancel all pending invites to a user
    question: How do I revoke every team invitation sent to a user?
  - id: deleteV1TeamsByTeamIdInvitesByInviteId
    intent: Delete a pending team invite
    question: How do I withdraw a team invite before it is accepted?
  - id: putV1TeamsByTeamIdInvitesByInviteId
    intent: Update a pending team invite
    question: How do I change the role on a team invite that hasn't been accepted?
  - id: postV1TeamsByTeamIdInvitesByInviteIdReminders
    intent: Remind a user of a pending team invite
    question: How do I nudge someone who hasn't accepted a team invite yet?
  - id: postV1UsersByUserIdInvitesReminders
    intent: Remind a user of all pending team invites
    question: How do I nudge a user about every team they've been invited to?
  phrasing_ops: 18
  slug: rentcheck-teams-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Units API from RentCheck — 4 operation(s) for units.
  name: RentCheck Units API
  phrasing_intents:
  - id: putV1PropertiesByPropertyIdMergeByTargetPropertyId
    intent: Merge two properties into one
    question: How do I merge a property into another property?
  - id: postV1Units
    intent: Create a unit
    question: How do I add a new rental unit?
  - id: deleteV1Units
    intent: Delete several units at once
    question: How do I delete multiple units in one request?
  - id: getV1UnitsByUnitId
    intent: Get a unit
    question: What are the details of a unit?
  - id: putV1UnitsByUnitId
    intent: Update a unit
    question: How do I change a unit's address or number of bedrooms?
  - id: postV1ZapierProperties
    intent: Create a property from a Zapier trigger
    question: How can a Zapier integration add a property to RentCheck?
  phrasing_ops: 6
  slug: rentcheck-units-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Users API from RentCheck — 20 operation(s) for users.
  name: RentCheck Users API
  phrasing_intents:
  - id: getV1IntercomArticles
    intent: List help-center articles
    question: What help articles are published under a given Intercom section?
  - id: getV1IntercomMessengerJwt
    intent: Mint an Intercom Messenger JWT
    question: How do I get a Messenger JWT for the web app?
  - id: putV1IntercomUsersCompanies
    intent: Attach the user to an Intercom company
    question: How do I attach my user to an Intercom company?
  - id: deleteV1MeFcmToken
    intent: Clear my FCM device tokens
    question: How do I stop push notifications on my device?
  - id: putV1MeFcmToken
    intent: Register an FCM device token
    question: How do I register a device token for push notifications?
  - id: deleteV1Me
    intent: Disable my account
    question: How do I disable my own account?
  - id: getV1Me
    intent: Get my user profile
    question: What is my full profile, including teams and permissions?
  - id: putV1Me
    intent: Update my user profile
    question: How do I change my display name or email?
  phrasing_ops: 27
  slug: rentcheck-users-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Work Orders API from RentCheck — 3 operation(s) for work orders.
  name: RentCheck Work Orders API
  phrasing_intents:
  - id: postV1WorkOrdersProvidersByProvider
    intent: Create a work order for an integration provider
    question: How do I send a repair request to a vendor through an integration like Landlord Studio?
  - id: getV1WorkOrdersByWorkOrderId
    intent: Get a work order
    question: What is the status of a specific work order?
  - id: getV1WorkOrdersSkills
    intent: List skills available for work orders
    question: Which repair skills can I choose when creating a work order?
  phrasing_ops: 3
  slug: rentcheck-work-orders-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The Work Orders V2 API from RentCheck — 1 operation(s) for work orders v2.
  name: RentCheck Work Orders V2 API
  phrasing_intents:
  - id: getV2WorkOrders
    intent: List work orders
    question: What work orders have been created for a property?
  phrasing_ops: 1
  slug: rentcheck-work-orders-v2-api
- baseURL: https://prod-public-api.getrentcheck.com
  baseurl_source: declared
  description: The oAuth2 API from RentCheck — 8 operation(s) for oauth2.
  name: RentCheck O Auth2 API
  phrasing_intents:
  - id: postV1OAuth2Access
    intent: Complete the OAuth2 grant step
    question: How does the integration finish the OAuth2 flow after the user grants access?
  - id: getV1OAuth2Authentication
    intent: Render the OAuth2 login form
    question: What does the first step of the OAuth2 flow return for an integration app?
  - id: postV1OAuth2EmailPasswordAuth
    intent: Exchange email and password for tokens
    question: Can I get access and refresh tokens from an email and password?
  - id: postV1OAuth2Me
    intent: Identify the user behind a token
    question: Which user and organisation does my access token belong to?
  - id: postV1OAuth2RefreshToken
    intent: Refresh an access token
    question: How do I get a new access token when the old one expires?
  - id: postV1OAuth2Token
    intent: Exchange an OAuth2 code for tokens
    question: How does the integration exchange the one-time authorization code for tokens?
  - id: postV1OAuth2ValidateOrg
    intent: Confirm the organisation for an OAuth2 code
    question: How does the user pick which organisation an OAuth2 code is scoped to?
  - id: postV1OAuth2ValidateUser
    intent: Validate user credentials in OAuth2
    question: What happens when the user submits their email and password in the OAuth2 form?
  phrasing_ops: 8
  slug: rentcheck-oauth2-api
artifact_total: 69
collections:
- collection_type: open
  name: RentCheck REST Account Settings API
  slug: open-rentcheck-account-settings-api
- collection_type: open
  name: RentCheck REST Account Settings Automations API
  slug: open-rentcheck-automations-api
- collection_type: open
  name: RentCheck REST Account Settings Buildings API
  slug: open-rentcheck-buildings-api
- collection_type: open
  name: RentCheck REST Account Settings Chargebee API
  slug: open-rentcheck-chargebee-api
- collection_type: open
  name: RentCheck REST Account Settings Communities API
  slug: open-rentcheck-communities-api
- collection_type: open
  name: RentCheck REST Account Settings Dashboard API
  slug: open-rentcheck-dashboard-api
- collection_type: open
  name: RentCheck REST Account Settings File Requests API
  slug: open-rentcheck-file-requests-api
- collection_type: open
  name: RentCheck REST Account Settings Filter Segments API
  slug: open-rentcheck-filter-segments-api
- collection_type: open
  name: RentCheck REST Account Settings Inspection Features API
  slug: open-rentcheck-inspection-features-api
- collection_type: open
  name: RentCheck REST Account Settings Inspections API
  slug: open-rentcheck-inspections-api
- collection_type: open
  name: RentCheck REST Account Settings Inspections Templates API
  slug: open-rentcheck-inspections-templates-api
- collection_type: open
  name: RentCheck REST Account Settings Inspections V2 API
  slug: open-rentcheck-inspections-v2-api
- collection_type: open
  name: RentCheck REST Account Settings Integrations API
  slug: open-rentcheck-integrations-api
- collection_type: open
  name: RentCheck REST Account Settings LatchelProxy API
  slug: open-rentcheck-latchelproxy-api
- collection_type: open
  name: RentCheck REST Account Settings Leases API
  slug: open-rentcheck-leases-api
- collection_type: open
  name: RentCheck REST Account Settings Maintenance Flags API
  slug: open-rentcheck-maintenance-flags-api
- collection_type: open
  name: RentCheck REST Account Settings Maintenance Reports API
  slug: open-rentcheck-maintenance-reports-api
- collection_type: open
  name: RentCheck REST Account Settings Maintenance Reports V2 API
  slug: open-rentcheck-maintenance-reports-v2-api
- collection_type: open
  name: RentCheck REST Account Settings oAuth2 API
  slug: open-rentcheck-oauth2-api
- collection_type: open
  name: RentCheck REST Account Settings Permission Groups API
  slug: open-rentcheck-permission-groups-api
- collection_type: open
  name: RentCheck REST Account Settings Properties V2 API
  slug: open-rentcheck-properties-v2-api
- collection_type: open
  name: RentCheck REST Account Settings Properties V3 API
  slug: open-rentcheck-properties-v3-api
- collection_type: open
  name: RentCheck REST Account Settings Residents (deprecated) API
  slug: open-rentcheck-residents-deprecated-api
- collection_type: open
  name: RentCheck REST Account Settings Residents V2 API
  slug: open-rentcheck-residents-v2-api
- collection_type: open
  name: RentCheck REST Account Settings Residents V3 API
  slug: open-rentcheck-residents-v3-api
- collection_type: open
  name: RentCheck REST Account Settings Subscriptions API
  slug: open-rentcheck-subscriptions-api
- collection_type: open
  name: RentCheck REST Account Settings Teams API
  slug: open-rentcheck-teams-api
- collection_type: open
  name: RentCheck REST Account Settings Units API
  slug: open-rentcheck-units-api
- collection_type: open
  name: RentCheck REST Account Settings Users API
  slug: open-rentcheck-users-api
- collection_type: open
  name: RentCheck REST Account Settings Work Orders API
  slug: open-rentcheck-work-orders-api
- collection_type: open
  name: RentCheck REST Account Settings Work Orders V2 API
  slug: open-rentcheck-work-orders-v2-api
common:
- group: commercial
  href: https://artifacts.apis.io/rentcheck/plans/rentcheck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rentcheck-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/rentcheck/capabilities/rentcheck-capability-edges.yml
  title: RentCheck Business Capability Map
  type: CapabilityMap
  url: capabilities/rentcheck-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/rentcheck/overlays/rentcheck-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rentcheck-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/rentcheck/authentication/rentcheck-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rentcheck-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rentcheck/security/rentcheck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentcheck-domain-security.yml
- group: design
  href: https://artifacts.apis.io/rentcheck/conventions/rentcheck-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rentcheck-conventions.yml
- group: design
  href: https://artifacts.apis.io/rentcheck/errors/rentcheck-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rentcheck-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rentcheck/lifecycle/rentcheck-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rentcheck-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://help.getrentcheck.com/en/articles/9045668-rentcheck-api-updates
- group: design
  href: https://artifacts.apis.io/rentcheck/conformance/rentcheck-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rentcheck-conformance.yml
- group: design
  href: https://artifacts.apis.io/rentcheck/data-model/rentcheck-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rentcheck-data-model.yml
- group: agent
  href: https://artifacts.apis.io/rentcheck/mcp/rentcheck-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rentcheck-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rentcheck/llms/rentcheck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rentcheck-llms.txt
- group: agent
  href: https://artifacts.apis.io/rentcheck/skills/rentcheck-schedule-inspection.md
  title: ''
  type: AgentSkill
  url: skills/rentcheck-schedule-inspection.md
- group: agent
  href: https://artifacts.apis.io/rentcheck/skills/rentcheck-process-inspection-results.md
  title: ''
  type: AgentSkill
  url: skills/rentcheck-process-inspection-results.md
- group: operate
  href: https://artifacts.apis.io/rentcheck/changelog/rentcheck-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rentcheck-changelog.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.getrentcheck.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.getrentcheck.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://app.getrentcheck.com/account/integrations/rentcheck-api
- group: operate
  title: ''
  type: Support
  url: https://help.getrentcheck.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.getrentcheck.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.getrentcheck.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getrentcheck
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getrentcheck.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.getrentcheck.com/get-started
- group: start
  title: ''
  type: Login
  url: https://app.getrentcheck.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getrentcheck.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getrentcheck.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.getrentcheck.com/integrations
- group: company
  title: ''
  type: Website
  url: https://getrentcheck.com/
- group: commercial
  href: https://artifacts.apis.io/rentcheck/terms/rentcheck-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rentcheck-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rentcheck/privacy/rentcheck-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rentcheck-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/rentcheck/deprecation/rentcheck-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/rentcheck-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/rentcheck/eligibility/rentcheck-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rentcheck-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rentcheck/ai-preferences/rentcheck-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rentcheck-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rentcheck/data-license/rentcheck-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rentcheck-data-license.yml
created: '2026-07-17'
description: RentCheck is a resident-led property inspection platform used by 1,000+ property management companies to run guided move-in, move-out, routine, and maintenance inspections that residents complete from their smartphone, producing standardized, time-stamped photo reports. Its REST API (OpenAPI 3.1, 160 paths / 217 operations) lets developers pull property, unit, building, community, and resident data, schedule and create inspections from customizable templates, review inspection features and photos, flag maintenance issues, and wire results into property-management systems such as AppFolio, Rent Manager, Rentvine, Buildium, Latchel, and Zapier.
finops:
- has_sources: true
  method: derived
  name: RentCheck Finops
  primary_unit: ''
  service_category: ''
  slug: rentcheck-finops
  template: true
image: https://cdn.prod.website-files.com/64c252917dda086383e12e96/6945920e3577a32b09f7b34d_RentCheck_Open_Graph.png
layout: provider
modified: '2026-07-20'
name: RentCheck
nav: Providers
network: true
overview: 'RentCheck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Account Settings API, Automations API, Buildings API, and 28 more. Tagged areas include Company, Property Management, Property Inspection, Real Estate, and PropTech.


  The RentCheck catalog on APIs.io includes 1 Spectral governance ruleset.


  RentCheck''s developer surface includes authentication, changelog, documentation, getting-started guide, support, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: RentCheck Plans Pricing
  plan_count: 3
  slug: rentcheck-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: RentCheck API Rules
  rule_count: 66
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 18
  slug: rentcheck-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 51.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.84
  coverage:
    artifact_dirs: 39
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 63.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 58.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/rentcheck/rentcheck-2026-08-17T081520.png
security:
- kind: authentication
  name: RentCheck Authentication
  slug: rentcheck-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: RentCheck Domain Security
  slug: rentcheck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Process RentCheck inspection results
  slug: rentcheck-process-inspection-results
  url: https://artifacts.apis.io/rentcheck/skills/rentcheck-process-inspection-results.md
- name: Schedule a RentCheck inspection
  slug: rentcheck-schedule-inspection
  url: https://artifacts.apis.io/rentcheck/skills/rentcheck-schedule-inspection.md
slug: rentcheck
tags:
- Company
- Property Management
- Property Inspection
- Real Estate
- PropTech
- Inspection
- Maintenance
- Rentals
website: https://getrentcheck.com/
---
