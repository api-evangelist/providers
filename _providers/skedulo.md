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
    auth_clarity: bearer
    cli: half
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 129
  human_in_the_loop: 7
  name: Skedulo Agentic Access
  operation_count: 235
  slug: skedulo-agentic-access
  summary_line: 235 operations · 129 acting · 7 human-in-the-loop
api_count: 21
apis:
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Admin API from Skedulo — 6 operation(s) for admin.
  name: Skedulo Admin API
  phrasing_intents:
  - id: adminGetApiUser
    intent: Get a tenant's API user
    question: What API user is set up for a tenant?
  - id: postAdminApiUserBulk
    intent: Look up API users for several tenants
    question: Can I fetch the API users for a list of tenants in one call?
  - id: adminFetchAllApiTokens
    intent: List all API tokens for a tenant
    question: Which API tokens exist for a tenant, including revoked ones?
  - id: adminFetchApiToken
    intent: Get one API token's metadata
    question: Can I look up a single API token on a tenant by its JTI?
  - id: adminRevokeToken
    intent: Revoke an API token
    question: How do I stop an API token from working?
  - id: adminUnrevokeToken
    intent: Reinstate a revoked API token
    question: Can I undo a token revocation and make it work again?
  phrasing_ops: 6
  slug: skedulo-admin-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The api-controller API from Skedulo — 5 operation(s) for api-controller.
  name: Skedulo API Controller API
  phrasing_intents:
  - id: transactionsSimple
    intent: List record change transactions (simple format)
    question: How do I see every data change made by a user in a time window?
  - id: transactions
    intent: List record change transactions
    question: Which users changed a given record type, and how?
  - id: recordChangesForTenantSimple
    intent: List another tenant's record changes (simple)
    question: How do I audit data changes for a different tenant using an admin token?
  - id: recordChangesSimple
    intent: List record changes (simple format)
    question: What's the simpler response shape for the current tenant's record changes?
  - id: recordChanges
    intent: List record changes
    question: Which records changed in my tenant over a date range?
  phrasing_ops: 5
  slug: skedulo-api-controller-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Api User API from Skedulo — 4 operation(s) for api user.
  name: Skedulo Api User API
  phrasing_intents:
  - id: setApiUser
    intent: Set the API user for a tenant
    question: How do I make a specific user the API user for my tenant?
  - id: removeApiUser
    intent: Remove the tenant's API user
    question: How do I clear the API user from a tenant?
  - id: getApiUserClientCredentials
    intent: Get client credentials for the API user
    question: Where do I find the client ID and secret for the API user?
  - id: listApiUserCandidates
    intent: List users eligible to be the API user
    question: Which users can be set as the API user?
  - id: verifyApiUser
    intent: Check whether the API user is verified
    question: Is the API user verified?
  phrasing_ops: 5
  slug: skedulo-api-user-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Async Job Management API from Skedulo — 2 operation(s) for async job management.
  name: Skedulo Async Job Management API
  phrasing_intents:
  - id: createEvaluateViolationsJobAndTasks
    intent: Evaluate roster violations over a time window
    question: How do I run a batch evaluation of roster violations for a period?
  - id: getJobById
    intent: Get a batch violation evaluation job
    question: Has my roster violation evaluation job finished?
  phrasing_ops: 2
  slug: skedulo-async-job-management-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Attachment API from Skedulo — 2 operation(s) for attachment.
  name: Skedulo Attachment API
  phrasing_intents:
  - id: downloadFile
    intent: Download a file attachment
    question: How do I download a file attachment from Skedulo?
  - id: renameFile
    intent: Rename a file attachment
    question: Can I rename a file attachment?
  - id: deleteFile
    intent: Delete a file attachment
    question: How do I delete a file attachment?
  - id: getAttachmentMetadata
    intent: Get metadata for a file attachment
    question: What EXIF data is stored for an image or video file?
  phrasing_ops: 4
  slug: skedulo-attachment-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Attachments API from Skedulo — 2 operation(s) for attachments.
  name: Skedulo Attachments API
  phrasing_intents:
  - id: getFiles
    intent: List attachments for parent records
    question: Which files are attached to a roster or shift?
  - id: getFilesSingle
    intent: List attachments for one parent
    question: What files are attached to a single roster or shift?
  - id: uploadReturnOldMeta
    intent: Upload a file and return its old metadata
    question: How do I attach a file to a roster or shift and get its old metadata back?
  - id: uploadReturnNewMeta
    intent: Upload a file and return its new metadata
    question: How do I attach a file to a roster or shift and get its new metadata back?
  phrasing_ops: 4
  slug: skedulo-attachments-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Autocomplete API from Skedulo — 1 operation(s) for autocomplete.
  name: Skedulo Autocomplete API
  phrasing_intents:
  - id: postAutocomplete
    intent: Suggest address completions
    question: How do I suggest addresses as a user types an address?
  phrasing_ops: 1
  slug: skedulo-autocomplete-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Availability API from Skedulo — 6 operation(s) for availability.
  name: Skedulo Availability API
  phrasing_intents:
  - id: getAvailability
    intent: Get resource availability over a period
    question: How do I see which staff are free to book between two dates?
  - id: postAvailability
    intent: Get resource availability over a period (POST)
    question: Can I fetch resource availability for many resources in one POST request?
  - id: postAvailabilitySimple
    intent: Get resource availability
    question: How do I check which staff have a gap open between two times?
  - id: getAvailabilitySimple
    intent: Get simplified resource availability (deprecated GET)
    question: Is there a deprecated GET endpoint that returns merged availability intervals?
  - id: postAvailableResources
    intent: Find resources available in a time period
    question: Which staff are available to book in a given region?
  - id: postAvailabilityPatterns
    intent: Create or update availability patterns
    question: How do I create recurring availability patterns for staff?
  - id: availabilityMigrationStatus
    intent: Check the availability pattern migration status
    question: Has the availability template to pattern migration finished?
  - id: availabilityMigrationMigrate
    intent: Migrate availability templates to patterns
    question: How do I convert all availability templates to patterns?
  phrasing_ops: 8
  slug: skedulo-availability-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Avatar API from Skedulo — 1 operation(s) for avatar.
  name: Skedulo Avatar API
  phrasing_intents:
  - id: getAvatarFor
    intent: Get avatar URLs for users
    question: How do I get profile picture URLs for several users at once?
  phrasing_ops: 1
  slug: skedulo-avatar-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Batch API from Skedulo — 2 operation(s) for batch.
  name: Skedulo Batch API
  phrasing_intents:
  - id: GetBatchSchedulesByIds
    intent: Get several batch schedules by ID
    question: How do I fetch a batch of optimization schedules by their IDs?
  - id: BatchSchedule
    intent: Create a batch of scheduled optimizations
    question: How do I run a batch of optimization runs for a set of jobs?
  - id: GetBatchSchedule
    intent: Get a batch schedule's status
    question: Is my batch schedule running or has it finished?
  - id: UpdateBatchSchedule
    intent: Replace a batch schedule's configuration
    question: How do I change the recurrence or timing of an existing batch schedule?
  - id: DeleteBatchSchedule
    intent: Delete a batch schedule
    question: How do I stop a batch schedule from running again?
  phrasing_ops: 5
  slug: skedulo-batch-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Config API from Skedulo — 5 operation(s) for config.
  name: Skedulo Config API
  phrasing_intents:
  - id: configTeamMobileV3
    intent: Get a team's mobile v3 config
    question: What mobile v3 configuration does a team have for a given name?
  - id: configTeamWebUser
    intent: Get the team's web authentication config
    question: What web authentication configuration does my team use?
  - id: configTeamMobileUser
    intent: Get the team's mobile authentication config
    question: What mobile authentication configuration does my team have?
  - id: configTeamMobileV3User
    intent: Get the team's mobile v3 config
    question: What mobile v3 configuration does my team have?
  - id: layoutObjectDefault
    intent: Get the default layout for an object
    question: What is the default layout for a given object?
  phrasing_ops: 5
  slug: skedulo-config-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Device Notification Information and Registration API from Skedulo — 1 operation(s) for device notification information and registration.
  name: Skedulo Device Notification Information and Registration API
  phrasing_intents:
  - id: postDeviceId
    intent: Register a device ID for push notifications
    question: How do I register a device so it can receive push notifications?
  - id: deleteDeviceId
    intent: Unregister a device ID
    question: How do I stop push notifications going to a device?
  phrasing_ops: 2
  slug: skedulo-device-notification-information-and-registration-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Directions API from Skedulo — 1 operation(s) for directions.
  name: Skedulo Directions API
  phrasing_intents:
  - id: postDirections
    intent: Get directions between locations
    question: How do I get driving directions from a start address to a destination?
  phrasing_ops: 1
  slug: skedulo-directions-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The DistanceMatrix API from Skedulo — 1 operation(s) for distancematrix.
  name: Skedulo DistanceMatrix API
  phrasing_intents:
  - id: postDistanceMatrix
    intent: Compute travel distance and time between locations
    question: How far and how long does it take to drive between a list of addresses?
  phrasing_ops: 1
  slug: skedulo-distancematrix-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Features API from Skedulo — 5 operation(s) for features.
  name: Skedulo Features API
  phrasing_intents:
  - id: getFeaturesDescriptions
    intent: List feature flag status and descriptions
    question: Which feature flags are on and what do they do?
  - id: getFeaturesByTenantId
    intent: Get feature flag status for one tenant
    question: Is a particular feature flag on for one tenant?
  - id: getFeaturesDescriptionsByTenantId
    intent: Get feature flag status with descriptions for one tenant
    question: Which feature flags are on for a tenant and what do they mean?
  - id: postFeaturesTenantsSearch
    intent: Check feature flag status across tenants
    question: Can I check feature flag status for several tenants at once?
  - id: postFeaturesDescriptionsTenantsSearch
    intent: Get feature flag status and descriptions across tenants
    question: Can I see flag status and descriptions for many tenants in one call?
  phrasing_ops: 5
  slug: skedulo-features-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Geocode API from Skedulo — 1 operation(s) for geocode.
  name: Skedulo Geocode API
  phrasing_intents:
  - id: postGeocode
    intent: Geocode a list of addresses
    question: How do I turn a list of addresses into latitude and longitude coordinates?
  phrasing_ops: 1
  slug: skedulo-geocode-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Geoservices API from Skedulo — 1 operation(s) for geoservices.
  name: Skedulo Geoservices API
  phrasing_intents:
  - id: /geoservices/travel-time
    intent: Calculate travel time for resources across their work
    question: How long will it take each of my resources to travel between their jobs?
  phrasing_ops: 1
  slug: skedulo-geoservices-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Grid API from Skedulo — 1 operation(s) for grid.
  name: Skedulo Grid API
  slug: skedulo-grid-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The ICal API from Skedulo — 1 operation(s) for ical.
  name: Skedulo ICal API
  phrasing_intents:
  - id: getICal
    intent: Get an iCal feed by token
    question: How do I get the iCal calendar feed for a given token?
  phrasing_ops: 1
  slug: skedulo-ical-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Internal API from Skedulo — 1 operation(s) for internal.
  name: Skedulo Internal API
  phrasing_intents:
  - id: internalInitializeTenant
    intent: Initialize a tenant's schema
    question: How do I set up a new Skedulo or Salesforce tenant schema?
  phrasing_ops: 1
  slug: skedulo-internal-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Job Notifications and Responses API from Skedulo — 4 operation(s) for job notifications and responses.
  name: Skedulo Job Notifications and Responses API
  phrasing_intents:
  - id: postDispatch
    intent: Dispatch a resource to a job
    question: How do I send a resource to a job?
  - id: postNotify
    intent: Remind allocated resources of a job
    question: Can I remind a resource that they are allocated to a job?
  - id: postNotifyCancel
    intent: Notify resources a job was cancelled
    question: How do I tell resources a job was cancelled?
  - id: postOneoff
    intent: Send a one-off message to a resource
    question: Can I send a push or SMS message to a resource?
  phrasing_ops: 4
  slug: skedulo-job-notifications-and-responses-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Job scheduling API from Skedulo — 3 operation(s) for job scheduling.
  name: Skedulo Job scheduling API
  phrasing_intents:
  - id: createRecurringScheduleFromExistingJob
    intent: Create a recurring schedule from an existing job
    question: How do I turn an existing job into a recurring schedule?
  - id: preview
    intent: Preview a recurring schedule
    question: What intervals would a recurring schedule generate?
  - id: createRecurringSchedule
    intent: Create a recurring schedule from a base job
    question: How do I create a recurring schedule from a base job?
  - id: updateJobs
    intent: Update jobs in a recurring schedule
    question: How do I change the duration of jobs in a recurring schedule?
  phrasing_ops: 4
  slug: skedulo-job-scheduling-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Limits API from Skedulo — 1 operation(s) for limits.
  name: Skedulo Limits API
  phrasing_intents:
  - id: GetLimits
    intent: Get the tenant's optimization limits
    question: What is the maximum number of jobs or resources allowed in one optimization run?
  phrasing_ops: 1
  slug: skedulo-limits-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Link Resource API from Skedulo — 1 operation(s) for link resource.
  name: Skedulo Link Resource API
  phrasing_intents:
  - id: linkResource
    intent: Link a resource to a user
    question: How do I assign a resource to a user?
  - id: unlinkResource
    intent: Unlink a resource from a user
    question: How do I remove a resource from a user?
  phrasing_ops: 2
  slug: skedulo-link-resource-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Link Temp Id API from Skedulo — 1 operation(s) for link temp id.
  name: Skedulo Link Temp Id API
  phrasing_intents:
  - id: linkIds
    intent: Link a temporary id to its real id
    question: How do I swap temporary files into their real record?
  phrasing_ops: 1
  slug: skedulo-link-temp-id-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Location API from Skedulo — 4 operation(s) for location.
  name: Skedulo Location API
  phrasing_intents:
  - id: locationLatest
    intent: Get the latest location of resources
    question: Where is each of my resources located right now?
  - id: locationHistory
    intent: Get a resource's location history
    question: What path did a resource follow over a time window?
  - id: locationUpdate
    intent: Report a resource's current location
    question: How does a resource report its current position?
  - id: locationResourcesWithinDistance
    intent: Find resources near a location
    question: Which resources are within a set distance of a point?
  phrasing_ops: 4
  slug: skedulo-location-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Meetings API from Skedulo — 2 operation(s) for meetings.
  name: Skedulo Meetings API
  phrasing_intents:
  - id: createMeeting
    intent: Host a virtual meeting
    question: How do I schedule a virtual meeting hosted by a resource?
  - id: getMeeting
    intent: Get a virtual meeting
    question: What are the details of a hosted meeting?
  - id: updateMeeting
    intent: Update a virtual meeting
    question: How do I reschedule a hosted meeting?
  - id: deleteMeeting
    intent: Delete a virtual meeting
    question: How do I cancel a hosted meeting?
  phrasing_ops: 4
  slug: skedulo-meetings-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Metadata API from Skedulo — 1 operation(s) for metadata.
  name: Skedulo Metadata API
  phrasing_intents:
  - id: metadataUser
    intent: Get the authenticated user's metadata
    question: Which team and resources does the signed-in user belong to?
  phrasing_ops: 1
  slug: skedulo-metadata-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Notification Templates API from Skedulo — 3 operation(s) for notification templates.
  name: Skedulo Notification Templates API
  phrasing_intents:
  - id: getV2TemplatesDefaults
    intent: Get default values for notification templates
    question: What default values do notification templates start with?
  - id: getV2Templates
    intent: List notification templates
    question: Which notification templates are configured?
  - id: templateV2Upsert
    intent: Create or update a notification template
    question: How do I set a custom template for email or SMS?
  - id: deleteV2TemplateByTypeByProtocol
    intent: Delete a notification template
    question: How do I remove a custom template so messages fall back to the default?
  phrasing_ops: 4
  slug: skedulo-notification-templates-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Offers API from Skedulo — 7 operation(s) for offers.
  name: Skedulo Offers API
  phrasing_intents:
  - id: postOfferJobResourceByResourceJobOfferIdAccept
    intent: Accept a job offer
    question: Can I accept a job offer for a resource?
  - id: postOfferJobResourceByResourceJobOfferIdDecline
    intent: Decline a job offer
    question: What happens to a job offer after I decline it?
  - id: postOfferJobByJobOfferIdNotify
    intent: Notify resources of a job offer
    question: How do I alert staff about an open job offer?
  - id: postOfferShiftResourceByResourceShiftOfferIdAccept
    intent: Accept a shift offer
    question: Can I accept a shift offer for a resource?
  - id: postOfferJobByJobOfferIdCancel
    intent: Cancel a job offer
    question: How do I cancel a job offer?
  - id: postOfferShiftResourceByResourceShiftOfferIdDecline
    intent: Decline a shift offer
    question: What happens to a shift offer after I decline it?
  - id: postOfferShiftByShiftOfferIdNotify
    intent: Notify resources of a shift offer
    question: How do I get staff to accept an open shift offer?
  phrasing_ops: 7
  slug: skedulo-offers-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Optimize API from Skedulo — 2 operation(s) for optimize.
  name: Skedulo Optimize API
  phrasing_intents:
  - id: suggest
    intent: Suggest a time to schedule a single job
    question: What is the best time to schedule a job given my resources' availability?
  - id: /optimize/resource_suggestions
    intent: Suggest resources for a job
    question: Which resources are best for a job within a time range?
  phrasing_ops: 2
  slug: skedulo-optimize-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Org Preference API from Skedulo — 1 operation(s) for org preference.
  name: Skedulo Org Preference API
  phrasing_intents:
  - id: postOrgPreferenceSalesforceMfa
    intent: Set Salesforce MFA enforcement and SSO URL
    question: How do I require MFA for my Salesforce org through Skedulo?
  phrasing_ops: 1
  slug: skedulo-org-preference-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Place API from Skedulo — 1 operation(s) for place.
  name: Skedulo Place API
  phrasing_intents:
  - id: postPlace
    intent: Get detailed information for a place
    question: How do I get the full details for a place from its place ID?
  phrasing_ops: 1
  slug: skedulo-place-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Policy Management API from Skedulo — 2 operation(s) for policy management.
  name: Skedulo Policy Management API
  phrasing_intents:
  - id: getPolicyById
    intent: Get a policy by ID
    question: Can I look up one policy by its ID?
  - id: updatePolicy
    intent: Update an existing policy
    question: How do I rename or disable an existing policy?
  - id: deletePolicy
    intent: Delete a policy
    question: Can I delete a policy I no longer use?
  - id: getPolicies
    intent: List policies
    question: Which policies are currently enabled?
  - id: createPolicy
    intent: Create a new policy
    question: How do I create a new policy from a template?
  phrasing_ops: 5
  slug: skedulo-policy-management-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Policy Template Management API from Skedulo — 2 operation(s) for policy template management.
  name: Skedulo Policy Template Management API
  phrasing_intents:
  - id: applyTemplate
    intent: Apply a policy template to a user
    question: How do I apply a policy template to a user?
  - id: getTemplates
    intent: List policy templates
    question: What policy templates are available?
  phrasing_ops: 2
  slug: skedulo-policy-template-management-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Provision API from Skedulo — 6 operation(s) for provision.
  name: Skedulo Provision API
  phrasing_intents:
  - id: standaloneUsers
    intent: Create standalone users and resources
    question: How do I create a new standalone user and their resources in a tenant?
  - id: updateStandaloneUser
    intent: Update standalone Pulse users and resources
    question: Can I update details for users on a Skedulo Pulse tenant?
  - id: standaloneUsersBulk
    intent: Bulk create users (deprecated)
    question: Is bulk user creation still supported for standalone users?
  - id: standaloneUsersBulkFromFile
    intent: Import users from a file (deprecated)
    question: Can I import standalone users from a CSV or JSON file?
  - id: standaloneUsersLocal
    intent: Create SSO-only users
    question: How do I create users who only log in with SSO?
  - id: standaloneUsersBulkFromFileLocal
    intent: Import SSO-only users from a file
    question: Can I import SSO-only users from a file?
  - id: getProcessedUsers
    intent: Check a bulk user import task
    question: Has my bulk user import finished?
  phrasing_ops: 7
  slug: skedulo-provision-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Recipe API from Skedulo — 4 operation(s) for recipe.
  name: Skedulo Recipe API
  phrasing_intents:
  - id: GetRecipes
    intent: List optimization recipes
    question: Which optimizer recipes are available to my tenant?
  - id: CreateRecipe
    intent: Create an optimization recipe
    question: How do I save a set of optimizer weights as a recipe?
  - id: GetRecipeById
    intent: Get an optimization recipe
    question: What objective weights and options does a particular recipe use?
  - id: UpdateRecipe
    intent: Replace an optimization recipe
    question: How do I change the weights of an existing recipe?
  - id: SetDefaultRecipe
    intent: Set the tenant's default recipe
    question: Which recipe settings are used when I schedule without picking one?
  - id: GetDefaultRecipe
    intent: Get the tenant's default recipe
    question: What recipe is used when I schedule without a recipe?
  phrasing_ops: 6
  slug: skedulo-recipe-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Resource allocations API from Skedulo — 2 operation(s) for resource allocations.
  name: Skedulo Resource allocations API
  phrasing_intents:
  - id: upsertJobAllocations
    intent: Create or update job allocations for resources
    question: How do I allocate resources to jobs in a recurring schedule?
  - id: deleteJobAllocations
    intent: Delete job allocations for resources
    question: How do I remove job allocations for a recurring schedule?
  phrasing_ops: 2
  slug: skedulo-resource-allocations-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Rule Management API from Skedulo — 3 operation(s) for rule management.
  name: Skedulo Rule Management API
  phrasing_intents:
  - id: getRuleById
    intent: Get a permission rule
    question: How do I look up one rule by its ID?
  - id: updateRule
    intent: Update a permission rule
    question: How do I change the filter on an existing rule?
  - id: deleteRule
    intent: Delete a permission rule
    question: How do I remove a rule from a policy?
  - id: getRules
    intent: List permission rules
    question: Which rules are defined in my policies?
  - id: createRule
    intent: Create a permission rule
    question: How do I create a rule that limits who can access a custom object?
  - id: getRulesForCurrentUser
    intent: Get the resolved rules for me
    question: Which rules actually apply to my user right now?
  phrasing_ops: 6
  slug: skedulo-rule-management-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Rule Violation Management API from Skedulo — 12 operation(s) for rule violation management.
  name: Skedulo Rule Violation Management API
  phrasing_intents:
  - id: upsertCustomViolation
    intent: Record a custom rule violation
    question: How do I log a custom rule violation for a target object?
  - id: deleteCustomViolation
    intent: Delete one custom rule violation
    question: How do I remove a single custom violation by its rule and target?
  - id: upsertManyCustomViolation
    intent: Batch record custom rule violations
    question: Can I record many custom violations in one request?
  - id: deleteCustomViolations
    intent: Delete many custom rule violations
    question: How do I delete several custom violations by key?
  - id: resetViolationOffsets
    intent: Reset core violation change offsets
    question: How do I reset the change event offset for core violations?
  - id: getViolationsForTargets
    intent: Find violations by filter
    question: Which violations match a given filter?
  - id: getViolationsForTargets_1
    intent: Find violations affecting target objects
    question: What violations affect a list of target objects?
  - id: assignViolationUser
    intent: Assign a user to a violation
    question: How do I assign a user to a violation?
  phrasing_ops: 14
  slug: skedulo-rule-violation-management-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Rules API from Skedulo — 2 operation(s) for rules.
  name: Skedulo Rules API
  phrasing_intents:
  - id: rules_resolve
    intent: Resolve record access rules into filters
    question: How do I turn my record access rules into valid EQL filters?
  - id: rules_user
    intent: Get the current user's record access rules
    question: What record access rules does the signed-in user have?
  phrasing_ops: 2
  slug: skedulo-rules-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Run API from Skedulo — 7 operation(s) for run.
  name: Skedulo Run API
  phrasing_intents:
  - id: GetRuns
    intent: List optimization runs
    question: Which optimization runs have been run on my schedule?
  - id: GetRunById
    intent: Get an optimization run
    question: What is the status and timing of one optimization run?
  - id: GetRunDiff
    intent: Get the allocation diff of a run
    question: Which resources were allocated or deallocated in an optimization run?
  - id: GetRunResults
    intent: Get optimization results for a run
    question: Which allocations were assigned or left unscheduled in a completed run?
  - id: GetRunModel
    intent: Get the anonymized model of a run
    question: What anonymized feature model did an optimization run solve?
  - id: GetRunRemodel
    intent: Get the final remodel of a run
    question: What does the final remodel of an optimization run look like with scheduled allocations?
  - id: GetRunMeta
    intent: Get metadata for an optimization run
    question: What metadata has been recorded for an optimization run?
  phrasing_ops: 7
  slug: skedulo-run-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Salesforce API from Skedulo — 1 operation(s) for salesforce.
  name: Skedulo Salesforce API
  phrasing_intents:
  - id: initializeTenantSalesforce
    intent: Install Salesforce for a new tenant
    question: How does a new tenant get connected to Salesforce?
  phrasing_ops: 1
  slug: skedulo-salesforce-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Schedule API from Skedulo — 14 operation(s) for schedule.
  name: Skedulo Schedule API
  phrasing_intents:
  - id: ScheduleRun
    intent: Start an optimization run
    question: How do I kick off a one-off optimization run for a plan?
  - id: GetScheduleRuns
    intent: List optimization runs
    question: Which optimization runs have been run on my tenant?
  - id: GetScheduleRunById
    intent: Get an optimization run
    question: What is the status and timing of a specific optimization run?
  - id: GetScheduleRunRoutes
    intent: Get planned routes for a run
    question: What travel routes did the optimization plan for each resource?
  - id: GetScheduleRunResults
    intent: Get optimization results for a run
    question: Which jobs were scheduled and which could not be?
  - id: GetScheduleRunParams
    intent: Get the input parameters of a run
    question: What jobs and resources were used to configure a schedule run?
  - id: GetScheduleRunSave
    intent: Check a run's save status
    question: Has a completed optimization run been saved yet?
  - id: ScheduleRunSave
    intent: Save a completed optimization run
    question: How do I apply the scheduled allocations to the system?
  phrasing_ops: 15
  slug: skedulo-schedule-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Schedule summaries API from Skedulo — 2 operation(s) for schedule summaries.
  name: Skedulo Schedule summaries API
  phrasing_intents:
  - id: listRecurringSchedules
    intent: List recurring schedule summaries
    question: Which recurring schedules are set up in Skedulo?
  - id: getSingleRecurringSchedules
    intent: Get a recurring schedule summary
    question: What are the details of one recurring schedule?
  phrasing_ops: 2
  slug: skedulo-schedule-summaries-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The scheduling API from Skedulo — 7 operation(s) for scheduling.
  name: Skedulo Scheduling API
  phrasing_intents:
  - id: copyScheduleAsync
    intent: Copy scheduled work (deprecated async)
    question: Can I copy jobs, shifts and activities with their allocations and tags using the deprecated async copy endpoint?
  - id: copySchedule
    intent: Copy scheduled work
    question: How do I copy jobs, shifts and activities with their allocations and tags?
  - id: copyScheduleAsyncResults
    intent: Check a deprecated async copy task (deprecated)
    question: Has the deprecated async copy task finished?
  - id: copyScheduleResults
    intent: Check an asynchronous schedule copy
    question: Has my async schedule copy finished?
  - id: dispatchSchedule
    intent: Publish allocated work
    question: How do I publish allocated jobs and shifts to the schedule?
  - id: applyScheduleTemplate
    intent: Apply a schedule template
    question: How do I convert a schedule template into real jobs and shifts?
  - id: applyScheduleTemplateResults
    intent: Check an async template apply task
    question: Has my async template apply task finished?
  phrasing_ops: 7
  slug: skedulo-scheduling-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Schema API from Skedulo — 1 operation(s) for schema.
  name: Skedulo Schema API
  phrasing_intents:
  - id: graphqlSchema
    intent: Get the GraphQL schema
    question: What does the GraphQL schema look like for Skedulo?
  phrasing_ops: 1
  slug: skedulo-schema-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The SMS Messaging API from Skedulo — 2 operation(s) for sms messaging.
  name: Skedulo SMS Messaging API
  phrasing_intents:
  - id: getSms
    intent: List sent SMS messages
    question: Which SMS messages have been sent to a customer and what was their delivery status?
  - id: postSms
    intent: Send an SMS to a phone number
    question: How do I send a text message to a customer's phone?
  - id: postSmsConfirmationRequest
    intent: Request job confirmation by SMS
    question: How do I ask a customer to confirm a job by text?
  phrasing_ops: 3
  slug: skedulo-sms-messaging-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Solve API from Skedulo — 3 operation(s) for solve.
  name: Skedulo Solve API
  phrasing_intents:
  - id: Solve
    intent: Optimize a roster model
    question: How do I run a one-off optimization on a roster model?
  - id: Evaluate
    intent: Evaluate a roster model without changing it
    question: Can I see how good a current roster assignment would be if optimized?
  - id: SolvePlanned
    intent: Optimize a rostering model from a plan
    question: How do I optimize a rostering model using a plan I built with the schedule plan endpoint?
  phrasing_ops: 3
  slug: skedulo-solve-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Standalone API from Skedulo — 5 operation(s) for standalone.
  name: Skedulo Standalone API
  phrasing_intents:
  - id: standaloneCreateObject
    intent: Create a custom object
    question: How do I create a custom object to store my own data?
  - id: standaloneDeleteObject
    intent: Delete a custom object
    question: How do I delete a custom object and all its data?
  - id: standaloneTrackObject
    intent: Track a custom object
    question: How do I get row changes for a custom object via webhooks?
  - id: standaloneUntrackObject
    intent: Stop tracking a custom object
    question: How do I stop receiving webhooks for a custom object?
  - id: standaloneCreateField
    intent: Create a standalone custom field
    question: How do I add a custom field to an existing object?
  - id: standaloneDeleteField
    intent: Delete a custom field
    question: How do I delete a custom field and its data?
  phrasing_ops: 6
  slug: skedulo-standalone-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Standard Fields API from Skedulo — 1 operation(s) for standard fields.
  name: Skedulo Standard Fields API
  phrasing_intents:
  - id: standardFields
    intent: Get standard field mappings for an object
    question: Which standard fields and Salesforce mappings exist for a custom object?
  phrasing_ops: 1
  slug: skedulo-standard-fields-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Static API from Skedulo — 2 operation(s) for static.
  name: Skedulo Static API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a static file
    question: How do I upload a standalone file?
  - id: searchFiles
    intent: Find static files by type and name
    question: Can I search static files by type and name?
  - id: downloadStaticFile
    intent: Download a static file
    question: Can I download a static file from S3?
  - id: updateFile
    intent: Rename or redescribe a static file
    question: Can I rename a static file?
  - id: deleteStaticFile
    intent: Delete a static file
    question: How do I delete a static file?
  phrasing_ops: 5
  slug: skedulo-static-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Subscriptions API from Skedulo — 1 operation(s) for subscriptions.
  name: Skedulo Subscriptions API
  phrasing_intents:
  - id: graphqlSubscriptions
    intent: Set up a GraphQL subscription
    question: How do I subscribe to real-time updates with GraphQL?
  phrasing_ops: 1
  slug: skedulo-subscriptions-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Suggest API from Skedulo — 3 operation(s) for suggest.
  name: Skedulo Suggest API
  phrasing_intents:
  - id: Suggest
    intent: Get scheduling suggestions for a job
    question: How do I get start times for a job across my resources?
  - id: GetSuggestions
    intent: Get the results of a scheduling suggestion run
    question: What did a scheduling suggestion run produce?
  - id: GetFeatureSuggestions
    intent: Get raw feature model suggestions
    question: Can I see the raw feature model suggestions from a run?
  phrasing_ops: 3
  slug: skedulo-suggest-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Template API from Skedulo — 3 operation(s) for template.
  name: Skedulo Template API
  phrasing_intents:
  - id: createTemplate
    intent: Create a configuration template
    question: How do I create a new configuration template?
  - id: updateTemplate
    intent: Rename an existing template
    question: Can I rename a template I already created?
  - id: deleteTemplate
    intent: Delete a configuration template
    question: How do I delete a template?
  - id: getValuePairs
    intent: Get the values of a template
    question: What values are set on a template?
  - id: overrideTemplateValues
    intent: Replace all values on a template
    question: How do I overwrite every value on a template?
  phrasing_ops: 5
  slug: skedulo-template-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Templates API from Skedulo — 1 operation(s) for templates.
  name: Skedulo Templates API
  phrasing_intents:
  - id: getTemplates
    intent: List a schema's templates
    question: What templates are available for a given schema?
  phrasing_ops: 1
  slug: skedulo-templates-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The tenant-controller API from Skedulo — 1 operation(s) for tenant-controller.
  name: Skedulo Tenant Controller API
  phrasing_intents:
  - id: getTenantStatus
    intent: Check a tenant's event-store status
    question: Is a particular tenant's event-store up and running?
  - id: deleteTenantData
    intent: Delete a tenant's event-store data
    question: How do I wipe all event-store data for a tenant?
  phrasing_ops: 2
  slug: skedulo-tenant-controller-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Timezone API from Skedulo — 1 operation(s) for timezone.
  name: Skedulo Timezone API
  phrasing_intents:
  - id: getTimezone
    intent: Look up a location's timezone
    question: What timezone and offset applies to a location at a given time?
  phrasing_ops: 1
  slug: skedulo-timezone-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Token API from Skedulo — 4 operation(s) for token.
  name: Skedulo Token API
  phrasing_intents:
  - id: createApiToken
    intent: Create an API token
    question: How do I create an API token for my own user?
  - id: getToken
    intent: Get a calendar token for the current user
    question: How do I get an iCal token for my calendar?
  - id: fetchAllApiTokens
    intent: Get an API token by its JTI
    question: How do I look up an API token's metadata by its JTI?
  - id: revokeToken
    intent: Revoke an API token
    question: How do I stop an API token from being used?
  - id: unrevokeToken
    intent: Unrevoke a previously revoked API token
    question: How do I restore a token I revoked earlier?
  phrasing_ops: 5
  slug: skedulo-token-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Tokens API from Skedulo — 1 operation(s) for tokens.
  name: Skedulo Tokens API
  phrasing_intents:
  - id: fetchAll
    intent: List all API tokens
    question: Which API tokens have been issued to my account?
  phrasing_ops: 1
  slug: skedulo-tokens-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Travel API from Skedulo — 1 operation(s) for travel.
  name: Skedulo Travel API
  phrasing_intents:
  - id: travelRoutes
    intent: Get a resource's historical travel route
    question: Where did a vehicle or person travel between two times?
  phrasing_ops: 1
  slug: skedulo-travel-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Triggered Actions API from Skedulo — 3 operation(s) for triggered actions.
  name: Skedulo Triggered Actions API
  phrasing_intents:
  - id: triggeredActionsFetch
    intent: List triggered actions
    question: Which actions are configured to trigger automatically?
  - id: triggeredActionCreate
    intent: Create a triggered action
    question: How do I run an action automatically when a record changes?
  - id: triggeredActionUpdate
    intent: Update a triggered action
    question: Can I change the action or trigger on an existing triggered action?
  - id: triggeredActionDelete
    intent: Delete a triggered action
    question: How do I remove an action that runs automatically?
  - id: triggeredActionLogs
    intent: View triggered action and webhook logs
    question: Why did a triggered action fail to run?
  phrasing_ops: 5
  slug: skedulo-triggered-actions-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Vocabularies API from Skedulo — 1 operation(s) for vocabularies.
  name: Skedulo Vocabularies API
  phrasing_intents:
  - id: fetchVocabularies
    intent: List picklist values for fields
    question: What picklist values exist for a custom object's fields?
  phrasing_ops: 1
  slug: skedulo-vocabularies-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Vocabulary API from Skedulo — 6 operation(s) for vocabulary.
  name: Skedulo Vocabulary API
  phrasing_intents:
  - id: vocabularyFetch
    intent: Get the allowed values of a picklist field
    question: What values can I pick for a picklist field on a custom object?
  - id: vocabularyCreate
    intent: Add a value to a picklist field
    question: How do I add a new allowed value to a picklist field?
  - id: vocabularyUpdate
    intent: Update a picklist value
    question: Can I change the label or default of an existing picklist item?
  - id: vocabularyDeactivate
    intent: Deactivate a picklist value
    question: How do I hide an old picklist value so it can't be selected?
  - id: upsertFieldDependency
    intent: Set up a picklist dependency
    question: How do I make the values of one picklist depend on another field?
  - id: deleteFieldDependency
    intent: Remove a picklist dependency
    question: How do I remove the controlling field relationship from a picklist?
  - id: addFieldDependencyEntry
    intent: Add a picklist dependency entry
    question: How do I add a single value-to-value dependency to a picklist?
  - id: deleteFieldDependencyEntry
    intent: Remove a picklist dependency entry
    question: How do I remove one value-to-value dependency from a picklist?
  phrasing_ops: 8
  slug: skedulo-vocabulary-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Webhooks API from Skedulo — 6 operation(s) for webhooks.
  name: Skedulo Webhooks API
  phrasing_intents:
  - id: webhooksFetch
    intent: List webhooks
    question: Which webhooks are set up in Skedulo?
  - id: webhooksCreate
    intent: Create a webhook
    question: How do I send a webhook when a booking is created?
  - id: webhooksDelete
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: webhookGraphQLSchema
    intent: Get the GraphQL schema for webhooks
    question: What fields does a GraphQL webhook return?
  - id: webhookGraphQLQuery
    intent: Introspect the GraphQL webhook schema
    question: Can I introspect the GraphQL schema used by webhooks?
  - id: webhookDeferredGraphQLSchema
    intent: Get the deferred GraphQL schema
    question: What fields does a deferred GraphQL webhook return?
  - id: webhookDeferredGraphQLQuery
    intent: Introspect the deferred GraphQL schema
    question: Can I introspect the deferred GraphQL schema?
  phrasing_ops: 7
  slug: skedulo-webhooks-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Whoami API from Skedulo — 1 operation(s) for whoami.
  name: Skedulo Whoami API
  phrasing_intents:
  - id: whoami
    intent: Get the current user's authentication info
    question: Which user is my access token authenticated as?
  phrasing_ops: 1
  slug: skedulo-whoami-api
