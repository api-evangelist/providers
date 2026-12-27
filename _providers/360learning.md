---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 104
  human_in_the_loop: 0
  name: 360Learning Agentic Access
  operation_count: 164
  slug: 360learning-agentic-access
  summary_line: 164 operations · 104 acting
api_count: 5
apis:
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Authentication API from 360Learning — 3 operation(s) for authentication.
  name: 360Learning Authentication API
  phrasing_intents:
  - id: v2.authentication.GenerateTokenController_generateToken
    intent: Generate an access token for a user
    question: How do I get an OAuth access token for a user on the core platform?
  - id: v2.authentication.GeneratePluginBackendTokenController_generatePluginBackendToken
    intent: Generate a backend token for a plugin
    question: How does a plugin authenticate to the API as a backend service?
  - id: v2.authentication.GeneratePluginClientTokenController_generatePluginClientToken
    intent: Generate a client token for a plugin
    question: How does a plugin get a token after a user signs in on the core product?
  phrasing_ops: 3
  slug: 360learning-authentication-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Certificate Outlines API from 360Learning — 2 operation(s) for certificate outlines.
  name: 360Learning Certificate Outlines API
  phrasing_intents:
  - id: v2.certificateOutlines.CreateCertificateOutlineController_createCertificateOutline
    intent: Create a certificate outline
    question: How do I create a new certificate template?
  - id: v2.certificateOutlines.GetCertificateOutlinesController_getCertificateOutlines
    intent: List certificate outlines
    question: Which certificate outlines exist on my platform?
  - id: v2.certificateOutlines.DeleteCertificateOutlineController_deleteCertificateOutline
    intent: Delete a certificate outline
    question: How do I delete a certificate outline?
  - id: v2.certificateOutlines.UpdateCertificateOutlineController_updateCertificateOutline
    intent: Edit a certificate outline
    question: How do I change the wording on an existing certificate outline?
  phrasing_ops: 4
  slug: 360learning-certificate-outlines-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Classrooms API from 360Learning — 13 operation(s) for classrooms.
  name: 360Learning Classrooms API
  phrasing_intents:
  - id: v2.classrooms.CreateClassroomController_createClassroom
    intent: Create a classroom
    question: How do I create a new classroom for a group?
  - id: v2.classrooms.GetClassroomsController_getClassrooms
    intent: List classrooms
    question: Which classrooms exist on my 360Learning platform?
  - id: v2.classrooms.GetClassroomController_getClassroom
    intent: Get a classroom
    question: What are the details of one classroom?
  - id: v2.classrooms.UpdateClassroomController_updateClassroom
    intent: Edit a classroom
    question: How do I rename a classroom or change its message?
  - id: v2.classrooms.GetClassroomRegistrationsController_getClassroomRegistrations
    intent: List registrations in a classroom
    question: Who is registered in any slot of a classroom?
  - id: v2.classrooms.CreateClassroomSlotController_createClassroomSlot
    intent: Add a slot to a classroom
    question: How do I add a new session to a classroom?
  - id: v2.classrooms.GetClassroomSlotsController_getClassroomSlots
    intent: List a classroom's slots
    question: What slots are in a classroom?
  - id: v2.classrooms.DeleteClassroomSlotController_deleteClassroomSlot
    intent: Remove a slot from a classroom
    question: How do I delete a session from a classroom?
  phrasing_ops: 20
  slug: 360learning-classrooms-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Courses API from 360Learning — 9 operation(s) for courses.
  name: 360Learning Courses API
  phrasing_intents:
  - id: v2.courses.ArchiveOrUnarchiveCourseController_archiveOrUnarchiveCourse
    intent: Archive or restore a course
    question: How do I hide a course from search but keep it in existing paths?
  - id: v2.courses.CreateELearningStandardCourseController_createELearningStandardCourse
    intent: Create an eLearning standard course
    question: How do I import an SCORM, AICC or xAPI course file?
  - id: v2.courses.GenerateFromPromptController_generateFromPrompt
    intent: Generate a course from a prompt
    question: Can I generate a course from a text prompt?
  - id: v2.courses.GetAllCourseStatsController_getAllCourseStats
    intent: List course completion statistics
    question: What are the completion statistics for each course?
  - id: v2.courses.GetCourseController_getCourse
    intent: Retrieve a course
    question: How do I get the details of one course?
  - id: v2.courses.GetCourseCustomFieldValuesController_getCourseCustomFieldValues
    intent: List a course's custom field values
    question: What custom field values are set on a course?
  - id: v2.courses.UpdateCourseCustomFieldValuesController_updateCourseCustomFieldValues
    intent: Replace a course's custom field values
    question: How do I overwrite all custom field values on a course?
  - id: v2.courses.GetCoursesController_getCourses
    intent: List courses
    question: Which courses exist on my platform?
  phrasing_ops: 11
  slug: 360learning-courses-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Custom Fields API from 360Learning — 3 operation(s) for custom fields.
  name: 360Learning Custom Fields API
  phrasing_intents:
  - id: v2.customFields.CreateCustomFieldController_createCustomField
    intent: Create a custom field
    question: How do I add a new custom field to store extra user data?
  - id: v2.customFields.GetCustomFieldsController_getCustomFields
    intent: List custom fields
    question: What custom fields are defined in my 360Learning platform?
  - id: v2.customFields.DeleteCustomFieldController_deleteCustomField
    intent: Delete a custom field
    question: How do I remove a custom field I no longer use?
  - id: v2.customFields.UpdateCustomFieldController_updateCustomField
    intent: Rename a custom field
    question: Can I rename an existing custom field?
  - id: v2.customFields.GetAuthorizedValuesController_getAuthorizedValues
    intent: List authorized values of a custom field
    question: What values are allowed in a given custom field?
  - id: v2.customFields.ReplaceAuthorizedValuesController_replaceAuthorizedValues
    intent: Replace a custom field's authorized values
    question: How do I clear all values from a custom field and set new ones?
  phrasing_ops: 6
  slug: 360learning-custom-fields-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Custom Links API from 360Learning — 2 operation(s) for custom links.
  name: 360Learning Custom Links API
  phrasing_intents:
  - id: v2.customLinks.CreateCustomLinkController_createCustomLink
    intent: Create a custom link
    question: How do I add a new custom link to my company's site?
  - id: v2.customLinks.GetCustomLinksByCompanyController_getCustomLinksByCompany
    intent: List all custom links
    question: Which custom links are configured for my company?
  - id: v2.customLinks.DeleteCustomLinkController_deleteCustomLink
    intent: Delete a custom link
    question: How do I remove a custom link from my company's site?
  - id: v2.customLinks.ReplaceCustomLinkController_replaceCustomLink
    intent: Replace a custom link
    question: How do I change the name or type of an existing custom link?
  phrasing_ops: 4
  slug: 360learning-custom-links-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The External IDs API from 360Learning — 2 operation(s) for external ids.
  name: 360Learning External IDs API
  phrasing_intents:
  - id: v2.externalIds.CreateExternalIdController_createExternalId
    intent: Create an external ID mapping
    question: How do I link an external ID to a course or user in 360 Learning?
  - id: v2.externalIds.GetExternalIdsController_getExternalIds
    intent: List external ID mappings
    question: Which external ID mappings exist between my LMS and 360 Learning?
  - id: v2.externalIds.DeleteExternalIdController_deleteExternalId
    intent: Delete an external ID mapping
    question: How do I unlink an external ID mapping?
  - id: v2.externalIds.UpdateExternalIdController_updateExternalId
    intent: Replace an external ID mapping
    question: Can I change the external ID value on an existing mapping?
  phrasing_ops: 4
  slug: 360learning-external-ids-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Groups API from 360Learning — 12 operation(s) for groups.
  name: 360Learning Groups API
  phrasing_intents:
  - id: v2.bulk.groups.AddContentsToGroupsCatalogController_addContentsToGroupsCatalog
    intent: Add content to a group's catalog
    question: How do I add several content IDs to a group's catalog in one request?
  - id: v2.bulk.groups.RemoveContentsFromGroupsCatalogController_removeContentsFromGroupsCatalog
    intent: Remove content from a group's catalog
    question: How do I remove content IDs from a group's catalog?
  - id: v2.bulk.groups.AddContentsToGroupsLibraryController_addContentsToGroupsLibrary
    intent: Add content to a group's library
    question: How do I add content IDs to a group's library?
  - id: v2.bulk.groups.RemoveContentsFromGroupsLibraryController_removeContentsFromGroupsLibrary
    intent: Remove content from a group's library
    question: How do I remove content IDs from a group's library?
  - id: v2.bulk.groups.AddUsersToGroupsController_addUsersToGroups
    intent: Add users to groups
    question: How do I add several users to groups at once?
  - id: v2.bulk.groups.RemoveUsersFromGroupsController_removeUsersFromGroups
    intent: Remove users from groups
    question: How do I remove users from groups in bulk?
  - id: v2.bulk.groups.DeleteGroupsController_deleteGroups
    intent: Delete groups
    question: How do I delete several groups and their contents?
  - id: v2.groups.AddUserRoleToGroupController_addUserRoleToGroup
    intent: Add a role to a user in a group
    question: How do I give a user a role in a group?
  phrasing_ops: 19
  slug: 360learning-groups-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Integrations API from 360Learning — 5 operation(s) for integrations.
  name: 360Learning Integrations API
  phrasing_intents:
  - id: v2.bulk.integrations.ArchiveExternalCoursesController_archiveExternalCourses
    intent: Archive external courses in bulk
    question: How do I retire courses from an external platform in bulk?
  - id: v2.bulk.integrations.ImportExternalCoursesController_importExternalCourses
    intent: Upsert external courses in bulk
    question: How do I load courses from an external platform into a catalog group?
  - id: v2.bulk.integrations.ImportExternalStatisticsController_importExternalStatistics
    intent: Import external course statistics in bulk
    question: How do I import learner progress statistics from an external platform?
  - id: v2.integrations.CreateIntegrationController_createIntegration
    intent: Create an integration configuration
    question: How do I set up a new integration for an external platform?
  - id: v2.integrations.GetIntegrationsController_getIntegrations
    intent: List integration configurations
    question: Which integrations are configured for my external platforms?
  - id: v2.integrations.DeleteIntegrationController_deleteIntegration
    intent: Delete an integration configuration
    question: How do I remove an integration and archive its content?
  - id: v2.integrations.EditIntegrationController_editIntegration
    intent: Edit an integration configuration
    question: How do I change the default completion or progress of an integration?
  - id: v2.integrations.GetExternalCourseController_getExternalCourse
    intent: Get an external course
    question: How do I look up one external course by its external ID?
  phrasing_ops: 8
  slug: 360learning-integrations-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Learning Needs API from 360Learning — 1 operation(s) for learning needs.
  name: 360Learning Learning Needs API
  phrasing_intents:
  - id: v2.learningNeeds.GetLearningNeedsController_getLearningNeeds
    intent: List learning needs
    question: What learning needs exist in our platform?
  phrasing_ops: 1
  slug: 360learning-learning-needs-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Operations API from 360Learning — 3 operation(s) for operations.
  name: 360Learning Operations API
  phrasing_intents:
  - id: v2.bulk.operations.GetBulkOperationController_getBulkOperation
    intent: Get a bulk operation
    question: How do I check the status of a bulk operation?
  - id: v2.bulk.operations.GetBulkOperationResultsController_getBulkOperationResults
    intent: Get the results of a bulk operation
    question: Where do I download the results of a bulk operation?
  - id: v2.bulk.operations.GetBulkOperationsController_getBulkOperations
    intent: List bulk operations
    question: Which bulk operations have I run recently?
  phrasing_ops: 3
  slug: 360learning-operations-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Paths API from 360Learning — 18 operation(s) for paths.
  name: 360Learning Paths API
  phrasing_intents:
  - id: v2.paths.GetAllPathSessionsController_getAllPathSessions
    intent: List all path sessions
    question: Which path sessions have been created or modified recently?
  - id: v2.paths.GetPathStatsController_getPathStats
    intent: List user statistics for all paths
    question: How many users have completed each path?
  - id: v2.paths.AddTokensController_addTokens
    intent: Add tokens to a path group
    question: How do I give a group more tokens for a path?
  - id: v2.paths.ArchiveOrUnarchivePathController_archiveOrUnarchivePath
    intent: Archive or restore a path
    question: How do I archive a path so it's no longer visible?
  - id: v2.paths.CreatePathController_createPath
    intent: Create a path
    question: How do I create a new learning path?
  - id: v2.paths.GetPathsController_getPaths
    intent: List all paths
    question: What paths exist in my platform?
  - id: v2.paths.CreatePathSessionController_createPathSession
    intent: Create a path session
    question: How do I schedule a new session of a path?
  - id: v2.paths.GetPathSessionsController_getPathSessions
    intent: List sessions in a path
    question: What sessions are scheduled in a given path?
  phrasing_ops: 27
  slug: 360learning-paths-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Projects API from 360Learning — 1 operation(s) for projects.
  name: 360Learning Projects API
  phrasing_intents:
  - id: v2.projects.GetProjectsController_getProjects
    intent: List live projects
    question: Which live projects exist on my 360Learning platform?
  phrasing_ops: 1
  slug: 360learning-projects-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Skills API from 360Learning — 9 operation(s) for skills.
  name: 360Learning Skills API
  phrasing_intents:
  - id: v2.bulk.skills.AddSkillReviewsController_addSkillReviews
    intent: Add bulk skill reviews
    question: How do I add skill reviews for several users at once?
  - id: v2.bulk.skills.DeleteJobsController_deleteJobs
    intent: Delete bulk jobs
    question: How do I remove several jobs at once?
  - id: v2.bulk.skills.UpsertJobsController_upsertJobs
    intent: Upsert bulk jobs
    question: How do I add or replace many jobs in one request?
  - id: v2.bulk.skills.DeleteLibrariesController_deleteLibraries
    intent: Delete bulk libraries
    question: How do I remove several libraries at once?
  - id: v2.bulk.skills.UpsertLibrariesController_upsertLibraries
    intent: Upsert bulk libraries
    question: How do I add or replace many libraries at once?
  - id: v2.bulk.skills.DeleteSkillsController_deleteSkills
    intent: Delete bulk skills
    question: How do I remove several skills at once?
  - id: v2.bulk.skills.UpsertSkillsController_upsertSkills
    intent: Upsert bulk skills
    question: How do I add or replace many skills at once?
  - id: v2.bulk.skills.ReplaceJobsSkillsController_replaceJobsSkills
    intent: Replace a job's skills
    question: How do I replace all skills on a job at once?
  phrasing_ops: 12
  slug: 360learning-skills-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Subscriptions API from 360Learning — 8 operation(s) for subscriptions.
  name: 360Learning Subscriptions API
  phrasing_intents:
  - id: v2.bulk.subscriptions.CreateSubscriptionEventsController_createSubscriptionEvents
    intent: Create many email subscription events in bulk
    question: How do I subscribe a batch of users to email notifications in one request?
  - id: v2.webhook.subscriptions.CreateSubscriptionController_createSubscription
    intent: Create a webhook subscription
    question: How do I get webhook notifications sent to my endpoint when events happen?
  - id: v2.webhook.subscriptions.GetSubscriptionsController_getSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions exist on my platform?
  - id: v2.webhook.subscriptions.DeleteSubscriptionController_deleteSubscription
    intent: Delete a webhook subscription
    question: How do I stop webhook notifications going to an endpoint?
  - id: v2.webhook.subscriptions.GetSubscriptionController_getSubscription
    intent: Get a webhook subscription
    question: What URL and status does a particular webhook subscription have?
  - id: v2.webhook.subscriptions.UpdateSubscriptionController_updateSubscription
    intent: Edit a webhook subscription
    question: Can I change the URL of an existing webhook subscription?
  - id: v2.webhook.subscriptions.GetEventsController_getEvents
    intent: List events for a webhook subscription
    question: Which webhooks failed to deliver for a webhook subscription?
  - id: v2.webhook.subscriptions.GetSigningSecretController_getSigningSecret
    intent: Get a webhook subscription's signing secret
    question: Where do I find the signing secret for a webhook subscription?
  phrasing_ops: 11
  slug: 360learning-subscriptions-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Tags API from 360Learning — 2 operation(s) for tags.
  name: 360Learning Tags API
  phrasing_intents:
  - id: v2.tags.CreateTagController_createTag
    intent: Create a tag
    question: How do I create a new tag?
  - id: v2.tags.GetTagsController_getTags
    intent: List all tags
    question: What tags exist in my 360Learning platform?
  - id: v2.tags.DeleteTagController_deleteTag
    intent: Delete a tag
    question: How do I delete a tag?
  - id: v2.tags.GetTagController_getTag
    intent: Retrieve a tag
    question: How do I look up one tag by ID?
  - id: v2.tags.UpdateTagController_updateTag
    intent: Replace a tag
    question: How do I rename an existing tag?
  phrasing_ops: 5
  slug: 360learning-tags-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Users API from 360Learning — 17 operation(s) for users.
  name: 360Learning Users API
  phrasing_intents:
  - id: v2.users.ActivateUserController_activateUser
    intent: Activate a deactivated user
    question: How do I reactivate a user who was deactivated?
  - id: v2.users.AddManagerController_addManager
    intent: Add a manager to a user
    question: How do I make someone a manager of a user?
  - id: v2.users.DeleteManagerController_deleteManager
    intent: Remove a manager from a user
    question: How do I take a manager off a user?
  - id: v2.users.CreateCustomUserLinkController_createCustomUserLink
    intent: Add a custom link to a user
    question: How do I add a custom link to a user's profile?
  - id: v2.users.GetCustomUserLinksController_getCustomUserLinks
    intent: List a user's custom links
    question: What custom links are set up for a user?
  - id: v2.users.CreateUserController_createUser
    intent: Invite a new user
    question: How do I invite a new user to the platform?
  - id: v2.users.GetUsersController_getUsers
    intent: List users
    question: Who are all the users in my platform?
  - id: v2.users.CreateUserCertificateController_createUserCertificate
    intent: Import a certificate for a user
    question: How do I import a certificate into a user's profile?
  phrasing_ops: 25
  slug: 360learning-users-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Bulk API from 360Learning — 0 operation(s) for bulk.
  name: 360Learning Bulk API
  slug: 360learning-bulk-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Course API from 360Learning — 0 operation(s) for course.
  name: 360Learning Course API
  slug: 360learning-course-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Group API from 360Learning — 0 operation(s) for group.
  name: 360Learning Group API
  slug: 360learning-group-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The Path API from 360Learning — 0 operation(s) for path.
  name: 360Learning Path API
  slug: 360learning-path-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The User API from 360Learning — 0 operation(s) for user.
  name: 360Learning User API
  slug: 360learning-user-api
