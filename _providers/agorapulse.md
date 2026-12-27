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
  - scopes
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Agorapulse Agentic Access
  operation_count: 36
  slug: agorapulse-agentic-access
  summary_line: 36 operations · 12 acting
api_count: 2
apis:
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: Publishing calendar notes management
  name: Agorapulse Calendar Notes API
  phrasing_intents:
  - id: search
    intent: Search calendar notes in a workspace
    question: Which calendar notes are on my Agorapulse publishing calendar this month?
  - id: save
    intent: Add a note to the publishing calendar
    question: How do I add a new note to our social media content calendar?
  - id: update
    intent: Edit an existing calendar note
    question: How do I change the dates or title of a calendar note I already created?
  - id: delete
    intent: Delete a calendar note
    question: How do I remove a note from the publishing calendar?
  phrasing_ops: 4
  slug: agorapulse-calendar-notes-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: The webhook surface of the Agorapulse API — the OpenAPI 3.1 top-level webhooks object carrying the PUBLISHING_POST and INBOX_ITEM events, their payload schemas and the X-Hook-Signature HMAC scheme. Ca
  name: Agorapulse Webhooks API
  slug: agorapulse-agorapulse-api-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: The Competitor API from Agorapulse — 2 operation(s) for competitor.
  name: Agorapulse Competitor API
  phrasing_intents:
  - id: getCompetitors
    intent: List competitors tracked for a profile
    question: Which competitors am I tracking for my Facebook page in Agorapulse?
  - id: getCompetitorInsights
    intent: Get a competitor benchmark report
    question: How does my Instagram account's performance compare with the competitors I track?
  phrasing_ops: 2
  slug: agorapulse-competitor-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: Read conversation threads from your social inbox.
  name: Agorapulse Conversations API
  phrasing_intents:
  - id: getMessages
    intent: Read the messages in an inbox conversation
    question: How do I pull the full message history of a private conversation in my social inbox?
  phrasing_ops: 1
  slug: agorapulse-conversations-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: Create draft posts for review and approval.
  name: Agorapulse Drafts API
  phrasing_intents:
  - id: save_1
    intent: Create a multi-profile draft (deprecated)
    question: How do I save a post as a draft across several profiles with the older simple-drafts endpoint?
  phrasing_ops: 1
  slug: agorapulse-drafts-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: Folders that organize a workspace's social profiles, with the profiles each contains.
  name: Agorapulse Groups API
  phrasing_intents:
  - id: listWorkspaceMenuGroups
    intent: List menu groups and their profiles
    question: How are the profiles in my workspace organized into menu groups?
  phrasing_ops: 1
  slug: agorapulse-groups-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: Service health and status checks.
  name: Agorapulse Health API
  phrasing_intents:
  - id: health
    intent: Check the API's health status
    question: Is the Agorapulse API up right now?
  phrasing_ops: 1
  slug: agorapulse-health-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: List inbox items (comments, messages, reviews).
  name: Agorapulse Items API
  phrasing_intents:
  - id: findItems
    intent: Find inbox items like comments and messages
    question: How can I find social comments in my inbox that still need a manager's review?
  phrasing_ops: 1
  slug: agorapulse-items-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: Upload media assets to your content library.
  name: Agorapulse Media API
  phrasing_intents:
  - id: create
    intent: Create an upload slot for a post's media
    question: How do I upload a video so I can attach it to a scheduled social post?
  - id: get
    intent: Check the processing status of uploaded media
    question: Has my uploaded video finished processing and is it ready to post?
  - id: requestUpload
    intent: Get an upload URL for Content Studio media
    question: How do I upload a file into the Content Studio media library?
  phrasing_ops: 3
  slug: agorapulse-media-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: List and access the organizations you belong to.
  name: Agorapulse Organizations API
  phrasing_intents:
  - id: getManagerOrganizations
    intent: List the organizations I belong to
    question: Which Agorapulse organizations does my manager account have access to?
  phrasing_ops: 1
  slug: agorapulse-organizations-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: List a Pinterest profile's boards to obtain the board id a pin requires.
  name: Agorapulse Pinterest boards API
  phrasing_intents:
  - id: list
    intent: List a Pinterest profile's boards
    question: Which Pinterest boards can I publish a pin to?
  phrasing_ops: 1
  slug: agorapulse-pinterest-boards-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: The connected social profiles within a workspace.
  name: Agorapulse Profiles API
  phrasing_intents:
  - id: getWorkspaceProfiles
    intent: List social profiles in a workspace
    question: Which social media profiles are connected to my workspace?
  phrasing_ops: 1
  slug: agorapulse-profiles-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: Reply to inbox items.
  name: Agorapulse Replies API
  phrasing_intents:
  - id: create1
    intent: Reply to an inbox item
    question: How do I respond to a social media comment from my inbox through the API?
  phrasing_ops: 1
  slug: agorapulse-replies-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: Pull audience, content and community-management insights.
  name: Agorapulse Reports API
  phrasing_intents:
  - id: getAudience
    intent: Get a profile's audience report
    question: How has my profile's audience and follower count changed over a period?
  - id: getCommunityManagement
    intent: Get a community management report
    question: How quickly and how often did my team respond to comments and messages on a profile?
  - id: getContentReport
    intent: Get a content performance report
    question: Which of my published posts performed best on a profile last month?
  phrasing_ops: 3
  slug: agorapulse-reports-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: Workspaces group the social profiles you manage inside an organization.
  name: Agorapulse Workspaces API
  phrasing_intents:
  - id: getOrganizationWorkspaces
    intent: List the workspaces in an organization
    question: What workspaces exist in my Agorapulse organization?
  phrasing_ops: 1
  slug: agorapulse-workspaces-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: The Inbox conversations API from Agorapulse — 1 operation(s) for inbox conversations.
  name: Agorapulse Inbox conversations API
  phrasing_intents:
  - id: getMessages
    intent: Read the messages in an inbox conversation
    question: How do I pull the full message history of a private conversation in my social inbox?
  phrasing_ops: 1
  slug: agorapulse-inbox-conversations-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: The Inbox items API from Agorapulse — 1 operation(s) for inbox items.
  name: Agorapulse Inbox items API
  phrasing_intents:
  - id: findItems
    intent: Find inbox items like comments and messages
    question: How can I find social comments in my inbox that still need a manager's review?
  phrasing_ops: 1
  slug: agorapulse-inbox-items-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: The Inbox reply API from Agorapulse — 1 operation(s) for inbox reply.
  name: Agorapulse Inbox reply API
  phrasing_intents:
  - id: create
    intent: Reply to an inbox item
    question: How do I respond to a social media comment from my inbox through the API?
  phrasing_ops: 1
  slug: agorapulse-inbox-reply-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: The Open API API from Agorapulse — 0 operation(s) for open api.
  name: Agorapulse Open API
  phrasing_intents:
  - id: health
    intent: Check the API's health status
    question: Is the Agorapulse API up right now?
  phrasing_ops: 1
  slug: agorapulse-open-api-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: The Organization API from Agorapulse — 1 operation(s) for organization.
  name: Agorapulse Organization API
  phrasing_intents:
  - id: getManagerOrganizations
    intent: List the organizations I belong to
    question: Which Agorapulse organizations does my manager account have access to?
  phrasing_ops: 1
  slug: agorapulse-organization-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: The Profile API from Agorapulse — 1 operation(s) for profile.
  name: Agorapulse Profile API
  phrasing_intents:
  - id: getWorkspaceProfiles
    intent: List social profiles in a workspace
    question: Which social media profiles are connected to my workspace?
  phrasing_ops: 1
  slug: agorapulse-profile-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: The Report API from Agorapulse — 3 operation(s) for report.
  name: Agorapulse Report API
  phrasing_intents:
  - id: getAudience
    intent: Get a profile's audience report
    question: How has my profile's audience and follower count changed over a period?
  - id: getCommunityManagement
    intent: Get a community management report
    question: How quickly and how often did my team respond to comments and messages on a profile?
  - id: getContentReport
    intent: Get a content performance report
    question: Which of my published posts performed best on a profile last month?
  phrasing_ops: 3
  slug: agorapulse-report-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: Publishing simple drafts management
  name: Agorapulse Simple Drafts API
  phrasing_intents:
  - id: save_1
    intent: Create a simple draft post
    question: How do I save a social post as a draft instead of publishing it?
  phrasing_ops: 1
  slug: agorapulse-simple-drafts-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: Publishing simple scheduled and immediate posts management
  name: Agorapulse Simple Scheduling API
  phrasing_intents:
  - id: save_2
    intent: Schedule a post for later
    question: How do I schedule a social post to go out at a set time on several profiles?
  - id: publishNow
    intent: Publish a post immediately
    question: How do I post something right now to my social profiles instead of scheduling it?
  phrasing_ops: 2
  slug: agorapulse-simple-scheduling-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: Studio media upload management
  name: Agorapulse Studio Media API
  phrasing_intents:
  - id: requestUpload
    intent: Get an upload URL for Content Studio media
    question: How do I upload a file into the Content Studio media library?
  phrasing_ops: 1
  slug: agorapulse-studio-media-api
