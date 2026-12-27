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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 1
  name: PLANKA Agentic Access
  operation_count: 100
  slug: planka-agentic-access
  summary_line: 100 operations · 81 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: /api
  baseurl_source: spec
  description: The Access Tokens API from PLANKA, for access tokens.
  name: PLANKA Access Tokens API
  phrasing_intents:
  - id: acceptTerms
    intent: Accept terms to turn a pending token into an access token
    question: How do I accept the terms so my pending token becomes an access token?
  - id: createAccessToken
    intent: Log in a user with email and password
    question: How do I authenticate a user with their email and password to get an access token?
  - id: deleteAccessToken
    intent: Log out the current user
    question: How do I log out the signed-in user and clear their session?
  - id: exchangeForAccessTokenWithOidc
    intent: Exchange an OIDC code for an access token
    question: How do I exchange an OIDC authorization code for an access token?
  - id: revokePendingToken
    intent: Revoke a pending authentication token
    question: How do I cancel an authentication flow by revoking the pending token?
  phrasing_ops: 5
  slug: planka-access-tokens-api
- baseURL: /api
  baseurl_source: spec
  description: The Actions API from PLANKA, for actions.
  name: PLANKA Actions API
  phrasing_intents:
  - id: getBoardActions
    intent: Get a board's activity history
    question: What has happened on a board recently?
  - id: getCardActions
    intent: Get a card's activity history
    question: Who changed a card and when?
  phrasing_ops: 2
  slug: planka-actions-api
- baseURL: /api
  baseurl_source: spec
  description: The Attachments API from PLANKA, for attachments.
  name: PLANKA Attachments API
  phrasing_intents:
  - id: createAttachment
    intent: Attach a file or link to a card
    question: How do I attach a file to a card on a board?
  - id: deleteAttachment
    intent: Delete an attachment from a card
    question: How do I remove an attachment from a card?
  - id: updateAttachment
    intent: Rename an attachment
    question: Can I rename an attachment on a card?
  phrasing_ops: 3
  slug: planka-attachments-api
- baseURL: /api
  baseurl_source: spec
  description: The Background Images API from PLANKA, for background images.
  name: PLANKA Background Images API
  phrasing_intents:
  - id: createBackgroundImage
    intent: Upload a background image for a project
    question: How do I upload a background image to a project?
  - id: deleteBackgroundImage
    intent: Delete a background image
    question: How do I remove a background image from a project?
  phrasing_ops: 2
  slug: planka-background-images-api
- baseURL: /api
  baseurl_source: spec
  description: The Base Custom Field Groups API from PLANKA, for base custom field groups.
  name: PLANKA Base Custom Field Groups API
  phrasing_intents:
  - id: createBaseCustomFieldGroup
    intent: Create a base custom field group
    question: How do I add a new base custom field group to a project?
  - id: deleteBaseCustomFieldGroup
    intent: Delete a base custom field group
    question: How do I remove a base custom field group from a project?
  - id: updateBaseCustomFieldGroup
    intent: Rename a base custom field group
    question: Can I rename an existing base custom field group?
  phrasing_ops: 3
  slug: planka-base-custom-field-groups-api
- baseURL: /api
  baseurl_source: spec
  description: The Board Memberships API from PLANKA, for board memberships.
  name: PLANKA Board Memberships API
  phrasing_intents:
  - id: createBoardMembership
    intent: Add a user to a board
    question: How do I add a teammate to a board?
  - id: deleteBoardMembership
    intent: Remove a user from a board
    question: How do I remove a teammate from a board?
  - id: updateBoardMembership
    intent: Change a board membership's role or commenting
    question: How do I change a teammate's role on a board?
  phrasing_ops: 3
  slug: planka-board-memberships-api
- baseURL: /api
  baseurl_source: spec
  description: The Boards API from PLANKA, for boards.
  name: PLANKA Boards API
  phrasing_intents:
  - id: createBoard
    intent: Create a board in a project
    question: How do I create a new Kanban board inside a project?
  - id: deleteBoard
    intent: Delete a board and its contents
    question: How do I delete a board and everything on it?
  - id: getBoard
    intent: Get a board's details
    question: What lists and cards are on a board?
  - id: updateBoard
    intent: Update a board's settings
    question: How do I change a board's default view or card type?
  phrasing_ops: 4
  slug: planka-boards-api