- baseURL: https://api.skedulo.com
  baseurl_source: declared
  description: The Graph QL API from Skedulo — 2 operation(s) for graph ql.
  name: Skedulo Graph QL API
  phrasing_intents:
  - id: graphql
    intent: Run GraphQL queries and mutations
    question: How do I query Skedulo business data with a GraphQL payload?
  - id: graphqlBatch
    intent: Batch GraphQL queries and mutations
    question: Can I send many GraphQL queries or mutations in one request to save round trips?
  phrasing_ops: 2
  slug: skedulo-graph-ql-api
artifact_total: 147
asyncapis:
- description: ''
  name: Skedulo Webhooks
  slug: skedulo-webhooks
collections:
- collection_type: open
  name: Authentication Admin API
  slug: open-skedulo-admin-api
- collection_type: open
  name: Authentication Admin api-controller API
  slug: open-skedulo-api-controller-api
- collection_type: open
  name: Authentication Admin Api User API
  slug: open-skedulo-api-user-api
- collection_type: open
  name: Authentication Admin Async Job Management API
  slug: open-skedulo-async-job-management-api
- collection_type: open
  name: Authentication Admin Attachment API
  slug: open-skedulo-attachment-api
- collection_type: open
  name: Authentication Admin Attachments API
  slug: open-skedulo-attachments-api
