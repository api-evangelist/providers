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
    error_semantics: derived
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: unipile-com Agentic Access
  operation_count: 98
  slug: unipile-com-agentic-access
  summary_line: 98 operations · 43 acting
api_count: 1
apis:
- baseURL: https://api1.unipile.com:13111
  baseurl_source: declared
  description: Accounts management
  name: unipile-com Accounts API
  phrasing_intents:
  - id: AccountsController_listAccounts
    intent: List linked accounts
    question: Which accounts are linked to Unipile?
  - id: AccountsController_createAccount
    intent: Connect an account to Uniple
    question: How do I link my bank account to Uniple for native authentication?
  - id: AccountsController_solveCheckpoint
    intent: Solve a 2FA or OTP checkpoint
    question: How do I enter a 2FA code during native authentication?
  - id: AccountsController_resendCheckpoint
    intent: Resend a checkpoint notification
    question: Can I get the 2FA code again?
  - id: AccountsController_resyncAccount
    intent: Resync an account's messaging data
    question: How do I pull fresh messages from a linked account?
  - id: AccountsController_getAccountById
    intent: Retrieve an account
    question: What are the details of a linked account?
  - id: AccountsController_reconnectAccount
    intent: Reconnect a disconnected account
    question: How do I reconnect an account that was disconnected?
  - id: AccountsController_deleteAccount
    intent: Unlink an account
    question: How do I unlink an account from Unipile?
  phrasing_ops: 11
  slug: unipile-com-accounts-api
- baseURL: https://api1.unipile.com:13111
  baseurl_source: declared
  description: Calendars management
  name: unipile-com Calendars API
  phrasing_intents:
  - id: CalendarsController_listCalendars
    intent: List calendars
    question: Which calendars exist in my account?
  - id: CalendarsController_getCalendar
    intent: Get a calendar
    question: What are the details of one calendar?
  - id: CalendarsController_listCalendarEventsByCalendar
    intent: List events in a calendar
    question: What events are in a given calendar?
  - id: CalendarsController_createCalendarEvent
    intent: Create a calendar event
    question: How do I add a meeting to a calendar?
  - id: CalendarsController_getCalendarEvent
    intent: Get a calendar event
    question: What are the details of one event?
  - id: CalendarsController_editCalendarEvent
    intent: Edit a calendar event
    question: How do I change an event's time or attendees?
  - id: CalendarsController_deleteCalendarEvent
    intent: Delete a calendar event
    question: How do I remove an event from a calendar?
  phrasing_ops: 7
  slug: unipile-com-calendars-api
- baseURL: https://api1.unipile.com:13111
  baseurl_source: declared
  description: Emails management
  name: unipile-com Emails API
  phrasing_intents:
  - id: DraftsController_createDraft
    intent: Create an email draft
    question: How do I draft an email to send later?
  - id: MailsController_listMails
    intent: Search an account's emails
    question: How do I find the emails sent to a particular address?
  - id: MailsController_sendMail
    intent: Send an email
    question: How do I send an email from my account?
  - id: MailsController_listContacts
    intent: List email contacts
    question: What contacts are in my connected email account?
  - id: MailsController_getMail
    intent: Retrieve an email
    question: How do I read the full body of a received email?
  - id: MailsController_deleteMail
    intent: Move an email to Trash
    question: How do I delete an email by moving it to Trash?
  - id: MailsController_updateMail
    intent: Mark an email read or move it
    question: How do I mark an email as unread?
  - id: MailsController_getAttachment
    intent: Download an email attachment
    question: How do I download an attachment from an email?
  phrasing_ops: 10
  slug: unipile-com-emails-api
- baseURL: https://api1.unipile.com:13111
  baseurl_source: declared
  description: Linkedin specific use cases
  name: unipile-com LinkedIn Specific API
  phrasing_intents:
  - id: LinkedinController_getRawData
    intent: Fetch raw data from any LinkedIn endpoint
    question: How do I pull data from a LinkedIn endpoint that isn't supported yet?
  - id: LinkedinController_getCompanyProfile
    intent: Get a company profile by name or ID
    question: How do I look up a company's profile on LinkedIn by its public identifier?
  - id: LinkedinController_getAvailableContracts
    intent: List my LinkedIn contracts
    question: Which Recruiter or Sales Navigator contracts do I have access to?
  - id: LinkedinController_selectContract
    intent: Select a LinkedIn contract
    question: How do I switch which Recruiter contract my account uses?
  - id: LinkedinController_getInmailBalance
    intent: Check my inMail credit balance
    question: How many inMail credits do I have left?
  - id: LinkedinController_getJobPostings
    intent: List my job postings
    question: Which job offers have I posted on LinkedIn?
  - id: LinkedinController_createJobPosting
    intent: Create a job offer draft
    question: How do I create a new job posting draft?
  - id: LinkedinController_getJobApplicant
    intent: Get an applicant to a job posting
    question: What details are on a job applicant who applied to a Classic posting?
  phrasing_ops: 24
  slug: unipile-com-linkedin-specific-api