- baseURL: https://api.agorapulse.com
  baseurl_source: declared
  description: The Workspace API from Agorapulse — 1 operation(s) for workspace.
  name: Agorapulse Workspace API
  phrasing_intents:
  - id: getOrganizationWorkspaces
    intent: List the workspaces in an organization
    question: What workspaces exist in my Agorapulse organization?
  phrasing_ops: 1
  slug: agorapulse-workspace-api
artifact_total: 164
asyncapis:
- description: ''
  name: Agorapulse Webhooks
  slug: agorapulse-webhooks
collections:
- collection_type: open
  name: Agorapulse Agorapulse API API
  slug: open-agorapulse-agorapulse-api-api
- collection_type: open
  name: Agorapulse Calendar notes API
  slug: open-agorapulse-calendar-notes-api
- collection_type: open
  name: Agorapulse Competitor API
  slug: open-agorapulse-competitor-api
- collection_type: open
  name: Agorapulse Conversations API
  slug: open-agorapulse-conversations-api
- collection_type: open
  name: Agorapulse Drafts API
  slug: open-agorapulse-drafts-api
- collection_type: open
  name: Agorapulse Groups API
  slug: open-agorapulse-groups-api
- collection_type: open
  name: Agorapulse Health API
  slug: open-agorapulse-health-api