- collection_type: open
  name: Authentication Admin Autocomplete API
  slug: open-skedulo-autocomplete-api
- collection_type: open
  name: Authentication Admin Availability API
  slug: open-skedulo-availability-api
- collection_type: open
  name: Authentication Admin Avatar API
  slug: open-skedulo-avatar-api
- collection_type: open
  name: Authentication Admin Batch API
  slug: open-skedulo-batch-api
- collection_type: open
  name: Authentication Admin Config API
  slug: open-skedulo-config-api
- collection_type: open
  name: Authentication Admin Device Notification Information and Registration API
  slug: open-skedulo-device-notification-information-and-registration-api
- collection_type: open
  name: Authentication Admin Directions API
  slug: open-skedulo-directions-api
- collection_type: open
  name: Authentication Admin DistanceMatrix API
  slug: open-skedulo-distancematrix-api
- collection_type: open
  name: Authentication Admin Features API
  slug: open-skedulo-features-api
- collection_type: open
  name: Authentication Admin Geocode API
  slug: open-skedulo-geocode-api
- collection_type: open
  name: Authentication Admin Geoservices API
  slug: open-skedulo-geoservices-api
- collection_type: open
  name: Authentication Admin Graphql API
  slug: open-skedulo-graphql-api
- collection_type: open
  name: Authentication Admin Grid API
  slug: open-skedulo-grid-api