- baseURL: https://app.360learning.com/api/v2
  baseurl_source: declared
  description: The x API API from 360Learning — 0 operation(s) for x api.
  name: 360Learning x API
  slug: 360learning-x-api-api
artifact_total: 54
asyncapis:
- description: ''
  name: 360Learning Webhooks
  slug: 360learning-webhooks
collections:
- collection_type: open
  name: Bulk Authentication API
  slug: open-360learning-authentication-api
- collection_type: open
  name: Bulk Authentication Certificate Outlines API
  slug: open-360learning-certificate-outlines-api
- collection_type: open
  name: Bulk Authentication Classrooms API
  slug: open-360learning-classrooms-api
- collection_type: open
  name: Bulk Authentication Courses API
  slug: open-360learning-courses-api
- collection_type: open
  name: Bulk Authentication Custom Fields API
  slug: open-360learning-custom-fields-api
- collection_type: open
  name: Bulk Authentication Custom Links API
  slug: open-360learning-custom-links-api
- collection_type: open
  name: Bulk Authentication External IDs API
  slug: open-360learning-external-ids-api
- collection_type: open
  name: Bulk Authentication Groups API
  slug: open-360learning-groups-api
- collection_type: open
  name: Bulk Authentication Integrations API
  slug: open-360learning-integrations-api
