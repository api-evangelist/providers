---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - '{''url'': ''https://www.workramp.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.confirm.com/scale-up/products/learn-up — a different registrable domain (workramp.com -> confirm.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  - plans
  - docs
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
    operation_distinctiveness: mostly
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 0
  name: WorkRamp Agentic Access
  operation_count: 137
  slug: workramp-agentic-access
  summary_line: 137 operations · 55 acting
api_count: 2
apis:
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Academies API from WorkRamp — 48 operation(s) for academies.
  name: WorkRamp Academies API
  phrasing_intents:
  - id: get-academy-customer-users
    intent: List contacts in an academy
    question: How do I get every contact enrolled in my academy?
  - id: create-contact
    intent: Create a contact in an academy
    question: How do I add a new learner to my academy?
  - id: get-user
    intent: Get one contact in an academy
    question: What are the details of a single contact in my academy?
  - id: delete-academy-user
    intent: Deactivate a contact in an academy
    question: How do I deactivate a learner who left my academy?
  - id: update-academy-user
    intent: Update a contact's attributes
    question: How do I change a contact's name or custom field in an academy?
  - id: invite-users
    intent: Invite contacts to an academy
    question: How do I invite new contacts to join my academy?
  - id: remove-users-from-segment
    intent: Remove contacts from an academy segment
    question: How do I take contacts out of an academy segment?
  - id: get-all-users-support-duplicated
    intent: List contacts in an academy (duplicate endpoint)
    question: Is there a duplicate endpoint for listing academy contacts?
  phrasing_ops: 59
  slug: workramp-academies-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Api Settings API from WorkRamp — 1 operation(s) for api settings.
  name: WorkRamp Api Settings API
  phrasing_intents:
  - id: get_academy_object_attribute_values
    intent: Get academy object attribute values
    question: What values are stored for each object attribute in my academy?
  phrasing_ops: 1
  slug: workramp-api-settings-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Assignments API from WorkRamp — 3 operation(s) for assignments.
  name: WorkRamp Assignments API
  phrasing_intents:
  - id: get-guide-assignments-in-date-range
    intent: List guide assignments in a date range
    question: Which guides were assigned to learners between two dates?
  - id: get-path-assignments-in-date-range
    intent: List path assignments in a date range
    question: Which learners were assigned a learning path in a given period?
  - id: get-scorm-assignments-in-date-range
    intent: List SCORM assignments in a date range
    question: Which SCORM modules were assigned to learners in a date range?
  phrasing_ops: 3
  slug: workramp-assignments-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Attributes API from WorkRamp — 2 operation(s) for attributes.
  name: WorkRamp Attributes API
  phrasing_intents:
  - id: list-custom-user-attributes
    intent: List a user's custom attributes
    question: What custom attributes have been set on a learner?
  - id: add-custom-user-attributes
    intent: Set custom attributes on a user
    question: How do I set custom attributes on a learner?
  - id: delete-custom-user-attributes
    intent: Delete custom attributes from a user
    question: How do I clear custom attribute values from a learner?
  phrasing_ops: 3
  slug: workramp-attributes-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Certifications API from WorkRamp — 2 operation(s) for certifications.
  name: WorkRamp Certifications API
  phrasing_intents:
  - id: get-all-certifications-1
    intent: List all certifications
    question: What badges have been created in WorkRamp?
  - id: get-all-certifications
    intent: List awards for a certification
    question: Who has earned a particular certification?
  phrasing_ops: 2
  slug: workramp-certifications-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Challenge API from WorkRamp — 1 operation(s) for challenge.
  name: WorkRamp Challenge API
  phrasing_intents:
  - id: get-challenge-assignments
    intent: List users assigned to a challenge
    question: Who is assigned to a particular challenge?
  phrasing_ops: 1
  slug: workramp-challenge-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Content Catalog API from WorkRamp — 1 operation(s) for content catalog.
  name: WorkRamp Content Catalog API
  phrasing_intents:
  - id: get-content-catalog
    intent: List the content catalog
    question: What content is available in my WorkRamp instance?
  phrasing_ops: 1
  slug: workramp-content-catalog-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Copy Content API from WorkRamp — 1 operation(s) for copy content.
  name: WorkRamp Copy Content API
  phrasing_intents:
  - id: post_apiv1copy_content
    intent: Copy a SCORM content item
    question: How do I copy a SCORM course into an item folder?
  phrasing_ops: 1
  slug: workramp-copy-content-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Events API from WorkRamp — 4 operation(s) for events.
  name: WorkRamp Events API
  phrasing_intents:
  - id: get-event-session
    intent: Get one session of an event
    question: How do I get the details of a single session in an event?
  - id: get-all-events
    intent: List all events in an enterprise
    question: Which events exist in my enterprise?
  - id: create-event
    intent: Create an event
    question: How do I create a new event?
  - id: create-event-session
    intent: Create a session inside an event
    question: How do I add a session to an event?
  - id: invite-user-to-event-session
    intent: Invite users to an event session
    question: How do I invite users to an event session?
  phrasing_ops: 5
  slug: workramp-events-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Groups API from WorkRamp — 4 operation(s) for groups.
  name: WorkRamp Groups API
  phrasing_intents:
  - id: get-all-groups
    intent: List all groups in the enterprise
    question: What groups exist in our Workramp enterprise?
  - id: create-group
    intent: Create a group
    question: How do I create a new group for a team?
  - id: get-all-users-in-a-group
    intent: List the users in a group
    question: Who belongs to a particular group?
  - id: update-group
    intent: Rename or redescribe a group
    question: Can I rename an existing group?
  - id: assign-a-user-to-a-group-1
    intent: Add a user to a group
    question: How do I add a user to a group?
  phrasing_ops: 5
  slug: workramp-groups-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Guide Assignments API from WorkRamp — 2 operation(s) for guide assignments.
  name: WorkRamp Guide Assignments API
  phrasing_intents:
  - id: delete-assignment
    intent: Delete a guide assignment
    question: How do I remove a guide assignment for a user?
  - id: update-assignment
    intent: Update a guide assignment
    question: How do I mark a user's guide assignment as completed?
  - id: get-assignments-for-user
    intent: List a user's guide assignments
    question: What guide assignments are assigned to a user?
  phrasing_ops: 3
  slug: workramp-guide-assignments-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Guides API from WorkRamp — 2 operation(s) for guides.
  name: WorkRamp Guides API
  phrasing_intents:
  - id: get-all-guides
    intent: List onboarding guides
    question: What onboarding guides are available to assign?
  - id: get-all-assignments-for-a-guide
    intent: List assignments for a guide
    question: Who has been assigned a particular onboarding guide?
  - id: create-assignment-2
    intent: Assign a guide to a user
    question: How do I assign an onboarding guide to a user?
  phrasing_ops: 3
  slug: workramp-guides-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Instant Auth API from WorkRamp — 1 operation(s) for instant auth.
  name: WorkRamp Instant Auth API
  phrasing_intents:
  - id: elc-instant-auth
    intent: Create instant login URLs for employees
    question: How do I give an employee an instant login link to WorkRamp?
  phrasing_ops: 1
  slug: workramp-instant-auth-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Item Folders API from WorkRamp — 3 operation(s) for item folders.
  name: WorkRamp Item Folders API
  phrasing_intents:
  - id: get_new-endpoint
    intent: List item folders (legacy)
    question: Can I list item folders with the older endpoint?
  - id: post_apiv1item-folders
    intent: Create an item folder
    question: How do I create a folder to organize items?
  - id: delete_api-v1-item-folders-item-folder-id
    intent: Delete an item folder
    question: How do I delete a folder of items?
  - id: patch_apiv1item_folders{item_folder_id}
    intent: Edit an item folder
    question: How do I rename or reorder an item folder?
  - id: getApiV1ItemFolders
    intent: List item folders (new)
    question: What does the new item folders list return?
  - id: postApiV1ItemFolders
    intent: Create an item folder
    question: How do I create a folder for items in WorkRamp?
  phrasing_ops: 6
  slug: workramp-item-folders-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Logs API from WorkRamp — 2 operation(s) for logs.
  name: WorkRamp Logs API
  phrasing_intents:
  - id: get-all-guide-assignment-changes
    intent: List every guide assignment change in a time range
    question: Which guide assignments were added or changed over a given time window?
  - id: get-all-unique-guide-assignment-changes
    intent: List deduplicated guide assignment changes
    question: How can I see each guide assignment change only once, without repeats?
  phrasing_ops: 2
  slug: workramp-logs-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The New Endpoint API from WorkRamp — 1 operation(s) for new endpoint.
  name: WorkRamp New Endpoint API
  phrasing_intents:
  - id: getNewEndpoint
    intent: Get the new endpoint
    question: What does the new endpoint return?
  phrasing_ops: 1
  slug: workramp-new-endpoint-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Path Assignments API from WorkRamp — 1 operation(s) for path assignments.
  name: WorkRamp Path Assignments API
  phrasing_intents:
  - id: delete-assignment-1
    intent: Unassign a learner from a path
    question: How do I remove a learner from a path?
  - id: get-path-assignment
    intent: Get a path assignment
    question: How do I look up a single learner's path assignment?
  - id: update-assignment-1
    intent: Change a path assignment's due date
    question: Can I move a learner's path assignment due date?
  phrasing_ops: 3
  slug: workramp-path-assignments-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Paths API from WorkRamp — 2 operation(s) for paths.
  name: WorkRamp Paths API
  phrasing_intents:
  - id: get-all-paths
    intent: List learning paths
    question: What learning paths are available in Workramp?
  - id: get-all-assignments-for-a-path
    intent: List assignments on a learning path
    question: Who is assigned to a particular learning path?
  - id: create-path-assignment
    intent: Assign a user to a learning path
    question: How do I assign a new hire to a learning path?
  phrasing_ops: 3
  slug: workramp-paths-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Reseller Customers API from WorkRamp — 1 operation(s) for reseller customers.
  name: WorkRamp Reseller Customers API
  phrasing_intents:
  - id: white-label-customers
    intent: List my reseller customers
    question: Which customer enterprises are associated with my reseller account?
  phrasing_ops: 1
  slug: workramp-reseller-customers-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Resources API from WorkRamp — 1 operation(s) for resources.
  name: WorkRamp Resources API
  phrasing_intents:
  - id: get-all-resources
    intent: List all resources in an enterprise
    question: Which resources exist across my enterprise?
  phrasing_ops: 1
  slug: workramp-resources-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Scim API from WorkRamp — 4 operation(s) for scim.
  name: WorkRamp SCIM API
  phrasing_intents:
  - id: scim-get-all-users
    intent: List users via SCIM
    question: How do I sync all users from WorkRamp into my identity provider?
  - id: scim-create-user
    intent: Create a user via SCIM
    question: How do I provision a new user into WorkRamp through SCIM?
  - id: scim-get-user
    intent: Get a user via SCIM
    question: How do I look up one user's details through SCIM?
  - id: scim-update-user
    intent: Update a user via SCIM
    question: How do I deactivate a user through SCIM?
  - id: scim-get-all-groups
    intent: List groups via SCIM
    question: How do I sync all groups from WorkRamp into my identity provider?
  - id: scim-create-group
    intent: Create a group via SCIM
    question: How do I create a group through SCIM?
  - id: scim-get-group
    intent: Get a SCIM group
    question: How do I look up a group in SCIM by its id?
  - id: scim-patch-group
    intent: Patch a group via SCIM
    question: How do I add or remove members from a group through SCIM?
  phrasing_ops: 9
  slug: workramp-scim-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Scorm API from WorkRamp — 1 operation(s) for scorm.
  name: WorkRamp Scorm API
  phrasing_intents:
  - id: get-scorm-assignments
    intent: List users assigned to a SCORM course
    question: Who has been assigned to a SCORM course?
  phrasing_ops: 1
  slug: workramp-scorm-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Scorm Assigmments API from WorkRamp — 1 operation(s) for scorm assigmments.
  name: WorkRamp Scorm Assigmments API
  phrasing_intents:
  - id: delete_api-v1-scorm-assigmments-assignment-id
    intent: Delete a SCORM assignment
    question: How do I delete a SCORM assignment?
  phrasing_ops: 1
  slug: workramp-scorm-assigmments-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Scorm Assignments API from WorkRamp — 3 operation(s) for scorm assignments.
  name: WorkRamp Scorm Assignments API
  phrasing_intents:
  - id: post_api-v1-scorm-assignments-bulk-create
    intent: Assign a SCORM course to users or groups
    question: How do I assign a SCORM course to a group of learners at once?
  - id: post_api-v1-scorm-assignments-bulk-delete
    intent: Delete SCORM assignments
    question: How do I remove SCORM assignments from several learners?
  - id: patch_api-v1-scorm-assignments-assignment-id
    intent: Change a SCORM assignment's due date
    question: How do I change the due date of one SCORM assignment?
  phrasing_ops: 3
  slug: workramp-scorm-assignments-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Scorms API from WorkRamp — 1 operation(s) for scorms.
  name: WorkRamp Scorms API
  phrasing_intents:
  - id: get-all-scorms
    intent: List SCORM courses
    question: Which SCORM courses are available in my enterprise?
  phrasing_ops: 1
  slug: workramp-scorms-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Search API from WorkRamp — 2 operation(s) for search.
  name: WorkRamp Search API
  phrasing_intents:
  - id: search-across-all-public-universities
    intent: Search public university resources
    question: How do I find guides and resources across all public universities?
  - id: search-within-a-public-university
    intent: Search guides and resources in a public university
    question: What's in the public library of a university I belong to?
  phrasing_ops: 2
  slug: workramp-search-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Universities API from WorkRamp — 3 operation(s) for universities.
  name: WorkRamp Universities API
  phrasing_intents:
  - id: get_api-v1-universities
    intent: List university libraries
    question: Which university libraries are available?
  - id: get_api-v1-universities-library-id
    intent: Get a university library
    question: How do I look up one university library by ID?
  - id: patch_universities-library-id
    intent: Edit a university library
    question: Can I make a university library public?
  phrasing_ops: 3
  slug: workramp-universities-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Users API from WorkRamp — 5 operation(s) for users.
  name: WorkRamp Users API
  phrasing_intents:
  - id: get-all-users-in-enterprise
    intent: List users in the enterprise
    question: Who are all the users in my Workramp enterprise?
  - id: create-user
    intent: Create a user
    question: How do I add a new user to my enterprise?
  - id: delete-user
    intent: Delete a user
    question: How do I remove a user from the enterprise?
  - id: update-user-1
    intent: Update a user's attributes
    question: How do I change a user's email or name?
  - id: get-all-user-assignments
    intent: List all assignments for a user
    question: Which courses, paths and challenges are assigned to a learner?
  - id: get-all-users-attributes
    intent: List users with attributes
    question: Can I get every user along with their built-in and custom attributes?
  - id: get-all-awards
    intent: List a user's certifications
    question: Which certifications has a user earned?
  phrasing_ops: 7
  slug: workramp-users-api