- collection_type: open
  name: Agorapulse Items API
  slug: open-agorapulse-items-api
- collection_type: open
  name: Agorapulse Media API
  slug: open-agorapulse-media-api
- collection_type: open
  name: Agorapulse Organizations API
  slug: open-agorapulse-organizations-api
- collection_type: open
  name: Agorapulse Pinterest boards API
  slug: open-agorapulse-pinterest-boards-api
- collection_type: open
  name: Agorapulse Profiles API
  slug: open-agorapulse-profiles-api
- collection_type: open
  name: Agorapulse Replies API
  slug: open-agorapulse-replies-api
- collection_type: open
  name: Agorapulse Reports API
  slug: open-agorapulse-reports-api
- collection_type: open
  name: Agorapulse Workspaces API
  slug: open-agorapulse-workspaces-api
common:
- group: other
  href: https://artifacts.apis.io/agorapulse/capabilities/agorapulse-capability-edges.yml
  title: Agorapulse Business Capability Map
  type: CapabilityMap
  url: capabilities/agorapulse-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agorapulse/agentic-access/agorapulse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agorapulse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agorapulse/security/agorapulse-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agorapulse-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/agorapulse/security/agorapulse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agorapulse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agorapulse/security/agorapulse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agorapulse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agorapulse/authentication/agorapulse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agorapulse-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.agorapulse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.agorapulse.com/en/collections/10906108-product-updates-and-api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/agorapulse
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agorapulse/
- group: company
  title: ''
  type: Blog
  url: https://www.agorapulse.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agorapulse.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.agorapulse.com/