- collection_type: open
  name: Bulk Authentication Learning Needs API
  slug: open-360learning-learning-needs-api
- collection_type: open
  name: Bulk Authentication Operations API
  slug: open-360learning-operations-api
- collection_type: open
  name: Bulk Authentication Paths API
  slug: open-360learning-paths-api
- collection_type: open
  name: Bulk Authentication Projects API
  slug: open-360learning-projects-api
- collection_type: open
  name: Bulk Authentication Skills API
  slug: open-360learning-skills-api
- collection_type: open
  name: Bulk Authentication Subscriptions API
  slug: open-360learning-subscriptions-api
- collection_type: open
  name: Bulk Authentication Tags API
  slug: open-360learning-tags-api
- collection_type: open
  name: Bulk Authentication Users API
  slug: open-360learning-users-api
common:
- group: operate
  href: https://artifacts.apis.io/360learning/rate-limits/360learning-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/360learning-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/360learning/plans/360learning-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/360learning-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/360learning/capabilities/360learning-capability-edges.yml
  title: 360Learning Business Capability Map
  type: CapabilityMap
  url: capabilities/360learning-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/360learning/overlays/360learning-bulk-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/360learning-bulk-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://360learning.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://360learning.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://360learning.readme.io/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://360learning.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://360learning.readme.io/docs/get-started