- baseURL: /api
  baseurl_source: spec
  description: The Bootstrap API from PLANKA, for bootstrap.
  name: PLANKA Bootstrap API
  phrasing_intents:
  - id: getBootstrap
    intent: Get the application bootstrap
    question: What does the application bootstrap contain?
  phrasing_ops: 1
  slug: planka-bootstrap-api
- baseURL: /api
  baseurl_source: spec
  description: The Card Labels API from PLANKA, for card labels.
  name: PLANKA Card Labels API
  phrasing_intents:
  - id: createCardLabel
    intent: Add a label to a card
    question: How do I label a specific card on the board?
  - id: deleteCardLabel
    intent: Remove a label from a card
    question: How do I untag a card by removing a label?
  phrasing_ops: 2
  slug: planka-card-labels-api
- baseURL: /api
  baseurl_source: spec
  description: The Card Memberships API from PLANKA, for card memberships.
  name: PLANKA Card Memberships API
  phrasing_intents:
  - id: createCardMembership
    intent: Add a user to a card
    question: How do I give a teammate access to a card?
  - id: deleteCardMembership
    intent: Remove a user from a card
    question: How do I take away someone's access to a card?
  phrasing_ops: 2
  slug: planka-card-memberships-api
- baseURL: /api
  baseurl_source: spec
  description: The Cards API from PLANKA, for cards.
  name: PLANKA Cards API
  phrasing_intents:
  - id: createCard
    intent: Create a card in a list
    question: How do I add a new card to a list?
  - id: getCards
    intent: List cards in an endless list
    question: How do I see every card in an endless list?
  - id: deleteCard
    intent: Delete a card and its contents
    question: How do I delete a card along with its tasks and attachments?
  - id: getCard
    intent: Get a card's details
    question: How do I see the tasks, attachments and details of one card?
  - id: updateCard
    intent: Update a card
    question: How do I move a card to another list?
  - id: duplicateCard
    intent: Duplicate a card with its contents
    question: How do I copy a card along with its tasks and attachments?
  - id: readCardNotifications
    intent: Mark a card's notifications as read
    question: How do I mark all notifications on a card as read?
  phrasing_ops: 7
  slug: planka-cards-api
- baseURL: /api
  baseurl_source: spec
  description: The Comments API from PLANKA, for comments.
  name: PLANKA Comments API
  phrasing_intents:
  - id: createComment
    intent: Comment on a card
    question: How do I leave a comment on a card?
  - id: getComments
    intent: List comments on a card
    question: What comments have been left on a card?
  - id: deleteComment
    intent: Delete a comment
    question: Can I delete a comment I posted?
  - id: updateComments
    intent: Edit a comment
    question: Can I edit a comment I already posted?
  phrasing_ops: 4
  slug: planka-comments-api
- baseURL: /api
  baseurl_source: spec
  description: The Config API from PLANKA, for config.
  name: PLANKA Config API
  phrasing_intents:
  - id: getConfig
    intent: Get the application configuration
    question: What SMTP host and port is Planka configured to send emails from?
  - id: updateConfig
    intent: Update the application configuration
    question: How do I change the SMTP host or port Planka uses?
  - id: testSmtpConfig
    intent: Send a test email to verify SMTP
    question: How do I check that my SMTP settings actually work?
  phrasing_ops: 3
  slug: planka-config-api