- collection_type: open
  name: Authentication Admin ICal API
  slug: open-skedulo-ical-api
- collection_type: open
  name: Authentication Admin Internal API
  slug: open-skedulo-internal-api
- collection_type: open
  name: Authentication Admin Job Notifications and Responses API
  slug: open-skedulo-job-notifications-and-responses-api
- collection_type: open
  name: Authentication Admin Job scheduling API
  slug: open-skedulo-job-scheduling-api
- collection_type: open
  name: Authentication Admin Limits API
  slug: open-skedulo-limits-api
- collection_type: open
  name: Authentication Admin Link Resource API
  slug: open-skedulo-link-resource-api
- collection_type: open
  name: Authentication Admin Link Temp Id API
  slug: open-skedulo-link-temp-id-api
- collection_type: open
  name: Authentication Admin Location API
  slug: open-skedulo-location-api
- collection_type: open
  name: Authentication Admin Meetings API
  slug: open-skedulo-meetings-api
- collection_type: open
  name: Authentication Admin Metadata API
  slug: open-skedulo-metadata-api
- collection_type: open
  name: Authentication Admin Notification Templates API
  slug: open-skedulo-notification-templates-api
- collection_type: open
  name: Authentication Admin Offers API
  slug: open-skedulo-offers-api
- collection_type: open
  name: Authentication Admin Optimize API
  slug: open-skedulo-optimize-api
