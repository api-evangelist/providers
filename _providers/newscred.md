---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 37.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Assets API from Newscred — 1 operation(s) for assets.
  name: Newscred Assets API
  phrasing_intents:
  - id: getAssetUrl
    intent: Get the URL of an asset
    question: How do I get the download URL for an asset?
  phrasing_ops: 1
  slug: newscred-assets-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Brand Compliance API from Newscred — 2 operation(s) for brand compliance.
  name: Newscred Brand Compliance API
  phrasing_intents:
  - id: listBrandComplianceCategories
    intent: List brand compliance categories
    question: What brand compliance categories are available?
  - id: getTaskAssetDraftBrandCompliance
    intent: Get a draft's brand compliance
    question: Is a draft of an asset compliant with brand guidelines?
  - id: updateTaskAssetDraftBrandCompliance
    intent: Set a draft's brand compliance
    question: How do I mark a draft as compliant or non-compliant?
  phrasing_ops: 3
  slug: newscred-brand-compliance-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Campaigns API from Newscred — 7 operation(s) for campaigns.
  name: Newscred Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List campaigns
    question: Which campaigns exist in Optimizely CMP?
  - id: createCampaign
    intent: Create a campaign
    question: How do I create a new campaign?
  - id: updateCampaignField
    intent: Update a campaign field
    question: Can I change a single field of a campaign without resending it?
  - id: getCampaign
    intent: Get a campaign
    question: What are the details of a campaign?
  - id: updateCampaign
    intent: Update a campaign's dates or owner
    question: How do I change a campaign's start or end date?
  - id: addAttachmentToCampaign
    intent: Add an attachment to a campaign
    question: How do I attach a file to a campaign?
  - id: getCampaignBrief
    intent: Get a campaign brief
    question: What does the brief of a campaign contain?
  - id: addCommentToCampaign
    intent: Comment on a campaign
    question: How do I post a comment on a campaign?
  phrasing_ops: 10
  slug: newscred-campaigns-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Events API from Newscred — 3 operation(s) for events.
  name: Newscred Events API
  phrasing_intents:
  - id: listEvents
    intent: List events
    question: Which events have been created in a campaign?
  - id: createEvent
    intent: Create an event
    question: How do I create a new event for a campaign?
  - id: getEvent
    intent: Get an event
    question: What are the details of one event?
  - id: updateEvent
    intent: Update an event
    question: Can I change the title or dates of an existing event?
  - id: listEventFields
    intent: List an event's fields
    question: Which fields are attached to an event?
  - id: updateEventFields
    intent: Replace an event's fields
    question: Can I overwrite all fields on an event at once?
  phrasing_ops: 6
  slug: newscred-events-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Fields API from Newscred — 4 operation(s) for fields.
  name: Newscred Fields API
  phrasing_intents:
  - id: listFields
    intent: List an organization's custom fields
    question: Which custom fields are defined in my organization?
  - id: createField
    intent: Add a custom field to an organization
    question: How do I add a new custom field to my organization?
  - id: deleteFieldChoice
    intent: Delete a choice from a custom field
    question: Can I remove an option from a custom field?
  - id: updateFieldChoice
    intent: Update a choice in a custom field
    question: Can I rename an option in a custom field?
  - id: updateField
    intent: Update a custom field
    question: Can I change the label or type of an existing field?
  - id: createFieldChoices
    intent: Add choices to a custom field
    question: How do I add several options to a custom field at once?
  phrasing_ops: 6
  slug: newscred-fields-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Labels API from Newscred — 1 operation(s) for labels.
  name: Newscred Labels API
  phrasing_intents:
  - id: listLabelGroups
    intent: List label groups
    question: What label groups are available for tagging content?
  phrasing_ops: 1
  slug: newscred-labels-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Library API from Newscred — 24 operation(s) for library.
  name: Newscred Library API
  phrasing_intents:
  - id: getArticle
    intent: Get a library article
    question: How do I read the full text of an article in the library?
  - id: listAssetLineages
    intent: List where an asset has been used
    question: Which articles and pages use a given asset?
  - id: listAssets
    intent: List library assets
    question: How do I find images or videos uploaded to the library?
  - id: createAsset
    intent: Add an uploaded image, video or file
    question: How do I add an image or video to the library?
  - id: listAssetFields
    intent: List an asset's fields
    question: What custom fields are set on an asset?
  - id: updateAssetFields
    intent: Replace all fields on an asset
    question: Can I overwrite every custom field on an asset at once?
  - id: updateAssetField
    intent: Update one field on an asset
    question: Can I change a single custom field value on an asset?
  - id: createAssetLineage
    intent: Record where an asset is used externally
    question: How do I track an external website that uses a library asset?
  phrasing_ops: 41
  slug: newscred-library-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Milestones API from Newscred — 2 operation(s) for milestones.
  name: Newscred Milestones API
  phrasing_intents:
  - id: listMilestones
    intent: List campaign milestones
    question: What milestones are set for a campaign?
  - id: createMilestone
    intent: Create a campaign milestone
    question: How do I add a milestone to a campaign?
  - id: getMilestone
    intent: Get a milestone
    question: What are the details of one milestone?
  - id: updateMilestone
    intent: Update a milestone
    question: How do I change a milestone's due date?
  phrasing_ops: 4
  slug: newscred-milestones-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Publishing API from Newscred — 4 operation(s) for publishing.
  name: Newscred Publishing API
  phrasing_intents:
  - id: listPublishingChannels
    intent: List publishing channels
    question: Which publishing channels are available for my event?
  - id: getPublishingEvent
    intent: Get a publishing event
    question: What is the status of a publishing event?
  - id: getPublishingEventAssetMetadata
    intent: Get publishing metadata for an asset
    question: What publishing metadata was set for an asset in an event?
  - id: listPublishingEventMetadata
    intent: List publishing metadata for an event's assets
    question: Which assets in a publishing event have publishing metadata?
  - id: bulkCreatePublishingEventMetadata
    intent: Create publishing metadata for an event's assets
    question: How do I set publishing metadata for several assets in one event at once?
  phrasing_ops: 5
  slug: newscred-publishing-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Settings API from Newscred — 1 operation(s) for settings.
  name: Newscred Settings API
  phrasing_intents:
  - id: getSettings
    intent: Get the CMP settings
    question: What settings are currently configured for the CMP?
  - id: updateSettings
    intent: Create or update CMP settings
    question: How do I create or update CMP settings for labels, custom fields and workflows?
  phrasing_ops: 2
  slug: newscred-settings-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Structured Contents API from Newscred — 11 operation(s) for structured contents.
  name: Newscred Structured Contents API
  phrasing_intents:
  - id: listSCContentTypes
    intent: List structured content types
    question: What structured content types are defined in Optimizely CMP?
  - id: createSCContentType
    intent: Create a structured content type
    question: How do I define a new structured content type with its field definitions?
  - id: getSCContentType
    intent: Get a structured content type
    question: What field definitions does a structured content type have?
  - id: updateSCContentType
    intent: Update a structured content type
    question: How do I change the field definitions of an existing content type?
  - id: listSCContentTypeManagedMigrations
    intent: List managed migration jobs for a content type
    question: Which managed migration jobs exist for a structured content type?
  - id: createSCContentTypeManagedMigration
    intent: Create a managed migration job
    question: How do I start a managed migration from one content type version to another?
  - id: validateSCContentTypeManagedMigration
    intent: Check if a managed migration is possible
    question: Before creating a migration, can I check whether it's possible?
  - id: deleteSCContentTypeManagedMigration
    intent: Delete a managed migration job
    question: Can I delete a managed migration job that hasn't started?
  phrasing_ops: 17
  slug: newscred-structured-contents-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Task Step API from Newscred — 1 operation(s) for task step.
  name: Newscred Task Step API
  phrasing_intents:
  - id: updateTaskStep
    intent: Update a task step's due date
    question: How do I push back the due date of a step in a task?
  phrasing_ops: 1
  slug: newscred-task-step-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: 'Facilitates the integration of external systems with Optimizely CMP through the following use cases: 1. **External Work Management** – Use the endpoints to link Optimizely CMP with an external system '
  name: Newscred Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List tasks in a campaign
    question: Which tasks are assigned to a particular campaign?
  - id: createTask
    intent: Create a task
    question: How do I add a new task to a campaign?
  - id: getTask
    intent: Get a task
    question: What are the details of one task?
  - id: updateTask
    intent: Update a task
    question: How do I change the owner or due date of a task?
  - id: listTaskAssets
    intent: List the assets of a task
    question: What assets or content are attached to a task?
  - id: addAssetToTask
    intent: Add an asset to a task
    question: How do I attach an image or video to a task?
  - id: listTaskAttachments
    intent: List a task's attachments
    question: Which attachments have been added to a task?
  - id: getTaskBrief
    intent: Get a task's brief
    question: What is the brief or summary of a task?
  phrasing_ops: 44
  slug: newscred-tasks-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Teams API from Newscred — 2 operation(s) for teams.
  name: Newscred Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams
    question: Which teams exist in Optimizely CMP?
  - id: getTeam
    intent: Get a team
    question: How do I look up one team by ID?
  phrasing_ops: 2
  slug: newscred-teams-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Templates API from Newscred — 2 operation(s) for templates.
  name: Newscred Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List email templates
    question: Which email templates are available in Optimizely CMP?
  - id: getTemplate
    intent: Get an email template
    question: How do I fetch one email template by ID?
  phrasing_ops: 2
  slug: newscred-templates-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Uploader API from Newscred — 4 operation(s) for uploader.
  name: Newscred Uploader API
  phrasing_intents:
  - id: createMultipartUpload
    intent: Get pre-signed URLs for a large file upload
    question: How do I upload a large file by parts with pre-signed URLs?
  - id: completeMultipartUpload
    intent: Complete a multipart upload
    question: How do I finish a large file upload once all parts are uploaded?
  - id: getMultipartUploadStatus
    intent: Check the status of a multipart upload
    question: Has my multipart upload finished yet?
  - id: getUploadUrl
    intent: Get a presigned URL for a file upload
    question: How do I upload a file with a presigned URL?
  phrasing_ops: 4
  slug: newscred-uploader-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Users API from Newscred — 3 operation(s) for users.
  name: Newscred Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Who are the users in Optimizely CMP?
  - id: findUserByEmail
    intent: Find a user by email
    question: How do I look up a user by their email?
  - id: getUser
    intent: Get a user
    question: How do I fetch one user's details by ID?
  phrasing_ops: 3
  slug: newscred-users-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Work Requests API from Newscred — 13 operation(s) for work requests.
  name: Newscred Work Requests API
  phrasing_intents:
  - id: listWorkRequests
    intent: List work requests
    question: Which work requests have been created by a given user?
  - id: createWorkRequest
    intent: Create a work request
    question: How do I create a new work request from a template?
  - id: getWorkRequest
    intent: Get a work request
    question: What are the details of one work request?
  - id: updateWorkRequest
    intent: Update a work request
    question: How do I change the status or priority of a work request?
  - id: listWorkRequestApprovedAssets
    intent: List approved assets of a work request
    question: Which assets have been approved on a work request?
  - id: addAttachmentToWorkRequest
    intent: Attach a file to a work request
    question: How do I attach a file to a work request?
  - id: createCampaignFromWorkRequest
    intent: Create a campaign from a work request
    question: How do I turn a work request into a campaign?
  - id: listWorkRequestComments
    intent: List comments on a work request
    question: What comments have been left on a work request?
  phrasing_ops: 16
  slug: newscred-work-requests-api