- group: other
  title: ''
  type: X
  url: https://x.com/agorapulse
- group: commercial
  href: https://artifacts.apis.io/agorapulse/plans/agorapulse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agorapulse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agorapulse/rate-limits/agorapulse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agorapulse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agorapulse/finops/agorapulse-finops.yml
  title: ''
  type: FinOps
  url: finops/agorapulse-finops.yml
- group: agent
  href: https://artifacts.apis.io/agorapulse/mcp/agorapulse-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agorapulse-mcp.yml
- group: build
  href: https://artifacts.apis.io/agorapulse/mcp/agorapulse-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agorapulse-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/agorapulse/packages/agorapulse-packages.yml
  title: ''
  type: Packages
  url: packages/agorapulse-packages.yml
- group: build
  href: https://artifacts.apis.io/agorapulse/packages/agorapulse-packages.yml
  title: ''
  type: SDKs
  url: packages/agorapulse-packages.yml
- group: agent
  href: https://artifacts.apis.io/agorapulse/well-known/agorapulse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agorapulse-well-known.yml
- group: agent
  href: https://artifacts.apis.io/agorapulse/llms/agorapulse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agorapulse-llms.txt
- group: auth
  href: https://artifacts.apis.io/agorapulse/scopes/agorapulse-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agorapulse-scopes.yml
- group: design
  href: https://artifacts.apis.io/agorapulse/conventions/agorapulse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agorapulse-conventions.yml
- group: design
  href: https://artifacts.apis.io/agorapulse/errors/agorapulse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agorapulse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agorapulse/lifecycle/agorapulse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agorapulse-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/agorapulse/changelog/agorapulse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agorapulse-changelog.yml
- group: design
  href: https://artifacts.apis.io/agorapulse/data-model/agorapulse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agorapulse-data-model.yml
- group: design
  href: https://artifacts.apis.io/agorapulse/components/agorapulse-components.yml
  title: ''
  type: Components
  url: components/agorapulse-components.yml
- group: design
  href: https://artifacts.apis.io/agorapulse/conformance/agorapulse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agorapulse-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.agorapulse.com/
- group: auth
  title: ''
  type: Security
  url: https://www.agorapulse.com/security/
- group: design
  href: https://artifacts.apis.io/agorapulse/asyncapi/agorapulse-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agorapulse-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/agorapulse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api.agorapulse.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://support.agorapulse.com/en/articles/12417183-how-to-connect-to-agorapulse-s-open-api
- group: operate
  title: ''
  type: Support
  url: https://support.agorapulse.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.agorapulse.com/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agorapulse.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agorapulse.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/agorapulse/terms/agorapulse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agorapulse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agorapulse/privacy/agorapulse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agorapulse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agorapulse/compliance/agorapulse-compliance.yml
  title: ''
  type: Attestations
  url: compliance/agorapulse-compliance.yml
- group: other
  href: https://artifacts.apis.io/agorapulse/eligibility/agorapulse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agorapulse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/agorapulse/data-license/agorapulse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agorapulse-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.agorapulse.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agorapulse.com/.well-known/agent-skills/index.json
created: '2026-06-13'
description: Agorapulse is a social media management and CRM platform offering a REST API for publishing content, managing inboxes, monitoring social listening, and accessing performance analytics across Facebook, Instagram, LinkedIn, YouTube, TikTok, and Threads.
examples:
- key_count: 3
  name: Health 200 Example
  slug: health-200-example
finops:
- has_sources: true
  method: derived
  name: Agorapulse Finops
  primary_unit: user
  service_category: ''
  slug: agorapulse-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agorapulse.png
json_schemas:
- name: AbstractFacebookType
  property_count: 0
  slug: abstractfacebooktype
- name: AbstractItem
  property_count: 12
  slug: abstractitem
- name: AccountManagerSummary
  property_count: 3
  slug: accountmanagersummary
- name: AccountRole
  property_count: 0
  slug: accountrole
- name: AccountSummary
  property_count: 20
  slug: accountsummary
- name: AccountType
  property_count: 0
  slug: accounttype