- baseURL: /api
  baseurl_source: spec
  description: The Custom Field Groups API from PLANKA, for custom field groups.
  name: PLANKA Custom Field Groups API
  phrasing_intents:
  - id: createBoardCustomFieldGroup
    intent: Create a custom field group on a board
    question: How do I add a custom field group to a board?
  - id: createCardCustomFieldGroup
    intent: Create a custom field group on a card
    question: How do I add a custom field group to a card?
  - id: deleteCustomFieldGroup
    intent: Delete a custom field group
    question: How do I remove a custom field group from a board or card?
  - id: getCustomFieldGroup
    intent: Get a custom field group's details
    question: What fields and values are in a custom field group?
  - id: updateCustomFieldGroup
    intent: Rename or reposition a custom field group
    question: How do I rename a custom field group on a board?
  phrasing_ops: 5
  slug: planka-custom-field-groups-api
- baseURL: /api
  baseurl_source: spec
  description: The Custom Field Values API from PLANKA, for custom field values.
  name: PLANKA Custom Field Values API
  phrasing_intents:
  - id: updateCustomFieldValue
    intent: Set a custom field value on a card
    question: How do I set a custom field value on a card?
  - id: deleteCustomFieldValue
    intent: Delete a custom field value from a card
    question: How do I remove a custom field value from a card?
  phrasing_ops: 2
  slug: planka-custom-field-values-api
- baseURL: /api
  baseurl_source: spec
  description: The Custom Fields API from PLANKA, for custom fields.
  name: PLANKA Custom Fields API
  phrasing_intents:
  - id: createCustomFieldInBaseGroup
    intent: Create a custom field in a base group
    question: How do I add a custom field to a base custom field group?
  - id: createCustomFieldInGroup
    intent: Create a custom field in a custom field group
    question: What's the way to add a new field to an existing custom field group on a card board?
  - id: deleteCustomField
    intent: Delete a custom field
    question: How do I remove a custom field from a board?
  - id: updateCustomField
    intent: Update a custom field
    question: How do I rename a custom field?
  phrasing_ops: 4
  slug: planka-custom-fields-api
- baseURL: /api
  baseurl_source: spec
  description: The Labels API from PLANKA, for labels.
  name: PLANKA Labels API
  phrasing_intents:
  - id: createLabel
    intent: Create a label on a board
    question: How do I add a new label to a board?
  - id: deleteLabel
    intent: Delete a label
    question: How do I remove a label from a board?
  - id: updateLabel
    intent: Update a label
    question: Can I change a label's color or name?
  phrasing_ops: 3
  slug: planka-labels-api
- baseURL: /api
  baseurl_source: spec
  description: The Lists API from PLANKA, for lists.
  name: PLANKA Lists API
  phrasing_intents:
  - id: clearList
    intent: Empty a trash-type list
    question: How do I wipe all cards out of a trash-type list?
  - id: createList
    intent: Create a list on a board
    question: How do I add a new list to a board?
  - id: deleteList
    intent: Delete a list and move its cards to trash
    question: How do I delete a list and send its cards to the trash?
  - id: getList
    intent: Get a list with its cards
    question: What cards are in a particular list?
  - id: updateList
    intent: Rename, reposition or recolor a list
    question: How do I rename a list or change its color?
  - id: moveListCards
    intent: Archive cards from a closed list
    question: How do I move all cards from a closed list into an archive?
  - id: sortList
    intent: Sort the cards in a list
    question: How do I sort the cards in a list?
  phrasing_ops: 7
  slug: planka-lists-api
- baseURL: /api
  baseurl_source: spec
  description: The Notification Services API from PLANKA, for notification services.
  name: PLANKA Notification Services API
  phrasing_intents:
  - id: createBoardNotificationService
    intent: Create a notification service for a board
    question: How do I get a board's notifications sent to a webhook URL?
  - id: createUserNotificationService
    intent: Create a notification service for a user
    question: How do I get my own notifications sent to a URL?
  - id: deleteNotificationService
    intent: Delete a notification service
    question: How do I stop a notification service from sending notifications?
  - id: updateNotificationService
    intent: Update a notification service
    question: Can I change the URL a notification service posts to?
  - id: testNotificationService
    intent: Send a test notification to a service
    question: How do I check that a notification service is working?
  phrasing_ops: 5
  slug: planka-notification-services-api