- baseURL: https://api.cmp.optimizely.com/v3
  baseurl_source: declared
  description: The Workflows API from Newscred — 2 operation(s) for workflows.
  name: Newscred Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List workflows
    question: What workflows are available to me?
  - id: getWorkflow
    intent: Get a workflow
    question: How do I look up one workflow by ID?
  phrasing_ops: 2
  slug: newscred-workflows-api
artifact_total: 32
asyncapis:
- description: ''
  name: Newscred Cmp Webhooks
  slug: newscred-cmp-webhooks
common:
- group: other
  href: https://artifacts.apis.io/newscred/capabilities/newscred-capability-edges.yml
  title: Newscred Business Capability Map
  type: CapabilityMap
  url: capabilities/newscred-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/newscred/overlays/newscred-cmp-open-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/newscred-cmp-open-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/newscred/overlays/newscred-welcome-open-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/newscred-welcome-open-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/newscred/security/newscred-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/newscred-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/newscred/security/newscred-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/newscred-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/newscred/security/newscred-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newscred-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.optimizely.com/campaigns/acquisition/newscred
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.newscred.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developers.optimizely.com/content-marketing-platform/docs/open-api-introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.developers.optimizely.com/content-marketing-platform/reference/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.developers.optimizely.com/content-marketing-platform/reference/get-started
- group: auth
  href: https://artifacts.apis.io/newscred/authentication/newscred-authentication.yml
  title: ''
  type: Authentication
  url: authentication/newscred-authentication.yml