- name: AudienceReportByDate
  property_count: 2
  slug: audiencereportbydate
- name: CommunityManagementAction
  property_count: 4
  slug: communitymanagementaction
- name: CommunityManagementByDate
  property_count: 3
  slug: communitymanagementbydate
- name: CommunityManagementInsight
  property_count: 1
  slug: communitymanagementinsight
- name: ContentReportData
  property_count: 7
  slug: contentreportdata
- name: ContentReportInsight_1
  property_count: 1
  slug: contentreportinsight_1
- name: CreateCalendarNoteOpenRequest
  property_count: 6
  slug: createcalendarnoteopenrequest
- name: CreateCalendarNoteOpenResponse
  property_count: 7
  slug: createcalendarnoteopenresponse
- name: CreateReplyRequest
  property_count: 4
  slug: createreplyrequest
- name: CreateSimpleDraftOpenRequest.ProfileScheduling
  property_count: 2
  slug: createsimpledraftopenrequest-profilescheduling
- name: CreateSimpleDraftOpenRequest
  property_count: 6
  slug: createsimpledraftopenrequest
- name: CreateSimpleDraftOpenResponse
  property_count: 1
  slug: createsimpledraftopenresponse
- name: CreateSimpleScheduleOpenRequest.ProfileScheduling
  property_count: 2
  slug: createsimplescheduleopenrequest-profilescheduling
- name: CreateSimpleScheduleOpenRequest
  property_count: 6
  slug: createsimplescheduleopenrequest
- name: CreateSimpleScheduleOpenResponse
  property_count: 1
  slug: createsimplescheduleopenresponse
- name: FacebookAudienceInsight
  property_count: 41
  slug: facebookaudienceinsight
- name: FacebookCommunityManagementAction
  property_count: 1
  slug: facebookcommunitymanagementaction
- name: FacebookContentReportInsight
  property_count: 40
  slug: facebookcontentreportinsight
- name: FacebookType.Metadata.Connections
  property_count: 25
  slug: facebooktype-metadata-connections
- name: FacebookType.Metadata
  property_count: 3
  slug: facebooktype-metadata
- name: FacebookType
  property_count: 3
  slug: facebooktype
- name: GroupOfPosts
  property_count: 5
  slug: groupofposts
- name: GroupOfPostsAction
  property_count: 0
  slug: groupofpostsaction
- name: GroupOfPostsEvent
  property_count: 6
  slug: groupofpostsevent
- name: GroupOfPostsEventType
  property_count: 0
  slug: groupofpostseventtype
- name: GroupOfPostsSummary.ProfileSchedulingSummary
  property_count: 2
  slug: groupofpostssummary-profileschedulingsummary
- name: GroupOfPostsSummary.SchedulingSummary
  property_count: 3
  slug: groupofpostssummary-schedulingsummary
- name: GroupOfPostsSummary
  property_count: 5
  slug: groupofpostssummary
- name: InboxItem
  property_count: 13
  slug: inboxitem
- name: InboxItemAction
  property_count: 0
  slug: inboxitemaction
- name: InboxItemCreator
  property_count: 2
  slug: inboxitemcreator
- name: InboxItemEvent
  property_count: 6
  slug: inboxitemevent
- name: InboxItemEventType
  property_count: 0
  slug: inboxitemeventtype
- name: InboxItemSentiment
  property_count: 0
  slug: inboxitemsentiment
- name: InboxItemType
  property_count: 0
  slug: inboxitemtype
- name: InstagramAudienceInsight
  property_count: 38
  slug: instagramaudienceinsight
- name: InstagramCommunityManagementAction
  property_count: 1
  slug: instagramcommunitymanagementaction
- name: InstagramContentReportInsight
  property_count: 31
  slug: instagramcontentreportinsight
- name: InstagramStoryContentReportInsight
  property_count: 9
  slug: instagramstorycontentreportinsight
- name: ItemCreator
  property_count: 2
  slug: itemcreator
- name: ItemDTO
  property_count: 0
  slug: itemdto