- group: operate
  title: ''
  type: Support
  url: https://support.360learning.com/
- group: company
  title: ''
  type: Blog
  url: https://360learning.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.360learning.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://360learning.readme.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://360learning.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.360learning.com/
- group: start
  title: ''
  type: Login
  url: https://app.360learning.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://360learning.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://360learning.com/privacy-policy/
- group: operate
  title: ''
  type: Deprecation
  url: https://api.360learning.com/
- group: auth
  href: https://artifacts.apis.io/360learning/authentication/360learning-authentication.yml
  title: ''
  type: Authentication
  url: authentication/360learning-authentication.yml
- group: auth
  href: https://artifacts.apis.io/360learning/scopes/360learning-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/360learning-scopes.yml
- group: design
  href: https://artifacts.apis.io/360learning/conventions/360learning-conventions.yml
  title: ''
  type: Conventions
  url: conventions/360learning-conventions.yml
- group: design
  href: https://artifacts.apis.io/360learning/errors/360learning-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/360learning-problem-types.yml
- group: design
  href: https://artifacts.apis.io/360learning/lifecycle/360learning-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/360learning-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/360learning/changelog/360learning-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/360learning-changelog.yml
- group: design
  href: https://artifacts.apis.io/360learning/asyncapi/360learning-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/360learning-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/360learning/mcp/360learning-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/360learning-mcp.yml