- group: auth
  href: https://artifacts.apis.io/newscred/scopes/newscred-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/newscred-scopes.yml
- group: operate
  title: ''
  type: Support
  url: https://support.optimizely.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.optimizely.com/field-notes/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/newscred
- group: commercial
  title: ''
  type: Pricing
  url: https://www.optimizely.com/plans
- group: commercial
  href: https://artifacts.apis.io/newscred/plans/newscred-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newscred-plans-pricing.yml
- group: start
  title: ''
  type: Login
  url: https://cmp.optimizely.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.optimizely.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.optimizely.com/legal/privacy-notice
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.optimizely.com/trust-center
- group: auth
  href: https://artifacts.apis.io/newscred/conformance/newscred-conformance.yml
  title: ''
  type: Compliance
  url: conformance/newscred-conformance.yml
- group: design
  href: https://artifacts.apis.io/newscred/conformance/newscred-conformance.yml
  title: ''
  type: Conformance
  url: conformance/newscred-conformance.yml
- group: operate
  href: https://artifacts.apis.io/newscred/changelog/newscred-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/newscred-changelog.yml
- group: design
  href: https://artifacts.apis.io/newscred/lifecycle/newscred-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/newscred-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.optimizely.com/
- group: operate
  href: https://artifacts.apis.io/newscred/lifecycle/newscred-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/newscred-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/newscred/rate-limits/newscred-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/newscred-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/newscred/conventions/newscred-conventions.yml
  title: ''
  type: Conventions
  url: conventions/newscred-conventions.yml