- baseURL: /api
  baseurl_source: spec
  description: The Notifications API from PLANKA, for notifications.
  name: PLANKA Notifications API
  phrasing_intents:
  - id: getNotifications
    intent: List my unread notifications
    question: Which notifications have I not read yet?
  - id: readAllNotifications
    intent: Mark all my notifications as read
    question: How do I clear my unread notification count?
  - id: getNotification
    intent: Get one notification
    question: Who created a specific notification?
  - id: updateNotification
    intent: Mark a notification as read
    question: How do I mark one notification as read?
  phrasing_ops: 4
  slug: planka-notifications-api
- baseURL: /api
  baseurl_source: spec
  description: The Project Managers API from PLANKA, for project managers.
  name: PLANKA Project Managers API
  phrasing_intents:
  - id: createProjectManager
    intent: Add a project manager to a project
    question: How do I make a user a project manager on a shared project?
  - id: deleteProjectManager
    intent: Remove a project manager
    question: How do I take away someone's project manager role?
  phrasing_ops: 2
  slug: planka-project-managers-api
- baseURL: /api
  baseurl_source: spec
  description: The Projects API from PLANKA, for projects.
  name: PLANKA Projects API
  phrasing_intents:
  - id: createProject
    intent: Create a new project
    question: How do I create a new project and become its manager?
  - id: getProjects
    intent: List projects I can access
    question: Which projects can I see in Planka?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: getProject
    intent: Get a project's details
    question: What boards and memberships belong to a project?
  - id: updateProject
    intent: Update a project
    question: Can I change a project's background or description?
  phrasing_ops: 5
  slug: planka-projects-api
- baseURL: /api
  baseurl_source: spec
  description: The Task Lists API from PLANKA, for task lists.
  name: PLANKA Task Lists API
  phrasing_intents:
  - id: createTaskList
    intent: Create a task list on a card
    question: How do I add a checklist to a card?
  - id: deleteTaskList
    intent: Delete a task list and its tasks
    question: How do I remove a checklist from a card?
  - id: getTaskList
    intent: Get a task list with its tasks
    question: What tasks are in a particular task list?
  - id: updateTaskList
    intent: Rename or reposition a task list
    question: Can I rename a task list on a card?
  phrasing_ops: 4
  slug: planka-task-lists-api
- baseURL: /api
  baseurl_source: spec
  description: The Tasks API from PLANKA, for tasks.
  name: PLANKA Tasks API
  phrasing_intents:
  - id: createTask
    intent: Create a task in a task list
    question: How do I add a new task to a task list?
  - id: deleteTask
    intent: Delete a task
    question: How do I remove a task from a board?
  - id: updateTask
    intent: Update a task
    question: How do I mark a task as done?
  phrasing_ops: 3
  slug: planka-tasks-api
- baseURL: /api
  baseurl_source: spec
  description: The Terms API from PLANKA, for terms.
  name: PLANKA Terms API
  phrasing_intents:
  - id: getTerms
    intent: Get the terms and conditions
    question: What are the terms and conditions of Planka?
  phrasing_ops: 1
  slug: planka-terms-api
- baseURL: /api
  baseurl_source: spec
  description: The Users API from PLANKA, for users.
  name: PLANKA Users API
  phrasing_intents:
  - id: createUserApiKey
    intent: Generate a user's API key
    question: How do I get an API key for a user to call the Planka API?
  - id: createUser
    intent: Create a user account
    question: How do I add a new team member to Planka?
  - id: getUsers
    intent: List all users
    question: Who are all the users in my Planka organization?
  - id: deleteUser
    intent: Delete a user account
    question: How do I remove a user from Planka?
  - id: getUser
    intent: Get a user's profile
    question: What are the details of a specific user?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's role or language?
  - id: updateUserAvatar
    intent: Upload a user's avatar
    question: How do I change a user's profile picture?
  - id: updateUserEmail
    intent: Change a user's email
    question: How do I change a user's login email?
  phrasing_ops: 10
  slug: planka-users-api