- group: agent
  href: https://artifacts.apis.io/360learning/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/360learning/conformance/360learning-conformance.yml
  title: ''
  type: Conformance
  url: conformance/360learning-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://360learning.com/privacy-and-security/
- group: auth
  href: https://artifacts.apis.io/360learning/security/360learning-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/360learning-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/360learning/security/360learning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/360learning-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/360learning/agentic-access/360learning-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/360learning-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/360learning/data-model/360learning-data-model.yml
  title: ''
  type: DataModel
  url: data-model/360learning-data-model.yml
- group: build
  href: https://artifacts.apis.io/360learning/packages/360learning-packages.yml
  title: ''
  type: Packages
  url: packages/360learning-packages.yml
- group: agent
  href: https://artifacts.apis.io/360learning/llms/360learning-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/360learning-llms.txt
- group: operate
  href: https://artifacts.apis.io/360learning/deprecation/360learning-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/360learning-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/360learning/compliance/360learning-compliance.yml
  title: ''
  type: Attestations
  url: compliance/360learning-compliance.yml
created: '2026-07-17'
description: '360Learning is a collaborative learning platform (LMS) that blends top-down and peer-to-peer "Collaborative Learning" to help enterprises upskill and train employees, customers, and partners at scale. Its REST API v2 lets developers automate the platform: provision and activate users, organize them into groups, build and assign courses and learning paths, schedule instructor-led classrooms with slots and attendance, manage a skills taxonomy and certificates, run bulk operations, and subscribe to near-real-time webhook events. API v2 uses OAuth 2.0 client-credentials auth with a two-tier (company/credential) scope system, cursor pagination via the Link header, and is hosted in EU and US regions.'
finops:
- has_sources: true
  method: derived
  name: 360Learning Finops
  primary_unit: user
  service_category: ''
  slug: 360learning-finops
  template: false