- baseURL: https://app.workramp.com/api/v1
  baseurl_source: declared
  description: The Webhook Subscriptions API from WorkRamp — 2 operation(s) for webhook subscriptions.
  name: WorkRamp Webhook Subscriptions API
  phrasing_intents:
  - id: elc-webhooks-get-all
    intent: List webhook subscriptions
    question: Which webhook subscriptions are configured in my account?
  - id: elc-webhooks-create
    intent: Subscribe a URL to events
    question: How do I get Workramp to send events to my own server?
  - id: elc-webhooks-get
    intent: Get a webhook subscription
    question: What URL and event types does a specific webhook subscription use?
  - id: elc-webhooks-update
    intent: Change a webhook subscription
    question: Can I change the URL a webhook subscription posts to?
  - id: elc-webhooks-delete
    intent: Remove a webhook subscription
    question: How do I stop Workramp from sending events to a URL?
  phrasing_ops: 5
  slug: workramp-webhook-subscriptions-api
artifact_total: 44
asyncapis:
- description: ''
  name: Workramp Webhooks
  slug: workramp-webhooks
common:
- group: other
  href: https://artifacts.apis.io/workramp/capabilities/workramp-capability-edges.yml
  title: WorkRamp Business Capability Map
  type: CapabilityMap
  url: capabilities/workramp-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/workramp/overlays/workramp-api-settings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workramp-api-settings-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workramp/overlays/workramp-json-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workramp-json-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/workramp/agentic-access/workramp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workramp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workramp/authentication/workramp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workramp-authentication.yml