- collection_type: open
  name: Authentication Admin Org Preference API
  slug: open-skedulo-org-preference-api
- collection_type: open
  name: Authentication Admin Place API
  slug: open-skedulo-place-api
- collection_type: open
  name: Authentication Admin Policy Management API
  slug: open-skedulo-policy-management-api
- collection_type: open
  name: Authentication Admin Policy Template Management API
  slug: open-skedulo-policy-template-management-api
- collection_type: open
  name: Authentication Admin Provision API
  slug: open-skedulo-provision-api
- collection_type: open
  name: Authentication Admin Recipe API
  slug: open-skedulo-recipe-api
- collection_type: open
  name: Authentication Admin Resource allocations API
  slug: open-skedulo-resource-allocations-api
- collection_type: open
  name: Authentication Admin Rule Management API
  slug: open-skedulo-rule-management-api
- collection_type: open
  name: Authentication Admin Rule Violation Management API
  slug: open-skedulo-rule-violation-management-api
- collection_type: open
  name: Authentication Admin Rules API
  slug: open-skedulo-rules-api
- collection_type: open
  name: Authentication Admin Run API
  slug: open-skedulo-run-api
- collection_type: open
  name: Authentication Admin Salesforce API
  slug: open-skedulo-salesforce-api
- collection_type: open
  name: Authentication Admin Schedule API
  slug: open-skedulo-schedule-api