- baseURL: https://api1.unipile.com:13111
  baseurl_source: declared
  description: Messaging management
  name: unipile-com Messaging API
  phrasing_intents:
  - id: ChatAttendeesController_listAllAttendees
    intent: List all messaging attendees
    question: Who are all the attendees in my messaging account?
  - id: ChatAttendeesController_listChatsByAttendee
    intent: List 1to1 chats for an attendee
    question: Which one-on-one chats has a given attendee been involved in?
  - id: ChatAttendeesController_syncAttendeeHistory
    intent: Resynchronize an attendee's chats
    question: How do I force a chat sync for one attendee?
  - id: ChatAttendeesController_getAttendeeById
    intent: Retrieve a messaging attendee
    question: What are the details of one attendee?
  - id: ChatAttendeesController_getAttendeeProfilePicture
    intent: Download an attendee's profile picture
    question: How do I download a chat attendee's profile photo?
  - id: ChatAttendeesController_listMessagesByAttendee
    intent: List messages an attendee sent or received
    question: Which messages has a given attendee been involved in?
  - id: ChatsController_listAllChats
    intent: List all chats
    question: What chats do I have across all my accounts?
  - id: ChatsController_startNewChat
    intent: Start a chat with attendees
    question: How do I start a new conversation with several attendees?
  phrasing_ops: 23
  slug: unipile-com-messaging-api
- baseURL: https://api1.unipile.com:13111
  baseurl_source: declared
  description: Posts features
  name: unipile-com Posts API
  phrasing_intents:
  - id: PostsController_createPost
    intent: Publish a post
    question: How do I publish a post on LinkedIn through Unipile?
  - id: PostsController_addPostReaction
    intent: React to a post or comment
    question: How do I like a post or comment on LinkedIn?
  - id: PostsController_getPost
    intent: Retrieve a post
    question: How do I fetch the details of a single post?
  - id: PostsController_listAllComments
    intent: List comments on a post
    question: How do I read the comments on a post?
  - id: PostsController_sendComment
    intent: Comment on a post
    question: How do I comment on a post?
  - id: PostsController_listAllReactions
    intent: List reactions on a post
    question: How do I see who reacted to a post?
  phrasing_ops: 6
  slug: unipile-com-posts-api
- baseURL: https://api1.unipile.com:13111
  baseurl_source: declared
  description: Users features
  name: unipile-com Users API
  phrasing_intents:
  - id: UsersController_getFollowers
    intent: List my followers
    question: Who is following me on the connected account?
  - id: UsersController_getFollowing
    intent: List accounts I follow
    question: Which accounts have I followed on the connected account?
  - id: UsersController_addUserByIdentifier
    intent: Send a contact invitation
    question: How do I invite someone to my contacts?
  - id: UsersController_listAllUserInvitationsReceived
    intent: List received connection invitations
    question: Which connection invitations have I received?
  - id: UsersController_handleInvitationReceived
    intent: Accept or decline a connection invitation
    question: How do I accept a connection request from someone?
  - id: UsersController_listAllUserInvitationsSent
    intent: List sent connection invitations
    question: Which invitations have I sent that are still pending?
  - id: UsersController_cancelInvitation
    intent: Cancel a sent invitation
    question: How do I cancel an invitation I sent?
  - id: UsersController_getAccountOwnerProfile
    intent: Get my own profile
    question: What profile information is stored for the connected account owner?
  phrasing_ops: 14
  slug: unipile-com-users-api