- group: design
  href: https://artifacts.apis.io/workramp/conventions/workramp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workramp-conventions.yml
- group: design
  href: https://artifacts.apis.io/workramp/errors/workramp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workramp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workramp/data-model/workramp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workramp-data-model.yml
- group: design
  href: https://artifacts.apis.io/workramp/conformance/workramp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workramp-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.confirm.com/
- group: auth
  href: https://artifacts.apis.io/workramp/security/workramp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workramp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workramp/security/workramp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workramp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workramp/security/workramp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/workramp-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.confirm.com/policies/security
- group: design
  href: https://artifacts.apis.io/workramp/lifecycle/workramp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workramp-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://workramp.statuspage.io/
- group: design
  href: https://artifacts.apis.io/workramp/asyncapi/workramp-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/workramp-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/workramp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/workramp/llms/workramp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workramp-llms.txt
- group: build
  href: https://artifacts.apis.io/workramp/packages/workramp-packages.yml
  title: ''
  type: Packages
  url: packages/workramp-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.workramp.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.workramp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.workramp.com/reference/getting-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.workramp.com/en/
- group: operate
  title: ''
  type: Support
  url: https://help.workramp.com/en/collections/2493185-api
- group: company
  title: ''
  type: Blog
  url: https://www.confirm.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.workramp.com/changelog