image: https://files.readme.io/d2f83e1cf705d24a2d47d5d49cca3ae5b2a36f208b27a4ce4906eeafe46551ec-small-LogoMain.png
layout: provider
modified: '2026-07-17'
name: 360Learning
nav: Providers
network: true
overview: '360Learning publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Authentication API, Certificate Outlines API, Classrooms API, and 20 more. Tagged areas include Company, EdTech, LMS, E-Learning, and Training.


  The 360Learning catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  360Learning''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, pricing, and 31 more developer resources.'
plans:
- name: 360Learning Plans Pricing
  plan_count: 3
  slug: 360learning-plans-pricing
- name: 360Learning Price Estimates
  plan_count: 0
  slug: 360learning-price-estimates
random_paper: 1
rate_limits:
- limit_count: 5
  name: 360Learning Rate Limits
  slug: 360learning-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: 360Learning API Rules
  rule_count: 62
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 12
  slug: 360learning-rules
scopes:
- name: 360Learning Scopes
  scope_count: 45
  slug: 360learning-scopes
  summary_line: 45 scopes
score:
  band: exemplar
  composite: 69.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 18.4
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 61.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.37
  coverage:
    artifact_dirs: 36
    catalog_earned: 71.5
    catalog_earned_first_party: 24.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 61.7
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 69.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/360learning/360learning-2026-07-25T181148.png
security:
- kind: authentication
  name: 360Learning Authentication
  slug: 360learning-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: 360Learning Domain Security
  slug: 360learning-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: 360Learning Trust Center
  slug: 360learning-trust-center
  summary_line: SOC 2 Type II, ISO 27001, ISO 27018, GDPR, UK GDPR, CSA STAR
skill_count: 3
skills:
- name: Provision a learner and add them to a group
  slug: 360learning-provision-learner
  url: https://artifacts.apis.io/360learning/skills/360learning-provision-learner.md
- name: Schedule a classroom and register learners
  slug: 360learning-schedule-classroom
  url: https://artifacts.apis.io/360learning/skills/360learning-schedule-classroom.md
- name: Subscribe to platform events via webhooks
  slug: 360learning-subscribe-webhooks
  url: https://artifacts.apis.io/360learning/skills/360learning-subscribe-webhooks.md
slug: 360learning
tags:
- Company
- EdTech
- LMS
- E-Learning
- Training
- Collaborative Learning
- Human Resources
- Skills
website: https://360learning.com/
---