- group: design
  href: https://artifacts.apis.io/newscred/errors/newscred-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/newscred-problem-types.yml
- group: design
  href: https://artifacts.apis.io/newscred/data-model/newscred-data-model.yml
  title: ''
  type: DataModel
  url: data-model/newscred-data-model.yml
- group: build
  href: https://artifacts.apis.io/newscred/packages/newscred-packages.yml
  title: ''
  type: Packages
  url: packages/newscred-packages.yml
- group: build
  href: https://artifacts.apis.io/newscred/packages/newscred-packages.yml
  title: ''
  type: SDKs
  url: packages/newscred-packages.yml
- group: design
  href: https://artifacts.apis.io/newscred/components/newscred-components.yml
  title: ''
  type: Components
  url: components/newscred-components.yml
- group: agent
  href: https://artifacts.apis.io/newscred/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/newscred/llms/newscred-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newscred-llms.txt
created: '2026-08-26'
description: 'Newscred is the content marketing platform company that began as a licensed-content syndication API and grew into an enterprise Content Marketing Platform (CMP), Marketing Resource Management and Digital Asset Management suite. The company rebranded to Welcome in 2020 after Industry Dive acquired its content-services business, and Optimizely acquired Welcome in December 2021, where the product now ships as Optimizely Content Marketing Platform. The API lineage is continuous and the vendor documents it: the Open API base URL moved from https://api.newscred.com/v3 to https://api.welcomesoftware.com/v3 (28 March 2021) to https://api.cmp.optimizely.com/v3, and CMP still requires customers to allowlist *.newscred.com. The public contract is a 170-operation OAuth 2.0 REST API published by the newscred GitHub organization, covering library and digital asset management, tasks and workflows, campaigns, publishing, structured content, work requests, templates, teams and settings, plus
  a webhook event surface.'
finops:
- has_sources: true
  method: derived
  name: Newscred Finops
  primary_unit: ''
  service_category: ''
  slug: newscred-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/newscred.png
layout: provider
modified: '2026-08-26'
name: Newscred
nav: Providers
network: true
overview: 'Newscred publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Assets API, Brand Compliance API, Campaigns API, and 16 more. Tagged areas include Company, Content Marketing, Content Management, Digital Asset Management, and Marketing.


  The Newscred catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Newscred''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: Newscred Plans Pricing
  plan_count: 0
  slug: newscred-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Newscred Rate Limits
  slug: newscred-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Newscred API Rules
  rule_count: 60
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 12
  slug: newscred-rules
scopes:
- name: Newscred Scopes
  scope_count: 3
  slug: newscred-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 52.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.88
  coverage:
    artifact_dirs: 34
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 59.3
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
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
    score: 50.0
screenshot: https://apis.io/screenshots/newscred/newscred-2026-09-02T150743.png
security:
- kind: authentication
  name: Newscred Authentication
  slug: newscred-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Newscred Domain Security
  slug: newscred-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Newscred Vulnerability Disclosure
  slug: newscred-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Newscred Trust Center
  slug: newscred-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA
skill_count: 3
skills:
- name: newscred-run-content-task-workflow
  slug: newscred-run-content-task-workflow
  url: https://artifacts.apis.io/newscred/skills/newscred-run-content-task-workflow.md
- name: newscred-subscribe-to-cmp-webhooks
  slug: newscred-subscribe-to-cmp-webhooks
  url: https://artifacts.apis.io/newscred/skills/newscred-subscribe-to-cmp-webhooks.md
- name: newscred-upload-asset-to-library
  slug: newscred-upload-asset-to-library
  url: https://artifacts.apis.io/newscred/skills/newscred-upload-asset-to-library.md
slug: newscred
tags:
- Company
- Content Marketing
- Content Management
- Digital Asset Management
- Marketing
- Marketing Resource Management
- Workflows
- Publishing
- Webhook
- Acquired
website: https://www.optimizely.com/campaigns/acquisition/newscred
---