- group: operate
  title: ''
  type: Status
  url: https://workramp.statuspage.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/workramp
- group: other
  title: ''
  type: X
  url: https://x.com/workramp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.confirm.com/scale-up/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.confirm.com/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://app.workramp.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.confirm.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.confirm.com/policies/privacy-policy-us
- group: operate
  title: ''
  type: SLA
  url: https://www.confirm.com/policies/tol-service-level-agreement
- group: commercial
  href: https://artifacts.apis.io/workramp/plans/workramp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workramp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/workramp/rate-limits/workramp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workramp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workramp/finops/workramp-finops.yml
  title: ''
  type: FinOps
  url: finops/workramp-finops.yml
created: '2026-06-13'
description: WorkRamp is a revenue-enablement and learning platform now sold by Confirm as two products — Learn:Up (the employee LMS, formerly WorkRamp) and Academy (customer and partner training) — after Learning Pool rebranded as Confirm and consolidated WorkRamp, Confirm HR, AI Sims and Elucidat under one Workforce Enablement System. The API is still served from app.workramp.com and documented at developers.workramp.com as the "Confirm Learn:Up & Academy API". It is a private REST API — access is granted per enterprise on request — and covers users, groups, custom attributes, guides/courses, paths (training series), challenges, SCORM courses and assignments, resources, events and event sessions, item folders and libraries, the content catalog, Academy contacts, segments, trainings, certifications, registrations and email domains, plus webhook subscriptions and SCIM 2.0 provisioning. Authentication is a static admin-scoped API key sent as a bearer token; published rate limits are 3,000
  calls/hour sustained with a 13,000 calls/hour burst, and EU tenants call app.eu.workramp.com.