- baseURL: /api
  baseurl_source: spec
  description: The Webhooks API from PLANKA, for webhooks.
  name: PLANKA Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Create a webhook
    question: How do I send board events to my own server?
  - id: getWebhooks
    intent: List all webhooks
    question: Which webhooks are configured on my board?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  phrasing_ops: 4
  slug: planka-webhooks-api
artifact_total: 40
common:
- group: other
  href: https://artifacts.apis.io/planka/capabilities/planka-capability-edges.yml
  title: PLANKA Business Capability Map
  type: CapabilityMap
  url: capabilities/planka-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.planka.cloud/docs/installation/automated/getting-started
- group: commercial
  href: https://artifacts.apis.io/planka/plans/planka-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planka-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/planka/changelog/planka-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/planka-changelog.yml
- group: design
  href: https://artifacts.apis.io/planka/conformance/planka-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planka-conformance.yml
- group: other
  href: https://artifacts.apis.io/planka/hosts/planka-hosts.yml
  title: ''
  type: Hosts
  url: hosts/planka-hosts.yml
- group: other
  href: https://artifacts.apis.io/planka/vendors/planka-vendors.yml
  title: ''
  type: Vendors
  url: vendors/planka-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://planka.app/security
- group: start
  title: ''
  type: Login
  url: https://planka.app/center/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://planka.app/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.planka.cloud
- group: auth
  href: https://artifacts.apis.io/planka/security/planka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planka-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://planka.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.planka.cloud
- group: operate
  title: ''
  type: Support
  url: https://planka.app/contact
- group: company
  title: ''
  type: Blog
  url: https://planka.app/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plankanban/planka
- group: commercial
  title: ''
  type: Pricing
  url: https://planka.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planka.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planka.app/privacy
- group: commercial
  href: https://artifacts.apis.io/planka/terms/planka-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/planka-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/planka/privacy/planka-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/planka-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/planka/eligibility/planka-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/planka-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/planka/ai-preferences/planka-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/planka-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/planka/data-license/planka-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/planka-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: Documentation is available but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://docs.planka.cloud
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: PLANKA is a self‑hosted Kanban board solution designed for agile teams seeking full control over their project management data. It offers a community edition that can be run on‑premise, as well as Pro and Enterprise editions with advanced features such as role‑based access, single sign‑on, templates, reporting, and custom SLAs. PLANKA emphasizes privacy, flexibility, and scalability, supporting small teams to large organisations, and provides extensive documentation, a public API, and open‑source components.
image: https://planka.app/assets/marketing/og-image.png?v=6a87a0a1
json_schemas:
- name: Board
  property_count: 11
  slug: planka-board
- name: Card
  property_count: 18
  slug: planka-card
- name: Config
  property_count: 11
  slug: planka-config
- name: Notification
  property_count: 12
  slug: planka-notification
- name: Project
  property_count: 10
  slug: planka-project
- name: User
  property_count: 24
  slug: planka-user
jsonld:
- class_count: 24
  name: Planka Context
  property_count: 84
  slug: planka-context
layout: provider
modified: '2026-10-27'
name: PLANKA
nav: Providers
network: true
overview: 'PLANKA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Access Tokens API, Actions API, Attachments API, and 24 more. Tagged areas include Kanban, Project Management, Self-Hosted, Agile, and Open Source.


  The PLANKA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PLANKA''s developer surface includes getting-started guide, changelog, documentation, support, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: PLANKA Plans Pricing
  plan_count: 3
  slug: planka-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: PLANKA API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 3
  slug: planka-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 49.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.07
  coverage:
    artifact_dirs: 33
    catalog_earned: 54.5
    catalog_earned_first_party: 12.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 58.5
    developer_ergonomics: 37.2
    discoverability: 48.2
    operational_transparency: 28.6
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/planka/planka-2026-11-03T141256.png
security:
- kind: authentication
  name: PLANKA Authentication
  slug: planka-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PLANKA Domain Security
  slug: planka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: planka-create-board
  slug: planka-create-board
  url: https://artifacts.apis.io/planka/skills/planka-create-board.md
slug: planka
tags:
- Kanban
- Project Management
- Self-Hosted
- Agile
- Open Source
website: https://planka.app/
---