- baseURL: https://api1.unipile.com:13111
  baseurl_source: declared
  description: Webhooks management
  name: unipile-com Webhooks API
  phrasing_intents:
  - id: WebhooksController_listWebhooks
    intent: List webhooks
    question: Which webhooks are registered on my account?
  - id: WebhooksController_createWebhook
    intent: Create a webhook
    question: How do I register a new webhook URL for events?
  - id: WebhooksController_deleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  phrasing_ops: 3
  slug: unipile-com-webhooks-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/unipile-com/capabilities/unipile-com-capability-edges.yml
  title: unipile-com Business Capability Map
  type: CapabilityMap
  url: capabilities/unipile-com-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.unipile.com/
- group: agent
  href: https://artifacts.apis.io/unipile-com/agentic-access/unipile-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unipile-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/unipile-com/plans/unipile-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unipile-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unipile-com/rules/unipile-com-rules.yml
  title: ''
  type: Spectral
  url: rules/unipile-com-rules.yml
- group: design
  href: https://artifacts.apis.io/unipile-com/vocabulary/unipile-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unipile-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unipile-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unipile-com/conventions/unipile-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/unipile-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/unipile-com/conventions/unipile-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unipile-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/unipile-com/authentication/unipile-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unipile-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/unipile-com/errors/unipile-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unipile-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unipile-com/conformance/unipile-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unipile-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unipile-com/llms/unipile-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unipile-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/unipile-com/mcp/unipile-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unipile-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unipile-com/well-known/unipile-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unipile-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unipile-com/hosts/unipile-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unipile-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unipile-com/vendors/unipile-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unipile-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/unipile-com/packages/unipile-com-packages.yml
  title: ''
  type: SDKs
  url: packages/unipile-com-packages.yml
- group: build
  href: https://artifacts.apis.io/unipile-com/packages/unipile-com-packages.yml
  title: ''
  type: Packages
  url: packages/unipile-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.unipile.com/mcp/webhooks/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unipile.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.unipile.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.unipile.com/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.unipile.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/unipile-com/security/unipile-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unipile-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unipile.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.unipile.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.unipile.com/v2.0/reference/api-usage
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unipile.com/pricing-api/
- group: company
  title: ''
  type: Blog
  url: https://www.unipile.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.unipile.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unipile.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unipile.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unipile
- group: commercial
  href: https://artifacts.apis.io/unipile-com/terms/unipile-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unipile-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unipile-com/privacy/unipile-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unipile-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unipile-com/eligibility/unipile-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unipile-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/unipile-com/data-license/unipile-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unipile-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unipile/unipile-mcp
created: '2026-10-31'
description: Unipile provides a unified API platform that enables developers to integrate multi-channel messaging services such as LinkedIn, WhatsApp, Instagram, Facebook Messenger, Gmail, and Outlook into their applications. By offering a single REST and real‑time API, Unipile abstracts the complexities of each provider, delivering consistent endpoints, authentication on behalf, and built‑in account protection. The service includes detailed documentation, pricing plans, and a developer portal, and it complies with GDPR and SOC 2 standards.
finops:
- has_sources: true
  method: derived
  name: unipile-com Finops
  primary_unit: ''
  service_category: ''
  slug: unipile-com-finops
  template: true
image: https://www.unipile.com/wp-content/uploads/2026/09/unipile-one-api-multi-channel-messaging-social.png
layout: provider
mcp_servers:
- description: Remote MCP server at developer.unipile.com.
  name: unipile-com MCP Server
  slug: unipile-com-mcp-yml
modified: '2026-10-31'
name: unipile-com
nav: Providers
network: true
overview: 'unipile-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Calendars API, Emails API, and 5 more. Tagged areas include Messaging, Integration, Multi-Channel, and Communications.


  The unipile-com catalog on APIs.io includes 1 Spectral governance ruleset.


  unipile-com''s developer surface includes documentation, authentication, changelog, signup flow, getting-started guide, API reference, pricing, and 32 more developer resources.'
plans:
- name: unipile-com Plans Pricing
  plan_count: 6
  slug: unipile-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: unipile-com API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: unipile-com-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.22
  coverage:
    artifact_dirs: 34
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 54.9
    developer_ergonomics: 50.5
    discoverability: 76.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unipile-com/unipile-com-2026-11-03T145427.png
security:
- kind: authentication
  name: unipile-com Authentication
  slug: unipile-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: unipile-com Domain Security
  slug: unipile-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: list-accounts
  slug: unipile-com-list-accounts
  url: https://artifacts.apis.io/unipile-com/skills/unipile-com-list-accounts.md
slug: unipile-com
tags:
- Messaging
- Integration
- Multi-Channel
- Communications
website: https://unipile.com/
---