- name: ItemFilterType
  property_count: 0
  slug: itemfiltertype
- name: ItemSentiment
  property_count: 0
  slug: itemsentiment
- name: ItemsSearchResponse
  property_count: 2
  slug: itemssearchresponse
- name: ItemType
  property_count: 0
  slug: itemtype
- name: LinkedinAudienceInsight
  property_count: 39
  slug: linkedinaudienceinsight
- name: LinkedinCommunityManagementAction
  property_count: 1
  slug: linkedincommunitymanagementaction
- name: LinkedinContentReportInsight
  property_count: 32
  slug: linkedincontentreportinsight
- name: ListeningItemAction
  property_count: 0
  slug: listeningitemaction
- name: ListeningItemEvent
  property_count: 6
  slug: listeningitemevent
- name: ListeningItemEventType
  property_count: 0
  slug: listeningitemeventtype
- name: MessagesSearchResponse
  property_count: 2
  slug: messagessearchresponse
- name: NamedFacebookType
  property_count: 1
  slug: namedfacebooktype
- name: Network
  property_count: 0
  slug: network
- name: OpenAudienceInsight
  property_count: 1
  slug: openaudienceinsight
- name: Order
  property_count: 0
  slug: order
- name: OrganizationListResponse
  property_count: 1
  slug: organizationlistresponse
- name: OrganizationResponse
  property_count: 3
  slug: organizationresponse
- name: Post
  property_count: 7
  slug: post
- name: PostAction
  property_count: 0
  slug: postaction
- name: PostStatus
  property_count: 0
  slug: poststatus
- name: PostStatus1
  property_count: 0
  slug: poststatus1
- name: PostType
  property_count: 0
  slug: posttype
- name: Profile
  property_count: 3
  slug: profile
- name: Profile1
  property_count: 3
  slug: profile1
- name: ProfileListResponse
  property_count: 1
  slug: profilelistresponse
- name: ProfileResponse_1
  property_count: 5
  slug: profileresponse_1
- name: PublishingCalendarNoteColor
  property_count: 0
  slug: publishingcalendarnotecolor
- name: PublishingPost
  property_count: 2
  slug: publishingpost
- name: PublishingPostEvent
  property_count: 6
  slug: publishingpostevent
- name: PublishingPostEventType
  property_count: 0
  slug: publishingposteventtype
- name: SearchCalendarNoteOpenRequest
  property_count: 3
  slug: searchcalendarnoteopenrequest
- name: SearchCalendarNoteOpenResponse.CalendarNoteOpenItem
  property_count: 7
  slug: searchcalendarnoteopenresponse-calendarnoteopenitem
- name: SearchCalendarNoteOpenResponse
  property_count: 2
  slug: searchcalendarnoteopenresponse
- name: Service
  property_count: 0
  slug: service
- name: SharedCalendarAccountManagerSummary
  property_count: 5
  slug: sharedcalendaraccountmanagersummary
- name: SharedCalendarAccountManagerSummaryResponse
  property_count: 5
  slug: sharedcalendaraccountmanagersummaryresponse
- name: SharedCalendarAccountSummary
  property_count: 10
  slug: sharedcalendaraccountsummary
- name: SharedCalendarAccountSummaryResponse
  property_count: 9
  slug: sharedcalendaraccountsummaryresponse
- name: SharedCalendarManagerSummary
  property_count: 4
  slug: sharedcalendarmanagersummary
- name: SharedCalendarManagerSummaryResponse
  property_count: 4
  slug: sharedcalendarmanagersummaryresponse
- name: SimplePublishOpenRequest
  property_count: 6
  slug: simplepublishopenrequest
- name: SocialNetworkChannel
  property_count: 0
  slug: socialnetworkchannel
- name: SpecificServiceAccountData
  property_count: 1
  slug: specificserviceaccountdata
- name: StudioMediaUploadOpenRequest
  property_count: 5
  slug: studiomediauploadopenrequest
- name: StudioMediaUploadOpenResponse
  property_count: 6
  slug: studiomediauploadopenresponse