finops:
- has_sources: true
  method: derived
  name: WorkRamp Finops
  primary_unit: user
  service_category: ''
  slug: workramp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workramp.png
layout: provider
modified: '2026-08-13'
name: WorkRamp
nav: Providers
network: true
overview: 'WorkRamp publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Academies API, Api Settings API, Assignments API, and 26 more. Tagged areas include LMS, Revenue Enablement, Sales Enablement, Training, and Onboarding.


  The WorkRamp catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  WorkRamp''s developer surface includes authentication, documentation, support, engineering blog, changelog, status page, pricing, and 32 more developer resources.'
plans:
- name: WorkRamp Plans Pricing
  plan_count: 7
  slug: workramp-plans-pricing
- name: WorkRamp Price Estimates
  plan_count: 0
  slug: workramp-price-estimates
random_paper: 3
rate_limits:
- limit_count: 2
  name: WorkRamp Rate Limits
  slug: workramp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: WorkRamp API Rules
  rule_count: 46
  severity_counts:
    error: 30
    hint: 0
    info: 5
    warn: 11
  slug: workramp-rules
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.91
      facet: regulatory
      mean: 18.4
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.62
  coverage:
    artifact_dirs: 33
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 63.4
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 64.3
  previous_composite: 63.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workramp/workramp-2026-06-20T201617.png
security:
- kind: authentication
  name: WorkRamp Authentication
  slug: workramp-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WorkRamp Domain Security
  slug: workramp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WorkRamp Vulnerability Disclosure
  slug: workramp-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: WorkRamp Trust Center
  slug: workramp-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, Cyber Essentials, GDPR, CCPA
skill_count: 4
skills:
- name: Enroll an Academy contact in a certification
  slug: workramp-enroll-academy-contact-in-certification
  url: https://artifacts.apis.io/workramp/skills/workramp-enroll-academy-contact-in-certification.md
- name: Onboard an employee and assign learning
  slug: workramp-onboard-employee-and-assign-learning
  url: https://artifacts.apis.io/workramp/skills/workramp-onboard-employee-and-assign-learning.md
- name: Provision and deprovision users with SCIM
  slug: workramp-scim-provisioning-and-deprovisioning
  url: https://artifacts.apis.io/workramp/skills/workramp-scim-provisioning-and-deprovisioning.md
- name: Subscribe to assignment webhooks and reconcile completions
  slug: workramp-subscribe-to-assignment-webhooks
  url: https://artifacts.apis.io/workramp/skills/workramp-subscribe-to-assignment-webhooks.md
slug: workramp
tags:
- LMS
- Revenue Enablement
- Sales Enablement
- Training
- Onboarding
- Assessment
- Certification
- Coaching
- Go-To-Market
- SCIM
- SCORM
- Webhook
- Customer Education
website: https://www.workramp.com/
---