- collection_type: open
  name: Authentication Admin Schedule summaries API
  slug: open-skedulo-schedule-summaries-api
- collection_type: open
  name: Authentication Admin scheduling API
  slug: open-skedulo-scheduling-api
- collection_type: open
  name: Authentication Admin Schema API
  slug: open-skedulo-schema-api
- collection_type: open
  name: Authentication Admin SMS Messaging API
  slug: open-skedulo-sms-messaging-api
- collection_type: open
  name: Authentication Admin Solve API
  slug: open-skedulo-solve-api
- collection_type: open
  name: Authentication Admin Standalone API
  slug: open-skedulo-standalone-api
- collection_type: open
  name: Authentication Admin Standard Fields API
  slug: open-skedulo-standard-fields-api
- collection_type: open
  name: Authentication Admin Static API
  slug: open-skedulo-static-api
- collection_type: open
  name: Authentication Admin Subscriptions API
  slug: open-skedulo-subscriptions-api
- collection_type: open
  name: Authentication Admin Suggest API
  slug: open-skedulo-suggest-api
- collection_type: open
  name: Authentication Admin Template API
  slug: open-skedulo-template-api
- collection_type: open
  name: Authentication Admin Templates API
  slug: open-skedulo-templates-api
- collection_type: open
  name: Authentication Admin tenant-controller API
  slug: open-skedulo-tenant-controller-api
