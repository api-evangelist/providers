---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: GOOD Grants Agentic Access
  operation_count: 103
  slug: good-grants-agentic-access
  summary_line: 103 operations · 58 acting
api_count: 1
apis:
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: 'Use this operation to retrieve information about your organisation account. The account resource provides metadata about the tenant associated with your API key. Note: Account information is read-only'
  name: GOOD Grants Account API
  phrasing_intents:
  - id: GetAccountV23
    intent: Get the account behind my API key
    question: Which account is my API key authenticated against?
  phrasing_ops: 1
  slug: good-grants-account-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage individual review and evaluation activities. Action tasks represent specific actions that reviewers or administrators need to complete during the evaluation process. Tas
  name: GOOD Grants Action tasks API
  phrasing_intents:
  - id: PostReviewTaskV23
    intent: Create a review action task
    question: How do I create an action task to review an application?
  - id: GetReviewTaskCollectionV23
    intent: List review action tasks
    question: Which review tasks are due on a given date?
  - id: GetReviewTaskV23
    intent: Get a review action task
    question: What does a single review action task contain?
  - id: DeleteReviewTaskV23
    intent: Delete a review action task
    question: Can I delete a review task I assigned by mistake?
  phrasing_ops: 4
  slug: good-grants-action-tasks-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage individual payments made against grant allocations. Allocation payments represent installments or disbursements of awarded funds. Payments track scheduling, status (pend
  name: GOOD Grants Allocation payments API
  phrasing_intents:
  - id: GetAllocationPaymentCollectionV23
    intent: List allocation payments
    question: Which payments have been made to a grant allocation?
  - id: PostAllocationPaymentV23
    intent: Pay a grant allocation
    question: How do I pay a grant allocation from its fund balance?
  - id: GetAllocationPaymentV23
    intent: Get an allocation payment
    question: What amount and status does one allocation payment have?
  - id: PutAllocationPaymentV23
    intent: Update an allocation payment
    question: Can I change the due date of a grant payment?
  - id: DeleteAllocationPaymentV23
    intent: Delete an allocation payment
    question: Can I delete a grant payment I recorded by mistake?
  - id: PostAllocationPaymentCommentV23
    intent: Comment on an allocation payment
    question: How do I add a note to a grant payment?
  phrasing_ops: 6
  slug: good-grants-allocation-payments-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage grant allocations awarded to applications. An allocation represents the award of funds from a budget (fund) to an application or applicant. Allocations track the total g
  name: GOOD Grants Allocations API
  phrasing_intents:
  - id: GetAllocationCollectionV23
    intent: List fund allocations
    question: Which fund allocations have been made to applicants?
  - id: PostAllocationV23
    intent: Allocate funds to an application
    question: How do I give a grant to an applicant?
  - id: GetAllocationV23
    intent: Get one allocation
    question: What amount was allocated to a specific application?
  - id: PutAllocationV23
    intent: Update an allocation
    question: Can I change the amount of an allocation?
  - id: DeleteAllocationV23
    intent: Delete an allocation
    question: How do I remove a grant allocation?
  phrasing_ops: 5
  slug: good-grants-allocations-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage grant applications submitted to your funding programs. Applications are the core entity that flows through the entire lifecycle from submission to review to grant award.
  name: GOOD Grants Applications API
  phrasing_intents:
  - id: GetEntryCollectionV23
    intent: List grant applications
    question: Which grant applications were submitted by a particular applicant?
  - id: PostEntryV23
    intent: Submit a grant application
    question: How do I submit a new grant application for an applicant?
  - id: GetEntryV23
    intent: Get a grant application
    question: What fields are filled out on a specific grant application?
  - id: PutEntryV23
    intent: Update a grant application
    question: How do I change the status of an existing grant application?
  - id: DeleteEntryV23
    intent: Delete a grant application
    question: How do I remove a grant application I no longer need?
  - id: PutEntryTagV23
    intent: Tag a grant application
    question: How do I tag a grant application so I can find it later?
  - id: DeleteEntryTagV23
    intent: Remove tags from a grant application
    question: How do I untag an application so it stops showing up in a tag filter?
  - id: PostEntryUploadV23
    intent: Upload a file to an application
    question: How do I attach a supporting document to a grant application?
  phrasing_ops: 8
  slug: good-grants-applications-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: 'Use these operations to perform granular updates on applications without replacing the entire resource. These endpoints enable real-time updates to specific application properties such as: title, cate'
  name: GOOD Grants Applications (realtime) API
  phrasing_intents:
  - id: PutEntryUpdateCategoryV23
    intent: Change an application's category
    question: How do I reclassify an application into a different category?
  - id: PutEntryUpdateChapterV23
    intent: Change an application's chapter
    question: How do I move an application to a different chapter?
  - id: PutEntryUpdateFieldV23
    intent: Update a field on an application
    question: How do I change a field value on an application?
  - id: PutEntryUpdateTitleV23
    intent: Rename an application
    question: How do I rename an application?
  - id: PutAttachmentUpdateFieldV23
    intent: Update a field on an attachment
    question: How do I edit a field on an uploaded attachment?
  - id: PutContributorUpdateFieldV23
    intent: Update a field on a contributor
    question: How do I edit a field on a contributor?
  phrasing_ops: 6
  slug: good-grants-applications-realtime-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage review assignments for evaluating grant applications. Assignments connect reviewers (or roles) with applications and scoring rubrics to facilitate the evaluation process
  name: GOOD Grants Assignments API
  phrasing_intents:
  - id: GetAssignmentCollectionV23
    intent: List scoring assignments
    question: Which reviewers are assigned to score a particular application?
  - id: PostAssignmentV23
    intent: Assign reviewers to application scoring
    question: How do I assign reviewers to score a set of applications?
  - id: GetAssignmentV23
    intent: Get a scoring assignment
    question: What reviewers and rounds are in a specific assignment?
  - id: DeleteAssignmentV23
    intent: Delete a scoring assignment
    question: How do I remove an assignment I created by mistake?
  - id: PutEntryRecuseV23
    intent: Recuse a reviewer from an application
    question: How do I recuse a reviewer from scoring an application?
  - id: PutEntryUnrecuseV23
    intent: Unrecuse a reviewer from an application
    question: How do I undo a reviewer recusal?
  phrasing_ops: 6
  slug: good-grants-assignments-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage files uploaded to applications through attachment tabs. Attachments are distinct from field-based file uploads and allow for supplementary materials such as letters of s
  name: GOOD Grants Attachments API
  phrasing_intents:
  - id: GetAttachmentCollectionV23
    intent: List attachments
    question: Which files have been attached to a grant application?
  - id: GetAttachmentV23
    intent: Get an attachment
    question: How do I fetch one attached file by its token?
  - id: PutAttachmentV23
    intent: Update an attachment
    question: Can I change the order or tab of an existing attachment?
  - id: DeleteAttachmentV23
    intent: Delete an attachment
    question: How do I remove an attachment from a grant application?
  - id: PostEntryAttachmentV23
    intent: Upload a file to an application tab
    question: How do I upload a file to a grant application tab?
  phrasing_ops: 5
  slug: good-grants-attachments-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage funding categories or program areas. Categories organise applications into logical groups and can be hierarchical with parent-child relationships. Each category can have
  name: GOOD Grants Categories API
  phrasing_intents:
  - id: GetCategoryCollectionV23
    intent: List funding categories
    question: Which funding categories are available for a given chapter?
  - id: PostCategoryV23
    intent: Create a funding category
    question: How do I create a new category for a funding cycle?
  - id: GetCategoryV23
    intent: Get a category by slug
    question: What chapters and divisions are in a category?
  - id: PutCategoryV23
    intent: Update a category
    question: Can I change which chapters a category includes?
  - id: DeleteCategoryV23
    intent: Delete a category
    question: Can I delete a category slug I no longer use?
  - id: PostCategoryUploadV23
    intent: Upload a file to a category
    question: How do I upload a logo for a category?
  phrasing_ops: 6
  slug: good-grants-categories-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage geographic or organisational divisions within your grant programs. Chapters enable you to run regional funding programs, manage local grants, or organise by funding prio
  name: GOOD Grants Chapters API
  phrasing_intents:
  - id: GetChapterCollectionV23
    intent: List chapters
    question: Which chapters are set up for a given season?
  - id: PostChapterV23
    intent: Create a chapter
    question: How do I create a chapter for a season?
  - id: GetChapterV23
    intent: Get a chapter
    question: What are the details of one chapter?
  - id: PutChapterV23
    intent: Update a chapter
    question: How do I change a chapter's status?
  - id: DeleteChapterV23
    intent: Delete a chapter
    question: How do I delete a chapter?
  - id: PostChapterUploadV23
    intent: Upload a file to a chapter
    question: How do I upload an image file to a chapter?
  phrasing_ops: 6
  slug: good-grants-chapters-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage additional people associated with applications beyond the primary applicant. Contributors represent project team members, fiscal sponsors, or partners on a grant proposa
  name: GOOD Grants Contributors API
  phrasing_intents:
  - id: GetContributorCollectionV23
    intent: List contributors
    question: Which contributors have been submitted to a particular application?
  - id: PostContributorV23
    intent: Create a contributor
    question: How do I add a new contributor to a tab in an application?
  - id: GetContributorV23
    intent: Get a contributor
    question: What are the details of one contributor?
  - id: PutContributorV23
    intent: Update a contributor
    question: How do I update a contributor's fields?
  - id: DeleteContributorV23
    intent: Delete a contributor
    question: How do I remove a contributor?
  phrasing_ops: 5
  slug: good-grants-contributors-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to generate and retrieve PDF documents and data exports. Documents can be created based on application data, grantee data, compliance reports, or other program information. Docume
  name: GOOD Grants Documents API
  phrasing_intents:
  - id: GetDocumentCollectionV23
    intent: List generated documents
    question: Which documents have been generated for an applicant?
  - id: PostDocumentV23
    intent: Generate a document from a template
    question: How do I generate a signed application form from a template?
  - id: GetDocumentV23
    intent: Get a generated document
    question: Can I fetch a generated document by its slug?
  - id: DeleteDocumentV23
    intent: Delete a generated document
    question: How do I delete a generated document?
  phrasing_ops: 4
  slug: good-grants-documents-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage custom form fields used to collect data throughout your grant programs. Fields can be attached to applications, users, contributors, attachments, and other resources. Su
  name: GOOD Grants Fields API
  phrasing_intents:
  - id: GetFieldCollectionV23
    intent: List application form fields
    question: What fields are on a particular form in a funding cycle?
  - id: PostFieldV23
    intent: Create a form field
    question: How do I add a new field to an application form?
  - id: GetFieldV23
    intent: Get a form field
    question: What are the settings of one field on a form?
  - id: PutFieldV23
    intent: Update a form field
    question: How do I make an existing field required or searchable?
  - id: DeleteFieldV23
    intent: Move a form field to the trash
    question: How do I remove a form field without deleting it permanently?
  phrasing_ops: 5
  slug: good-grants-fields-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to retrieve information about uploaded files. Files provide metadata and download links for documents uploaded throughout the system. Access files using their secure token identif
  name: GOOD Grants Files API
  phrasing_intents:
  - id: GetFileV23
    intent: Get a file's information by token
    question: How do I look up a file when I only have its token?
  phrasing_ops: 1
  slug: good-grants-files-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to retrieve application form structures and configurations. Forms define the data collection structure for grant applications within categories. Each form contains custom fields o
  name: GOOD Grants Forms API
  phrasing_intents:
  - id: GetFormCollectionV23
    intent: List forms
    question: Which application forms are available for a funding season?
  - id: GetFormV23
    intent: Get a form
    question: How do I fetch one form by its slug?
  phrasing_ops: 2
  slug: good-grants-forms-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage budget sources for allocations and grants. Funds represent pools of money available for distribution, such as "Innovation Fund 2026" or "Community Development Budget". E
  name: GOOD Grants Funds API
  phrasing_intents:
  - id: GetFundCollectionV23
    intent: List grant funds
    question: Which grant funds are available to manage?
  - id: PostFundV23
    intent: Create a grant fund
    question: How do I set up a new grant fund with a budget and currency?
  - id: GetFundV23
    intent: Get a grant fund
    question: What is the budget and status of one grant fund?
  - id: PutFundV23
    intent: Update a grant fund
    question: How do I change the budget of an existing grant fund?
  - id: DeleteFundV23
    intent: Delete a grant fund
    question: How do I delete a grant fund I no longer offer?
  phrasing_ops: 5
  slug: good-grants-funds-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage grant reports and post-award compliance documentation. Grant reports track progress reporting requirements and outcomes for awarded grants. Reports capture applicant inf
  name: GOOD Grants Grant reports API
  slug: good-grants-grant-reports-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to retrieve custom grant lifecycle statuses. Grant statuses provide additional status tracking beyond standard application review statuses. These are used to track stages like "El
  name: GOOD Grants Grant statuses API
  phrasing_intents:
  - id: GetGrantStatusCollectionV23
    intent: List grant statuses
    question: What statuses can a grant go through in a funding cycle?
  - id: GetGrantStatusV23
    intent: Get a grant status by slug
    question: How do I look up one grant status by its slug?
  phrasing_ops: 2
  slug: good-grants-grant-statuses-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to retrieve ranking results and scores for applications. The leaderboard shows how applications rank based on score sets, with support for filtering by category, chapter, and tags
  name: GOOD Grants Leaderboard API
  phrasing_intents:
  - id: GetLeaderboardCollectionV23
    intent: List leaderboard results
    question: How do I see the ranked results for a score set?
  phrasing_ops: 1
  slug: good-grants-leaderboard-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to retrieve round information for your grant programs. Rounds represent phases within a funding cycle, such as application rounds, review rounds, or decision rounds. Each round ha
  name: GOOD Grants Rounds API
  phrasing_intents:
  - id: GetRoundCollectionV23
    intent: List grant rounds
    question: Which grant rounds are open for applications?
  - id: GetRoundV23
    intent: Get a grant round
    question: What are the details of one grant round?
  phrasing_ops: 2
  slug: good-grants-rounds-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to retrieve scoring rubrics and evaluation criteria. Score sets define the questions, scoring scales, and calculation methods used to evaluate grant applications. Score sets can o
  name: GOOD Grants Score sets API
  phrasing_intents:
  - id: GetScoreSetCollectionV23
    intent: List scoring sets
    question: Which scoring sets exist for a form or season?
  - id: GetScoreSetV23
    intent: Get a scoring set
    question: How do I look up one scoring set by slug?
  phrasing_ops: 2
  slug: good-grants-score-sets-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to retrieve information about funding cycles (seasons). A season represents a time-bound grant program instance, such as "2026 Community Grants" or "Q1 2026 Innovation Fund". Seas
  name: GOOD Grants Seasons API
  phrasing_intents:
  - id: GetSeasonCollectionV23
    intent: List grant funding cycles
    question: What grant seasons are available?
  - id: GetSeasonV23
    intent: Get a grant season
    question: What are the details of one grant season?
  phrasing_ops: 2
  slug: good-grants-seasons-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage the tabs that divide a form into sections. Each tab groups what the form collects at that point, such as the application details, custom fields, attachments, contributor
  name: GOOD Grants Tabs API
  phrasing_intents:
  - id: GetTabCollectionV23
    intent: List tabs on forms
    question: Which tabs are on the forms in the active season?
  - id: PostTabV23
    intent: Create a tab on a form
    question: How do I add an attachments tab to a form?
  - id: GetTabV23
    intent: Get a tab by slug
    question: What settings does a particular tab have?
  - id: PutTabV23
    intent: Update a tab
    question: How do I move a tab to a different position in a form?
  - id: DeleteTabV23
    intent: Delete a tab
    question: How do I remove a tab from a form?
  phrasing_ops: 5
  slug: good-grants-tabs-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: 'Use these operations to retrieve tax configurations for financial transactions. Tax settings define how taxes are calculated and applied to orders and payments. Note: Tax configurations are read-only '
  name: GOOD Grants Taxes API
  phrasing_intents:
  - id: GetTaxCollectionV23
    intent: List tax records
    question: Which taxes have been collected?
  phrasing_ops: 1
  slug: good-grants-taxes-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: Use these operations to manage user accounts in your grant-making organisation. Users represent people who interact with your programs, including applicants, reviewers, administrators, and other roles
  name: GOOD Grants Users API
  phrasing_intents:
  - id: GetUserCollectionV23
    intent: List users
    question: Which users are active in a particular season?
  - id: PostUserV23
    intent: Create a user
    question: How do I create a new user with an email and password?
  - id: GetUserV23
    intent: Get a user
    question: How do I look up a user by email or slug?
  - id: PutUserV23
    intent: Update a user
    question: How do I change a user's email address?
  - id: DeleteUserV23
    intent: Delete a user
    question: How do I delete a user account?
  - id: GetUserAuthTokenV23
    intent: Get a user's SSO auth token
    question: How do I get a single sign-on token for a user?
  - id: PostUserRestoreV23
    intent: Restore a deleted user
    question: How do I bring back a user I deleted?
  - id: PostUserUploadV23
    intent: Upload a file to a user field
    question: How do I upload a file to a user's profile field?
  phrasing_ops: 8
  slug: good-grants-users-api
- baseURL: https://api.us.cr4ce.com
  baseurl_source: declared
  description: 'Use these operations to manage webhook subscriptions for real-time event notifications. Webhooks notify your external systems when events occur in Good Grants, such as application submissions, status '
  name: GOOD Grants Webhooks API
  phrasing_intents:
  - id: GetWebhookCollectionV23
    intent: List webhooks
    question: Which webhooks are configured to receive application events?
  - id: PostWebhookV23
    intent: Create a webhook
    question: How do I get my server notified when an application is submitted?
  - id: GetWebhookV23
    intent: Get a webhook
    question: What events and URL does a particular webhook use?
  - id: PutWebhookV23
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: DeleteWebhookV23
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 5
  slug: good-grants-webhooks-api
artifact_total: 83
asyncapis:
- description: ''
  name: Good Grants Webhooks
  slug: good-grants-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/good-grants/rate-limits/good-grants-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/good-grants-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/good-grants/well-known/good-grants-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/good-grants-status-security.txt
- group: other
  href: https://artifacts.apis.io/good-grants/capabilities/good-grants-capability-edges.yml
  title: GOOD Grants Business Capability Map
  type: CapabilityMap
  url: capabilities/good-grants-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/good-grants/agentic-access/good-grants-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/good-grants-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/good-grants/plans/good-grants-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/good-grants-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/good-grants/rules/good-grants-rules.yml
  title: ''
  type: Spectral
  url: rules/good-grants-rules.yml
- group: design
  href: https://artifacts.apis.io/good-grants/json-ld/good-grants-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/good-grants-context.jsonld
- group: design
  href: https://artifacts.apis.io/good-grants/vocabulary/good-grants-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/good-grants-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/good-grants/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/good-grants/asyncapi/good-grants-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/good-grants-webhooks.yml
- group: design
  href: https://artifacts.apis.io/good-grants/data-model/good-grants-data-model.yml
  title: ''
  type: DataModel
  url: data-model/good-grants-data-model.yml
- group: operate
  href: https://artifacts.apis.io/good-grants/changelog/good-grants-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/good-grants-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://goodgrants.com/features/security/
- group: auth
  href: https://artifacts.apis.io/good-grants/authentication/good-grants-authentication.yml
  title: ''
  type: Authentication
  url: authentication/good-grants-authentication.yml
- group: design
  href: https://artifacts.apis.io/good-grants/errors/good-grants-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/good-grants-problem-types.yml
- group: design
  href: https://artifacts.apis.io/good-grants/conformance/good-grants-conformance.yml
  title: ''
  type: Conformance
  url: conformance/good-grants-conformance.yml
- group: agent
  href: https://artifacts.apis.io/good-grants/llms/good-grants-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/good-grants-llms.txt
- group: other
  href: https://artifacts.apis.io/good-grants/a2a/good-grants-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/good-grants-a2a.yml
- group: build
  href: https://artifacts.apis.io/good-grants/mcp/good-grants-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/good-grants-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/good-grants/mcp/good-grants-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/good-grants-mcp.yml
- group: agent
  href: https://artifacts.apis.io/good-grants/well-known/good-grants-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/good-grants-well-known.yml
- group: other
  href: https://artifacts.apis.io/good-grants/hosts/good-grants-hosts.yml
  title: ''
  type: Hosts
  url: hosts/good-grants-hosts.yml
- group: other
  href: https://artifacts.apis.io/good-grants/vendors/good-grants-vendors.yml
  title: ''
  type: Vendors
  url: vendors/good-grants-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goodgrants.com/tos/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.goodgrants.com/
- group: auth
  title: ''
  type: Security
  url: https://goodgrants.com/features/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodgrants.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://goodgrants.com/team/nick/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.goodgrants.com/docs/additional/changelog
- group: auth
  href: https://artifacts.apis.io/good-grants/security/good-grants-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/good-grants-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/good-grants/security/good-grants-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/good-grants-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goodgrants.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.goodgrants.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.goodgrants.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.goodgrants.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://goodgrants.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://goodgrants.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/good-grants/terms/good-grants-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/good-grants-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/good-grants/privacy/good-grants-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/good-grants-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/good-grants/compliance/good-grants-compliance.yml
  title: ''
  type: Attestations
  url: compliance/good-grants-compliance.yml
- group: other
  href: https://artifacts.apis.io/good-grants/eligibility/good-grants-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/good-grants-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/good-grants/data-license/good-grants-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/good-grants-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.goodgrants.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.goodgrants.com/.well-known/skills/index.json
created: '2026-10-28'
description: Good Grants provides grantmakers with affordable, comprehensive software to manage the entire grantmaking lifecycle—from pre‑award planning through post‑award reporting. The platform is 100 % remote, bootstrapped, and operates without outside funding, allowing the team to focus on continuous product innovation and high‑quality service. Good Grants emphasizes values such as improvement, environmental responsibility, integrity, good design, and community, and participates in the Pledge 1% movement, contributing a portion of equity, profit, product, or time each year. Their solution supports multiple languages, currencies, and data residency options, catering to international grantmakers seeking a reliable, scalable SaaS tool.
finops:
- has_sources: true
  method: derived
  name: GOOD Grants Finops
  primary_unit: subscription
  service_category: ''
  slug: good-grants-finops
  template: false
image: https://goodgrants.com/wp-content/uploads/2023/05/Good-Grants-logo-500px.png
json_schemas:
- name: Account
  property_count: 11
  slug: good-grants-account
- name: AllocationPaymentCommentResult
  property_count: 3
  slug: good-grants-allocation-payment-comment-result
- name: AllocationPaymentList
  property_count: 12
  slug: good-grants-allocation-payment-list
- name: Allocation payment
  property_count: 19
  slug: good-grants-allocation-payment
- name: Allocation
  property_count: 11
  slug: good-grants-allocation
- name: Assignment
  property_count: 16
  slug: good-grants-assignment
- name: Attachment
  property_count: 8
  slug: good-grants-attachment
- name: AuthToken
  property_count: 1
  slug: good-grants-auth-token
- name: Category
  property_count: 21
  slug: good-grants-category
- name: ChapterList
  property_count: 12
  slug: good-grants-chapter-list
- name: Chapter
  property_count: 8
  slug: good-grants-chapter
- name: ContributorList
  property_count: 12
  slug: good-grants-contributor-list
- name: Contributor
  property_count: 7
  slug: good-grants-contributor
- name: DocumentList
  property_count: 12
  slug: good-grants-document-list
- name: Document
  property_count: 10
  slug: good-grants-document
- name: EntryList
  property_count: 12
  slug: good-grants-entry-list
- name: Entry
  property_count: 32
  slug: good-grants-entry
- name: Field
  property_count: 32
  slug: good-grants-field
- name: File
  property_count: 9
  slug: good-grants-file
- name: FormList
  property_count: 12
  slug: good-grants-form-list
- name: Form
  property_count: 9
  slug: good-grants-form
- name: FundList
  property_count: 12
  slug: good-grants-fund-list
- name: Fund
  property_count: 9
  slug: good-grants-fund
- name: GetAccountResponse
  property_count: 2
  slug: good-grants-get-account-response
- name: GetAssignmentResponse
  property_count: 6
  slug: good-grants-get-assignment-response
- name: GetDocumentResponse
  property_count: 6
  slug: good-grants-get-document-response
- name: GrantStatusList
  property_count: 12
  slug: good-grants-grant-status-list
- name: Grant status
  property_count: 7
  slug: good-grants-grant-status
- name: Leaderboard list
  property_count: 14
  slug: good-grants-leaderboard-list
- name: Action task list
  property_count: 12
  slug: good-grants-review-task-list
- name: Action task
  property_count: 10
  slug: good-grants-review-task
- name: RoundList
  property_count: 12
  slug: good-grants-round-list
- name: Round
  property_count: 10
  slug: good-grants-round
- name: ScoreSetList
  property_count: 12
  slug: good-grants-score-set-list
- name: ScoreSet
  property_count: 8
  slug: good-grants-score-set
- name: SeasonList
  property_count: 12
  slug: good-grants-season-list
- name: Season
  property_count: 5
  slug: good-grants-season
- name: Tab
  property_count: 17
  slug: good-grants-tab
- name: TaxList
  property_count: 12
  slug: good-grants-tax-list
- name: UploadResult
  property_count: 3
  slug: good-grants-upload-result
- name: UserList
  property_count: 12
  slug: good-grants-user-list
- name: User
  property_count: 23
  slug: good-grants-user
- name: WebhookList
  property_count: 12
  slug: good-grants-webhook-list
- name: Webhook
  property_count: 10
  slug: good-grants-webhook
jsonld:
- class_count: 33
  name: Good Grants Context
  property_count: 171
  slug: good-grants-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.goodgrants.com.
  name: GOOD Grants MCP Server
  slug: good-grants-mcp-yml
modified: '2026-10-28'
name: GOOD Grants
nav: Providers
network: true
overview: 'GOOD Grants publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Account API, Action tasks API, Allocation payments API, and 23 more. Tagged areas include Company, Grants, Software-as-a-Service, Non-Profit, and Funding.


  The GOOD Grants catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GOOD Grants'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 37 more developer resources.'
plans:
- name: GOOD Grants Plans Pricing
  plan_count: 36
  slug: good-grants-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: GOOD Grants Rate Limits
  slug: good-grants-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: GOOD Grants API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 7
  slug: good-grants-rules
score:
  band: exemplar
  composite: 68.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.35
  coverage:
    artifact_dirs: 44
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 22.0
    contract_quality: 77.8
    developer_ergonomics: 50.5
    discoverability: 86.7
    operational_transparency: 64.3
  previous_composite: 68.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 96.4
      derived: 1
      marker_coverage: 3.6
      total: 28
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/good-grants/good-grants-2026-11-03T132926.png
security:
- kind: authentication
  name: GOOD Grants Authentication
  slug: good-grants-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GOOD Grants Domain Security
  slug: good-grants-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: GOOD Grants Trust Center
  slug: good-grants-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 2
skills:
- name: get-account
  slug: good-grants-get-account
  url: https://artifacts.apis.io/good-grants/skills/good-grants-get-account.md
- name: goodgrants
  slug: good-grants-goodgrants
  url: https://artifacts.apis.io/good-grants/skills/good-grants-goodgrants.md
slug: good-grants
tags:
- Company
- Grants
- Software-as-a-Service
- Non-Profit
- Funding
website: https://goodgrants.com/
---