- name: ThreadsAudienceInsight
  property_count: 17
  slug: threadsaudienceinsight
- name: TiktokAudienceInsight
  property_count: 10
  slug: tiktokaudienceinsight
- name: TiktokCommunityManagementAction
  property_count: 1
  slug: tiktokcommunitymanagementaction
- name: TikTokContentReportInsight
  property_count: 14
  slug: tiktokcontentreportinsight
- name: TwitterAudienceInsight
  property_count: 19
  slug: twitteraudienceinsight
- name: TwitterContentReportInsight
  property_count: 7
  slug: twittercontentreportinsight
- name: User
  property_count: 3
  slug: user
- name: WorkspaceListResponse
  property_count: 1
  slug: workspacelistresponse
- name: WorkspaceResponse_1
  property_count: 3
  slug: workspaceresponse_1
- name: YoutubeAudienceInsight
  property_count: 17
  slug: youtubeaudienceinsight
- name: YoutubeCommunityManagementAction
  property_count: 1
  slug: youtubecommunitymanagementaction
- name: YoutubeContentReportInsight
  property_count: 10
  slug: youtubecontentreportinsight
jsonld:
- class_count: 233
  name: Agorapulse Context
  property_count: 104
  slug: agorapulse-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.openmcp.agorapulse.com over HTTP requiring OAuth; 6 tools listed.
  name: Agorapulse MCP Server
  slug: agorapulse
modified: '2026-08-13'
name: Agorapulse
nav: Providers
network: true
overview: 'Agorapulse publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Calendar Notes API, Webhooks API, Competitor API, and 23 more. Tagged areas include Social Media Management, Social Media, CRM, Analytics, and Publishing.


  The Agorapulse catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Agorapulse''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, API reference, getting-started guide, and 41 more developer resources.'
plans:
- name: Agorapulse Plans Pricing
  plan_count: 4
  slug: agorapulse-plans-pricing
- name: Agorapulse Price Estimates
  plan_count: 0
  slug: agorapulse-price-estimates
random_paper: 35
rate_limits:
- limit_count: 1
  name: Agorapulse Rate Limits
  slug: agorapulse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Agorapulse — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: agorapulse-jsonschema-spectral-rules
scopes:
- name: Agorapulse Scopes
  scope_count: 1
  slug: agorapulse-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 68.9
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
    base: 65.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.93
  coverage:
    artifact_dirs: 44
    catalog_earned: 74.3
    catalog_earned_first_party: 20.0
    catalog_gap: 40.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 14.4
    contract_quality: 64.8
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 68.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 60.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: first-party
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
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agorapulse/agorapulse-2026-06-20T170402.png
security:
- kind: authentication
  name: Agorapulse Authentication
  slug: agorapulse-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Agorapulse Domain Security
  slug: agorapulse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agorapulse Vulnerability Disclosure
  slug: agorapulse-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Agorapulse Trust Center
  slug: agorapulse-trust-center
  summary_line: ISO 27001:2022, SOC 2 Type 2, GDPR
skill_count: 4
skills:
- name: Manage Agorapulse calendar notes
  slug: agorapulse-manage-calendar-notes
  url: https://artifacts.apis.io/agorapulse/skills/agorapulse-manage-calendar-notes.md
- name: Pull Agorapulse profile reports
  slug: agorapulse-pull-profile-reports
  url: https://artifacts.apis.io/agorapulse/skills/agorapulse-pull-profile-reports.md
- name: Triage and reply to the Agorapulse inbox
  slug: agorapulse-triage-and-reply-inbox
  url: https://artifacts.apis.io/agorapulse/skills/agorapulse-triage-and-reply-inbox.md
- name: Upload media and stage an Agorapulse draft
  slug: agorapulse-upload-media-and-draft
  url: https://artifacts.apis.io/agorapulse/skills/agorapulse-upload-media-and-draft.md
slug: agorapulse
tags:
- Social Media Management
- Social Media
- CRM
- Analytics
- Publishing
- Inbox Management
- Social Listening
website: https://www.agorapulse.com/
---