- collection_type: open
  name: Authentication Admin Timezone API
  slug: open-skedulo-timezone-api
- collection_type: open
  name: Authentication Admin Token API
  slug: open-skedulo-token-api
- collection_type: open
  name: Authentication Admin Tokens API
  slug: open-skedulo-tokens-api
- collection_type: open
  name: Authentication Admin Travel API
  slug: open-skedulo-travel-api
- collection_type: open
  name: Authentication Admin Triggered Actions API
  slug: open-skedulo-triggered-actions-api
- collection_type: open
  name: Authentication Admin Vocabularies API
  slug: open-skedulo-vocabularies-api
- collection_type: open
  name: Authentication Admin Vocabulary API
  slug: open-skedulo-vocabulary-api
- collection_type: open
  name: Authentication Admin Webhooks API
  slug: open-skedulo-webhooks-api
- collection_type: open
  name: Authentication Admin Whoami API
  slug: open-skedulo-whoami-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.skedulo.com/news/
- group: commercial
  href: https://artifacts.apis.io/skedulo/plans/skedulo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skedulo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/skedulo/capabilities/skedulo-capability-edges.yml
  title: Skedulo Business Capability Map
  type: CapabilityMap
  url: capabilities/skedulo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/skedulo/overlays/skedulo-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skedulo-authentication-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.skedulo.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.skedulo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.skedulo.com/developer-guides/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.skedulo.com/skedulo-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.skedulo.com/developer-guides/
- group: operate
  title: ''
  type: Support
  url: https://support.skedulo.com
- group: company
  title: ''
  type: Blog
  url: https://developerblog.skedulo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Skedulo
- group: commercial
  title: ''
  type: Pricing
  url: https://www.skedulo.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.skedulo.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skedulo.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.skedulo.com
- group: auth
  href: https://artifacts.apis.io/skedulo/authentication/skedulo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skedulo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skedulo/security/skedulo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skedulo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/skedulo/agentic-access/skedulo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skedulo-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/skedulo/packages/skedulo-packages.yml
  title: ''
  type: Packages
  url: packages/skedulo-packages.yml
- group: build
  href: https://artifacts.apis.io/skedulo/packages/skedulo-packages.yml
  title: ''
  type: SDKs
  url: packages/skedulo-packages.yml
- group: build
  href: https://artifacts.apis.io/skedulo/cli/skedulo-cli.yml
  title: ''
  type: CLI
  url: cli/skedulo-cli.yml
- group: agent
  href: https://artifacts.apis.io/skedulo/mcp/skedulo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skedulo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skedulo/llms/skedulo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skedulo-llms.txt
- group: agent
  href: https://artifacts.apis.io/skedulo/well-known/skedulo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skedulo-well-known.yml
- group: design
  href: https://artifacts.apis.io/skedulo/conformance/skedulo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skedulo-conformance.yml
- group: design
  href: https://artifacts.apis.io/skedulo/errors/skedulo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skedulo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skedulo/lifecycle/skedulo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skedulo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skedulo/conventions/skedulo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skedulo-conventions.yml
- group: operate
  href: https://artifacts.apis.io/skedulo/changelog/skedulo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skedulo-changelog.yml
- group: design
  href: https://artifacts.apis.io/skedulo/components/skedulo-components.yml
  title: ''
  type: Components
  url: components/skedulo-components.yml
- group: design
  href: https://artifacts.apis.io/skedulo/data-model/skedulo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skedulo-data-model.yml
- group: design
  href: https://artifacts.apis.io/skedulo/asyncapi/skedulo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/skedulo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/skedulo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/skedulo/privacy/skedulo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skedulo-privacy-policy.yml
created: '2026-07-17'
description: Skedulo is the Deskless Productivity Cloud, a field service and mobile workforce management platform used by enterprises to schedule, dispatch, optimize, and track deskless workers. Its developer platform exposes 21 REST services (scheduling, availability, optimization, rules, notifications, resource tracking, geoservices, files, configuration, onboarding and more) plus a full GraphQL API, webhooks and triggered actions for real-time events, a `sked` CLI, first-party SDKs and UI components, and an MCP server. Authentication is via Bearer JWT API tokens, with regional API hosts for the US, AU, UK and CA. Backed by SoftBank Vision Fund.
finops:
- has_sources: true
  method: derived
  name: Skedulo Finops
  primary_unit: ''
  service_category: ''
  slug: skedulo-finops
  template: true
image: https://developer.skedulo.com/favicons/favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 16 tools listed.
  name: Skedulo MCP Server
  slug: skedulo
modified: '2026-10-06'
name: Skedulo
nav: Providers
network: true
overview: 'Skedulo publishes 21 API contracts, indexed on the [APIs.io](https://apis.io/) network as 67 APIs, including Admin API, API Controller API, Api User API, and 64 more. Tagged areas include Company, Enterprise, Scheduling, Field Service Management, and Workforce Management.


  The Skedulo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Skedulo''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, authentication, and 28 more developer resources.'
plans:
- name: Skedulo Plans Pricing
  plan_count: 2
  slug: skedulo-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Skedulo API Rules
  rule_count: 50
  severity_counts:
    error: 27
    hint: 0
    info: 8
    warn: 15
  slug: skedulo-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.51
  coverage:
    artifact_dirs: 36
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 55.9
    developer_ergonomics: 69.2
    discoverability: 76.7
    operational_transparency: 40.5
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 1.5
      total: 67
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/skedulo/skedulo-2026-08-17T081911.png
security:
- kind: authentication
  name: Skedulo Authentication
  slug: skedulo-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Skedulo Domain Security
  slug: skedulo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Check resource availability
  slug: skedulo-check-resource-availability
  url: https://artifacts.apis.io/skedulo/skills/skedulo-check-resource-availability.md
- name: Create a recurring schedule
  slug: skedulo-create-recurring-schedule
  url: https://artifacts.apis.io/skedulo/skills/skedulo-create-recurring-schedule.md
- name: Manage API tokens
  slug: skedulo-manage-api-tokens
  url: https://artifacts.apis.io/skedulo/skills/skedulo-manage-api-tokens.md
- name: Manage webhooks
  slug: skedulo-manage-webhooks
  url: https://artifacts.apis.io/skedulo/skills/skedulo-manage-webhooks.md
- name: Run a schedule optimization
  slug: skedulo-optimize-schedule
  url: https://artifacts.apis.io/skedulo/skills/skedulo-optimize-schedule.md
slug: skedulo
tags:
- Company
- Enterprise
- Scheduling
- Field Service Management
- Workforce Management
- Deskless
- Dispatch
- Optimization
- GraphQL
- Webhook
website: https://www.skedulo.com
---
