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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Microsoft Office 365 Agentic Access
  operation_count: 31
  slug: microsoft-office-365-agentic-access
  summary_line: 31 operations · 17 acting
api_count: 1
apis:
- description: Access to Outlook personal contacts for managing contact information, creating contact folders, and organizing people data.
  name: Outlook Contacts API
  slug: outlook-contacts-api
- description: Access to OneNote notebooks, sections, and pages for creating and managing notes and structured content.
  name: OneNote API
  slug: onenote-api
- description: Read and modify Excel workbooks stored in OneDrive and SharePoint, including managing worksheets, tables, charts, ranges, and sessions.
  name: Excel Workbooks and Charts API
  slug: excel-workbooks-and-charts-api
- description: Manage tasks and task lists across To Do clients, Outlook, and Teams for personal task management and day planning.
  name: Microsoft To Do API
  slug: microsoft-to-do-api
- description: Manage customer bookings, appointment scheduling, business services, and staff information for enterprise and small business owners.
  name: Microsoft Bookings API
  slug: microsoft-bookings-api
- description: Connect security products, services, and partners to streamline security operations and improve threat protection, detection, and response.
  name: Microsoft Graph Security API
  slug: microsoft-graph-security-api
- description: Create and join online meetings, manage call records, and enable cloud communications capabilities for applications.
  name: Microsoft Graph Communications API
  slug: microsoft-graph-communications-api
- description: Platform for building solutions that extend Office applications including Excel, Outlook, Word, PowerPoint, and OneNote using web technologies and the Office JavaScript API.
  name: Office Add-ins Platform
  slug: office-add-ins-platform
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Access and manage Outlook calendar events, calendars, and calendar groups. Supports scheduling, meeting management, and free/busy lookups.
  name: Microsoft Office 365 Calendar API
  phrasing_intents:
  - id: listEvents
    intent: List my calendar events
    question: What meetings are on my calendar this week?
  - id: createEvent
    intent: Create a calendar event
    question: How do I schedule a meeting in my calendar?
  - id: getEvent
    intent: Get a calendar event
    question: What are the details of a specific meeting?
  - id: updateEvent
    intent: Update a calendar event
    question: Can I reschedule an existing meeting?
  - id: deleteEvent
    intent: Delete a calendar event
    question: How do I remove a meeting from my calendar?
  - id: listCalendars
    intent: List my calendars
    question: Which calendars do I have access to?
  - id: getCalendarView
    intent: Get a calendar view for a date range
    question: What events happen between two dates?
  - id: acceptEvent
    intent: Accept a meeting invitation
    question: How do I accept an invitation to a meeting?
  phrasing_ops: 9
  slug: microsoft-office-365-calendar-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage Microsoft 365 groups and security groups. Groups provide shared access to resources such as SharePoint sites, shared mailboxes, Planner plans, OneNote notebooks, and conversations.
  name: Microsoft Office 365 Groups API
  phrasing_intents:
  - id: listGroups
    intent: List groups in the organization
    question: Which Microsoft 365 groups, security groups and distribution groups exist in our organization?
  - id: createGroup
    intent: Create a new group
    question: How do I create a new Microsoft 365 group through the API?
  - id: getGroup
    intent: Get a group's properties
    question: What are the properties of a specific group?
  - id: updateGroup
    intent: Update a group's properties
    question: How do I change a group's description or visibility?
  - id: deleteGroup
    intent: Delete a group
    question: What happens to a Microsoft 365 group when I delete it?
  - id: listGroupMembers
    intent: List a group's members
    question: Who are the members of a particular group?
  - id: addGroupMember
    intent: Add a member to a group
    question: How do I add a user to a Microsoft 365 group?
  - id: removeGroupMember
    intent: Remove a member from a group
    question: How do I remove someone from a group?
  phrasing_ops: 8
  slug: microsoft-office-365-groups-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Access and manage Outlook mail messages, mail folders, and message attachments. Supports reading, creating, sending, replying, forwarding, and organizing email.
  name: Microsoft Office 365 Mail API
  phrasing_intents:
  - id: listMessages
    intent: List messages in the signed-in user's mailbox
    question: How do I read the emails in my mailbox with Microsoft Graph?
  - id: createMessage
    intent: Create a draft email
    question: How do I draft a new email without sending it?
  - id: getMessage
    intent: Get a message
    question: How do I read the full details of one email?
  - id: updateMessage
    intent: Update a message
    question: How do I mark an email as read or change its importance?
  - id: deleteMessage
    intent: Delete a message
    question: How do I delete an email from my mailbox?
  - id: sendMail
    intent: Send an email
    question: How do I send an email from my mailbox?
  - id: listMailFolders
    intent: List mail folders
    question: What mail folders does my mailbox contain?
  - id: listMailFolderMessages
    intent: List messages in a mail folder
    question: How do I read the messages inside a specific folder like Drafts or Deleted Items?
  phrasing_ops: 8
  slug: microsoft-office-365-mail-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage users in Azure Active Directory. Users are the core identity resource representing a person, including their profile, organizational relationships, and access to services.
  name: Microsoft Office 365 Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the directory
    question: How do I list all users in my Office 365 tenant?
  - id: createUser
    intent: Create a new user account
    question: How do I add a new employee to the directory with a password?
  - id: getUser
    intent: Get a user's profile
    question: How do I look up a user's job title and department by their email?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change an existing user's job title or phone number?
  - id: deleteUser
    intent: Delete a user account
    question: How do I remove a former employee's account from the directory?
  - id: getSignedInUser
    intent: Get the signed-in user's profile
    question: How do I get the profile of the user whose token I'm using?
  phrasing_ops: 6
  slug: microsoft-office-365-users-api
- description: Access email, manage folders, send mail, and manage mail settings via Microsoft Graph.
  name: Outlook Mail API
  slug: outlook-mail-api
- description: Access and manage calendar events, meeting requests, and calendar groups.
  name: Outlook Calendar API
  slug: outlook-calendar-api
- description: Access and manage files stored in OneDrive and SharePoint.
  name: OneDrive API
  slug: onedrive-api
- description: Integrate with Microsoft Teams for chat, channels, meetings, and collaboration.
  name: Microsoft Teams API
  slug: microsoft-teams-api
- description: Microsoft-hosted remote Model Context Protocol server (preview) that lets AI agents query Microsoft Entra tenant data in natural language by translating requests into read-only Microsoft Graph API cal
  name: Microsoft MCP Server for Enterprise
  slug: microsoft-mcp-server-for-enterprise
arazzos:
- description: Create an event, read it back to confirm, then delete it from the calendar.
  name: Microsoft Office 365 Cancel Event
  slug: microsoft-office-365-cancel-event-workflow
- description: Create a draft, read it back, then delete it from the mailbox.
  name: Microsoft Office 365 Cleanup Draft Message
  slug: microsoft-office-365-cleanup-draft-message-workflow
- description: Create a Microsoft 365 group, add a member, then list members to confirm.
  name: Microsoft Office 365 Create Group With Members
  slug: microsoft-office-365-create-group-with-members-workflow
- description: Disable a user account, confirm the change, then delete the user.
  name: Microsoft Office 365 Deprovision User
  slug: microsoft-office-365-deprovision-user-workflow
- description: Create a draft message, read it back, then send it from the mailbox.
  name: Microsoft Office 365 Draft and Send Mail
  slug: microsoft-office-365-draft-and-send-mail-workflow
- description: Query a calendar view for a time window, then read the first event found.
  name: Microsoft Office 365 Find Event in Window
  slug: microsoft-office-365-find-event-in-window-workflow
- description: Look up a group by display name and create it only if it does not exist.
  name: Microsoft Office 365 Find or Create Group
  slug: microsoft-office-365-find-or-create-group-workflow
- description: Create a user, then send a welcome email to their new mailbox address.
  name: Microsoft Office 365 Notify New User
  slug: microsoft-office-365-notify-new-user-workflow
- description: Create a user, add them to an existing group, then confirm membership.
  name: Microsoft Office 365 Onboard User to Group
  slug: microsoft-office-365-onboard-user-to-group-workflow
- description: Create a new user, then read it back to confirm provisioning.
  name: Microsoft Office 365 Provision User
  slug: microsoft-office-365-provision-user-workflow
- description: Create an event, patch its start and end times, then read it back.
  name: Microsoft Office 365 Reschedule Event
  slug: microsoft-office-365-reschedule-event-workflow
- description: Read an event, then accept or decline it based on a desired response.
  name: Microsoft Office 365 Respond to Invitation
  slug: microsoft-office-365-respond-to-invitation-workflow
- description: Remove one member from a group, add another, then list members to confirm.
  name: Microsoft Office 365 Rotate Group Member
  slug: microsoft-office-365-rotate-group-member-workflow
- description: Create an event, then accept it on behalf of the signed-in user.
  name: Microsoft Office 365 Schedule and Accept Event
  slug: microsoft-office-365-schedule-and-accept-event-workflow
- description: Create a calendar event, then read it back to confirm the booking.
  name: Microsoft Office 365 Schedule Event
  slug: microsoft-office-365-schedule-event-workflow
- description: Read the latest inbox message, then mark it as read and categorize it.
  name: Microsoft Office 365 Triage Inbox Message
  slug: microsoft-office-365-triage-inbox-message-workflow
- description: Create a draft, patch its subject and body, then send the updated message.
  name: Microsoft Office 365 Update Draft and Send
  slug: microsoft-office-365-update-draft-and-send-workflow
- description: Patch a group's properties, then read it back to verify the change.
  name: Microsoft Office 365 Update Group and Verify
  slug: microsoft-office-365-update-group-and-verify-workflow
- description: Patch a user's profile properties, then read the user back to verify.
  name: Microsoft Office 365 Update User Profile
  slug: microsoft-office-365-update-user-profile-workflow
artifact_total: 272
collections:
- collection_type: postman
  name: Microsoft Office 365 Microsoft Graph API
  slug: postman-microsoft-graph-api
- collection_type: open
  name: Microsoft Office 365 Microsoft Graph API
  slug: open-microsoft-graph-api
- collection_type: open
  name: Microsoft Office 365 Microsoft Graph Calendar API
  slug: open-microsoft-office-365-calendar-api
- collection_type: open
  name: Microsoft Office 365 Microsoft Graph Calendar Groups API
  slug: open-microsoft-office-365-groups-api
- collection_type: open
  name: Microsoft Office 365 Microsoft Graph Calendar Mail API
  slug: open-microsoft-office-365-mail-api
- collection_type: open
  name: Microsoft Office 365 Microsoft Graph Calendar Users API
  slug: open-microsoft-office-365-users-api
common:
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/rules/microsoft-office-365-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-office-365-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/rules/microsoft-office-365-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-office-365-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/rules/microsoft-office-365-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-office-365-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/json-ld/microsoft-graph-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-graph-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/vocabulary/microsoft-office-365-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-office-365-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-office-365/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/data-model/microsoft-office-365-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-office-365-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/conventions/microsoft-office-365-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-office-365-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/lifecycle/microsoft-office-365-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-office-365-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/errors/microsoft-office-365-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-office-365-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/conformance/microsoft-office-365-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-office-365-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-office-365/llms/microsoft-office-365-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-office-365-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-office-365/mcp/microsoft-office-365-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-office-365-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-office-365/mcp/microsoft-office-365-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-office-365-mcp.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-office-365/well-known/microsoft-office-365-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-office-365-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-office-365/well-known/microsoft-office-365-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-office-365-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-office-365/hosts/microsoft-office-365-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-office-365-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-office-365/vendors/microsoft-office-365-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-office-365-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-office-365/packages/microsoft-office-365-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-office-365-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: auth
  href: https://artifacts.apis.io/microsoft-office-365/security/microsoft-office-365-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-office-365-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-office-365/finops/microsoft-office-365-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-office-365-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing
- group: operate
  href: https://artifacts.apis.io/microsoft-office-365/rate-limits/microsoft-office-365-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-office-365-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-office-365/plans/microsoft-office-365-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-office-365-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: other
  href: https://artifacts.apis.io/microsoft-office-365/capabilities/microsoft-office-365-capability-edges.yml
  title: Microsoft Office 365 Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-office-365-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-office-365/agentic-access/microsoft-office-365-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-office-365-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-office-365/security/microsoft-office-365-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-office-365-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-office-365/security/microsoft-office-365-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-office-365-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-office-365/authentication/microsoft-office-365-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-office-365-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-office-365/scopes/microsoft-office-365-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-office-365-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-office-365/overview
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-cancel-event-workflow.yml
  title: Microsoft Office 365 Cancel Event
  type: Arazzo
  url: arazzo/microsoft-office-365-cancel-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-cleanup-draft-message-workflow.yml
  title: Microsoft Office 365 Cleanup Draft Message
  type: Arazzo
  url: arazzo/microsoft-office-365-cleanup-draft-message-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-create-group-with-members-workflow.yml
  title: Microsoft Office 365 Create Group With Members
  type: Arazzo
  url: arazzo/microsoft-office-365-create-group-with-members-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-deprovision-user-workflow.yml
  title: Microsoft Office 365 Deprovision User
  type: Arazzo
  url: arazzo/microsoft-office-365-deprovision-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-draft-and-send-mail-workflow.yml
  title: Microsoft Office 365 Draft and Send Mail
  type: Arazzo
  url: arazzo/microsoft-office-365-draft-and-send-mail-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-find-event-in-window-workflow.yml
  title: Microsoft Office 365 Find Event in Window
  type: Arazzo
  url: arazzo/microsoft-office-365-find-event-in-window-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-find-or-create-group-workflow.yml
  title: Microsoft Office 365 Find or Create Group
  type: Arazzo
  url: arazzo/microsoft-office-365-find-or-create-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-notify-new-user-workflow.yml
  title: Microsoft Office 365 Notify New User
  type: Arazzo
  url: arazzo/microsoft-office-365-notify-new-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-onboard-user-to-group-workflow.yml
  title: Microsoft Office 365 Onboard User to Group
  type: Arazzo
  url: arazzo/microsoft-office-365-onboard-user-to-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-provision-user-workflow.yml
  title: Microsoft Office 365 Provision User
  type: Arazzo
  url: arazzo/microsoft-office-365-provision-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-reschedule-event-workflow.yml
  title: Microsoft Office 365 Reschedule Event
  type: Arazzo
  url: arazzo/microsoft-office-365-reschedule-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-respond-to-invitation-workflow.yml
  title: Microsoft Office 365 Respond to Invitation
  type: Arazzo
  url: arazzo/microsoft-office-365-respond-to-invitation-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-rotate-group-member-workflow.yml
  title: Microsoft Office 365 Rotate Group Member
  type: Arazzo
  url: arazzo/microsoft-office-365-rotate-group-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-schedule-and-accept-event-workflow.yml
  title: Microsoft Office 365 Schedule and Accept Event
  type: Arazzo
  url: arazzo/microsoft-office-365-schedule-and-accept-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-schedule-event-workflow.yml
  title: Microsoft Office 365 Schedule Event
  type: Arazzo
  url: arazzo/microsoft-office-365-schedule-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-triage-inbox-message-workflow.yml
  title: Microsoft Office 365 Triage Inbox Message
  type: Arazzo
  url: arazzo/microsoft-office-365-triage-inbox-message-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-update-draft-and-send-workflow.yml
  title: Microsoft Office 365 Update Draft and Send
  type: Arazzo
  url: arazzo/microsoft-office-365-update-draft-and-send-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-update-group-and-verify-workflow.yml
  title: Microsoft Office 365 Update Group and Verify
  type: Arazzo
  url: arazzo/microsoft-office-365-update-group-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/arazzo/microsoft-office-365-update-user-profile-workflow.yml
  title: Microsoft Office 365 Update User Profile
  type: Arazzo
  url: arazzo/microsoft-office-365-update-user-profile-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/microsoft-365
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us/microsoft-365
- group: operate
  title: ''
  type: StatusPage
  url: https://status.office365.com/
- group: operate
  title: ''
  type: Support
  url: https://developer.microsoft.com/en-us/graph/support
- group: company
  title: ''
  type: Blog
  url: https://developer.microsoft.com/en-us/graph/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoftgraph
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: start
  title: Graph Explorer
  type: Console
  url: https://developer.microsoft.com/en-us/graph/graph-explorer
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/graph/sdks/sdks-overview
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/graph/changelog
- group: operate
  title: What's New
  type: ReleaseNotes
  url: https://learn.microsoft.com/en-us/graph/whats-new-overview
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/graph/auth/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.microsoft.com/en-us/legal/microsoft-apis/terms-of-use
- group: operate
  title: ''
  type: RateLimits
  url: https://learn.microsoft.com/en-us/graph/throttling
- group: docs
  title: Webhooks
  type: Documentation
  url: https://learn.microsoft.com/en-us/graph/change-notifications-delivery-webhooks
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.microsoft.com/en-us/graph/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/graph/api/overview?view=graph-rest-1.0
- group: auth
  title: ''
  type: Compliance
  url: https://learn.microsoft.com/en-us/graph/compliance-concept-overview
- group: design
  href: https://artifacts.apis.io/microsoft-office-365/rules/microsoft-office-365-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/microsoft-office-365-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-office-365/terms/microsoft-office-365-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-office-365-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-office-365/privacy/microsoft-office-365-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-office-365-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-office-365/deprecation/microsoft-office-365-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-office-365-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-office-365/eligibility/microsoft-office-365-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-office-365-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-office-365/data-license/microsoft-office-365-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-office-365-data-license.yml
created: '2024-01-15'
description: Microsoft Office 365 (Microsoft 365) exposes its productivity and collaboration services through Microsoft Graph at graph.microsoft.com, covering Outlook mail, calendar and contacts, OneNote, Excel workbooks, To Do, Teams, users and groups, plus a hosted MCP server for AI agents, with SDKs in nine languages.
examples:
- key_count: 2
  name: Microsoft Graph Assigned License Example
  slug: microsoft-graph-assigned-license-example
- key_count: 1
  name: Microsoft Graph Attendee Example
  slug: microsoft-graph-attendee-example
- key_count: 3
  name: Microsoft Graph Calendar Collection Response Example
  slug: microsoft-graph-calendar-collection-response-example
- key_count: 13
  name: Microsoft Graph Calendar Example
  slug: microsoft-graph-calendar-example
- key_count: 2
  name: Microsoft Graph Date Time Time Zone Example
  slug: microsoft-graph-date-time-time-zone-example
- key_count: 4
  name: Microsoft Graph Directory Object Collection Response Example
  slug: microsoft-graph-directory-object-collection-response-example
- key_count: 3
  name: Microsoft Graph Directory Object Example
  slug: microsoft-graph-directory-object-example
- key_count: 2
  name: Microsoft Graph Email Address Example
  slug: microsoft-graph-email-address-example
- key_count: 4
  name: Microsoft Graph Event Collection Response Example
  slug: microsoft-graph-event-collection-response-example
- key_count: 14
  name: Microsoft Graph Event Create Request Example
  slug: microsoft-graph-event-create-request-example
- key_count: 26
  name: Microsoft Graph Event Example
  slug: microsoft-graph-event-example
- key_count: 11
  name: Microsoft Graph Event Update Request Example
  slug: microsoft-graph-event-update-request-example
- key_count: 1
  name: Microsoft Graph Followup Flag Example
  slug: microsoft-graph-followup-flag-example
- key_count: 4
  name: Microsoft Graph Group Collection Response Example
  slug: microsoft-graph-group-collection-response-example
- key_count: 9
  name: Microsoft Graph Group Create Request Example
  slug: microsoft-graph-group-create-request-example
- key_count: 17
  name: Microsoft Graph Group Example
  slug: microsoft-graph-group-example
- key_count: 5
  name: Microsoft Graph Group Update Request Example
  slug: microsoft-graph-group-update-request-example
- key_count: 2
  name: Microsoft Graph Item Body Example
  slug: microsoft-graph-item-body-example
- key_count: 5
  name: Microsoft Graph Location Example
  slug: microsoft-graph-location-example
- key_count: 3
  name: Microsoft Graph Mail Folder Collection Response Example
  slug: microsoft-graph-mail-folder-collection-response-example
- key_count: 7
  name: Microsoft Graph Mail Folder Example
  slug: microsoft-graph-mail-folder-example
- key_count: 4
  name: Microsoft Graph Message Collection Response Example
  slug: microsoft-graph-message-collection-response-example
- key_count: 9
  name: Microsoft Graph Message Create Request Example
  slug: microsoft-graph-message-create-request-example
- key_count: 24
  name: Microsoft Graph Message Example
  slug: microsoft-graph-message-example
- key_count: 8
  name: Microsoft Graph Message Update Request Example
  slug: microsoft-graph-message-update-request-example
- key_count: 1
  name: Microsoft Graph O Data Error Example
  slug: microsoft-graph-o-data-error-example
- key_count: 3
  name: Microsoft Graph Object Identity Example
  slug: microsoft-graph-object-identity-example
- key_count: 6
  name: Microsoft Graph Online Meeting Info Example
  slug: microsoft-graph-online-meeting-info-example
- key_count: 5
  name: Microsoft Graph Outlook Geo Coordinates Example
  slug: microsoft-graph-outlook-geo-coordinates-example
- key_count: 3
  name: Microsoft Graph Password Profile Example
  slug: microsoft-graph-password-profile-example
- key_count: 0
  name: Microsoft Graph Patterned Recurrence Example
  slug: microsoft-graph-patterned-recurrence-example
- key_count: 5
  name: Microsoft Graph Physical Address Example
  slug: microsoft-graph-physical-address-example
- key_count: 0
  name: Microsoft Graph Recipient Example
  slug: microsoft-graph-recipient-example
- key_count: 7
  name: Microsoft Graph Recurrence Pattern Example
  slug: microsoft-graph-recurrence-pattern-example
- key_count: 5
  name: Microsoft Graph Recurrence Range Example
  slug: microsoft-graph-recurrence-range-example
- key_count: 2
  name: Microsoft Graph Response Status Example
  slug: microsoft-graph-response-status-example
- key_count: 0
  name: Microsoft Graph Time Slot Example
  slug: microsoft-graph-time-slot-example
- key_count: 4
  name: Microsoft Graph User Collection Response Example
  slug: microsoft-graph-user-collection-response-example
- key_count: 11
  name: Microsoft Graph User Create Request Example
  slug: microsoft-graph-user-create-request-example
- key_count: 25
  name: Microsoft Graph User Example
  slug: microsoft-graph-user-example
- key_count: 16
  name: Microsoft Graph User Update Request Example
  slug: microsoft-graph-user-update-request-example
- key_count: 6
  name: Microsoft Office 365 Acceptevent Example
  slug: microsoft-office-365-acceptevent-example
- key_count: 6
  name: Microsoft Office 365 Addgroupmember Example
  slug: microsoft-office-365-addgroupmember-example
- key_count: 6
  name: Microsoft Office 365 Createevent Example
  slug: microsoft-office-365-createevent-example
- key_count: 6
  name: Microsoft Office 365 Creategroup Example
  slug: microsoft-office-365-creategroup-example
- key_count: 6
  name: Microsoft Office 365 Createmessage Example
  slug: microsoft-office-365-createmessage-example
- key_count: 6
  name: Microsoft Office 365 Createuser Example
  slug: microsoft-office-365-createuser-example
- key_count: 6
  name: Microsoft Office 365 Declineevent Example
  slug: microsoft-office-365-declineevent-example
- key_count: 6
  name: Microsoft Office 365 Getcalendarview Example
  slug: microsoft-office-365-getcalendarview-example
- key_count: 6
  name: Microsoft Office 365 Getevent Example
  slug: microsoft-office-365-getevent-example
- key_count: 6
  name: Microsoft Office 365 Getgroup Example
  slug: microsoft-office-365-getgroup-example
- key_count: 6
  name: Microsoft Office 365 Getmessage Example
  slug: microsoft-office-365-getmessage-example
- key_count: 6
  name: Microsoft Office 365 Getsignedinuser Example
  slug: microsoft-office-365-getsignedinuser-example
- key_count: 6
  name: Microsoft Office 365 Getuser Example
  slug: microsoft-office-365-getuser-example
- key_count: 6
  name: Microsoft Office 365 Listcalendars Example
  slug: microsoft-office-365-listcalendars-example
- key_count: 6
  name: Microsoft Office 365 Listevents Example
  slug: microsoft-office-365-listevents-example
- key_count: 6
  name: Microsoft Office 365 Listgroupmembers Example
  slug: microsoft-office-365-listgroupmembers-example
- key_count: 6
  name: Microsoft Office 365 Listgroups Example
  slug: microsoft-office-365-listgroups-example
- key_count: 6
  name: Microsoft Office 365 Listmailfoldermessages Example
  slug: microsoft-office-365-listmailfoldermessages-example
- key_count: 6
  name: Microsoft Office 365 Listmailfolders Example
  slug: microsoft-office-365-listmailfolders-example
- key_count: 6
  name: Microsoft Office 365 Listmessages Example
  slug: microsoft-office-365-listmessages-example
- key_count: 6
  name: Microsoft Office 365 Listusers Example
  slug: microsoft-office-365-listusers-example
- key_count: 6
  name: Microsoft Office 365 Sendmail Example
  slug: microsoft-office-365-sendmail-example
- key_count: 6
  name: Microsoft Office 365 Updateevent Example
  slug: microsoft-office-365-updateevent-example
- key_count: 6
  name: Microsoft Office 365 Updategroup Example
  slug: microsoft-office-365-updategroup-example
- key_count: 6
  name: Microsoft Office 365 Updatemessage Example
  slug: microsoft-office-365-updatemessage-example
- key_count: 6
  name: Microsoft Office 365 Updateuser Example
  slug: microsoft-office-365-updateuser-example
features:
- description: Access Microsoft 365 data through a single REST endpoint at graph.microsoft.com covering mail, calendar, files, users, and groups.
  name: Unified API Endpoint
- description: Subscribe to change notifications via webhooks to receive real-time updates when data changes across Microsoft 365 services.
  name: Real-Time Notifications
- description: Combine multiple API requests into a single HTTP call to reduce network overhead and improve performance.
  name: Batch Requests
- description: Track incremental changes to resources efficiently using delta links without polling entire datasets.
  name: Delta Queries
- description: Read, send, reply, forward, and organize email messages with full attachment and folder support.
  name: Rich Mail Management
- description: Create events, manage calendars, check free/busy availability, and handle meeting responses programmatically.
  name: Calendar and Scheduling
- description: Access OneDrive and SharePoint files with upload, download, sharing, and real-time collaboration capabilities.
  name: File Storage and Sharing
- description: Manage Microsoft Teams channels, messages, tabs, and apps for team communication and collaboration.
  name: Team Collaboration
- description: Create, update, and manage users, groups, and organizational directory resources.
  name: User and Group Management
finops:
- has_sources: true
  method: derived
  name: Microsoft Office 365 Finops
  primary_unit: user
  service_category: ''
  slug: microsoft-office-365-finops
  template: false
integrations:
- description: Integrate with Azure AD for user authentication, authorization, and directory management.
  name: Azure Active Directory
- description: Build bots, tabs, and messaging extensions that integrate with Microsoft Teams collaboration platform.
  name: Microsoft Teams
- description: Connect Microsoft Graph data to Power Automate flows for no-code/low-code automation.
  name: Power Automate
- description: Feed Microsoft 365 data into Power BI dashboards for business intelligence and reporting.
  name: Power BI
- description: Access SharePoint sites, lists, and document libraries for enterprise content management.
  name: SharePoint
- description: Integrate with Outlook mail, calendar, and contacts for personal and shared mailbox management.
  name: Outlook
json_schemas:
- name: AssignedLicense
  property_count: 2
  slug: microsoft-graph-assigned-license
- name: Attendee
  property_count: 1
  slug: microsoft-graph-attendee
- name: CalendarCollectionResponse
  property_count: 3
  slug: microsoft-graph-calendar-collection-response
- name: Calendar
  property_count: 13
  slug: microsoft-graph-calendar
- name: DateTimeTimeZone
  property_count: 2
  slug: microsoft-graph-date-time-time-zone
- name: DirectoryObjectCollectionResponse
  property_count: 4
  slug: microsoft-graph-directory-object-collection-response
- name: DirectoryObject
  property_count: 3
  slug: microsoft-graph-directory-object
- name: EmailAddress
  property_count: 2
  slug: microsoft-graph-email-address
- name: EventCollectionResponse
  property_count: 4
  slug: microsoft-graph-event-collection-response
- name: EventCreateRequest
  property_count: 14
  slug: microsoft-graph-event-create-request
- name: Event
  property_count: 26
  slug: microsoft-graph-event
- name: EventUpdateRequest
  property_count: 11
  slug: microsoft-graph-event-update-request
- name: FollowupFlag
  property_count: 1
  slug: microsoft-graph-followup-flag
- name: GroupCollectionResponse
  property_count: 4
  slug: microsoft-graph-group-collection-response
- name: GroupCreateRequest
  property_count: 9
  slug: microsoft-graph-group-create-request
- name: Group
  property_count: 17
  slug: microsoft-graph-group
- name: GroupUpdateRequest
  property_count: 5
  slug: microsoft-graph-group-update-request
- name: ItemBody
  property_count: 2
  slug: microsoft-graph-item-body
- name: Location
  property_count: 5
  slug: microsoft-graph-location
- name: MailFolderCollectionResponse
  property_count: 3
  slug: microsoft-graph-mail-folder-collection-response
- name: MailFolder
  property_count: 7
  slug: microsoft-graph-mail-folder
- name: MessageCollectionResponse
  property_count: 4
  slug: microsoft-graph-message-collection-response
- name: MessageCreateRequest
  property_count: 9
  slug: microsoft-graph-message-create-request
- name: Message
  property_count: 24
  slug: microsoft-graph-message
- name: MessageUpdateRequest
  property_count: 8
  slug: microsoft-graph-message-update-request
- name: ODataError
  property_count: 1
  slug: microsoft-graph-o-data-error
- name: ObjectIdentity
  property_count: 3
  slug: microsoft-graph-object-identity
- name: OnlineMeetingInfo
  property_count: 6
  slug: microsoft-graph-online-meeting-info
- name: OutlookGeoCoordinates
  property_count: 5
  slug: microsoft-graph-outlook-geo-coordinates
- name: PasswordProfile
  property_count: 3
  slug: microsoft-graph-password-profile
- name: PatternedRecurrence
  property_count: 0
  slug: microsoft-graph-patterned-recurrence
- name: PhysicalAddress
  property_count: 5
  slug: microsoft-graph-physical-address
- name: Recipient
  property_count: 0
  slug: microsoft-graph-recipient
- name: RecurrencePattern
  property_count: 7
  slug: microsoft-graph-recurrence-pattern
- name: RecurrenceRange
  property_count: 5
  slug: microsoft-graph-recurrence-range
- name: ResponseStatus
  property_count: 2
  slug: microsoft-graph-response-status
- name: TimeSlot
  property_count: 0
  slug: microsoft-graph-time-slot
- name: UserCollectionResponse
  property_count: 4
  slug: microsoft-graph-user-collection-response
- name: UserCreateRequest
  property_count: 11
  slug: microsoft-graph-user-create-request
- name: User
  property_count: 25
  slug: microsoft-graph-user
- name: UserUpdateRequest
  property_count: 16
  slug: microsoft-graph-user-update-request
- name: AssignedLicense
  property_count: 2
  slug: microsoft-office-365-assignedlicense
- name: Attendee
  property_count: 4
  slug: microsoft-office-365-attendee
- name: Calendar
  property_count: 14
  slug: microsoft-office-365-calendar
- name: CalendarCollectionResponse
  property_count: 3
  slug: microsoft-office-365-calendarcollectionresponse
- name: DateTimeTimeZone
  property_count: 2
  slug: microsoft-office-365-datetimetimezone
- name: DirectoryObject
  property_count: 3
  slug: microsoft-office-365-directoryobject
- name: DirectoryObjectCollectionResponse
  property_count: 4
  slug: microsoft-office-365-directoryobjectcollectionresponse
- name: EmailAddress
  property_count: 2
  slug: microsoft-office-365-emailaddress
- name: Event
  property_count: 34
  slug: microsoft-office-365-event
- name: EventCollectionResponse
  property_count: 4
  slug: microsoft-office-365-eventcollectionresponse
- name: EventCreateRequest
  property_count: 19
  slug: microsoft-office-365-eventcreaterequest
- name: EventUpdateRequest
  property_count: 16
  slug: microsoft-office-365-eventupdaterequest
- name: FollowupFlag
  property_count: 4
  slug: microsoft-office-365-followupflag
- name: Group
  property_count: 17
  slug: microsoft-office-365-group
- name: GroupCollectionResponse
  property_count: 4
  slug: microsoft-office-365-groupcollectionresponse
- name: GroupCreateRequest
  property_count: 9
  slug: microsoft-office-365-groupcreaterequest
- name: GroupUpdateRequest
  property_count: 5
  slug: microsoft-office-365-groupupdaterequest
- name: ItemBody
  property_count: 2
  slug: microsoft-office-365-itembody
- name: Location
  property_count: 7
  slug: microsoft-office-365-location
- name: MailFolder
  property_count: 7
  slug: microsoft-office-365-mailfolder
- name: MailFolderCollectionResponse
  property_count: 3
  slug: microsoft-office-365-mailfoldercollectionresponse
- name: Message
  property_count: 28
  slug: microsoft-office-365-message
- name: MessageCollectionResponse
  property_count: 4
  slug: microsoft-office-365-messagecollectionresponse
- name: MessageCreateRequest
  property_count: 10
  slug: microsoft-office-365-messagecreaterequest
- name: MessageUpdateRequest
  property_count: 10
  slug: microsoft-office-365-messageupdaterequest
- name: ObjectIdentity
  property_count: 3
  slug: microsoft-office-365-objectidentity
- name: ODataError
  property_count: 1
  slug: microsoft-office-365-odataerror
- name: OnlineMeetingInfo
  property_count: 6
  slug: microsoft-office-365-onlinemeetinginfo
- name: OutlookGeoCoordinates
  property_count: 5
  slug: microsoft-office-365-outlookgeocoordinates
- name: PasswordProfile
  property_count: 3
  slug: microsoft-office-365-passwordprofile
- name: PatternedRecurrence
  property_count: 2
  slug: microsoft-office-365-patternedrecurrence
- name: PhysicalAddress
  property_count: 5
  slug: microsoft-office-365-physicaladdress
- name: Recipient
  property_count: 1
  slug: microsoft-office-365-recipient
- name: RecurrencePattern
  property_count: 7
  slug: microsoft-office-365-recurrencepattern
- name: RecurrenceRange
  property_count: 5
  slug: microsoft-office-365-recurrencerange
- name: ResponseStatus
  property_count: 2
  slug: microsoft-office-365-responsestatus
- name: TimeSlot
  property_count: 2
  slug: microsoft-office-365-timeslot
- name: Microsoft Office 365 User
  property_count: 64
  slug: microsoft-office-365-user
- name: UserCollectionResponse
  property_count: 4
  slug: microsoft-office-365-usercollectionresponse
- name: UserCreateRequest
  property_count: 12
  slug: microsoft-office-365-usercreaterequest
- name: UserUpdateRequest
  property_count: 17
  slug: microsoft-office-365-userupdaterequest
json_structures:
- name: Microsoft Graph Assigned License Structure
  property_count: 2
  slug: microsoft-graph-assigned-license-structure
- name: Microsoft Graph Attendee Structure
  property_count: 1
  slug: microsoft-graph-attendee-structure
- name: Microsoft Graph Calendar Collection Response Structure
  property_count: 3
  slug: microsoft-graph-calendar-collection-response-structure
- name: Microsoft Graph Calendar Structure
  property_count: 13
  slug: microsoft-graph-calendar-structure
- name: Microsoft Graph Date Time Time Zone Structure
  property_count: 2
  slug: microsoft-graph-date-time-time-zone-structure
- name: Microsoft Graph Directory Object Collection Response Structure
  property_count: 4
  slug: microsoft-graph-directory-object-collection-response-structure
- name: Microsoft Graph Directory Object Structure
  property_count: 3
  slug: microsoft-graph-directory-object-structure
- name: Microsoft Graph Email Address Structure
  property_count: 2
  slug: microsoft-graph-email-address-structure
- name: Microsoft Graph Event Collection Response Structure
  property_count: 4
  slug: microsoft-graph-event-collection-response-structure
- name: Microsoft Graph Event Create Request Structure
  property_count: 14
  slug: microsoft-graph-event-create-request-structure
- name: Microsoft Graph Event Structure
  property_count: 26
  slug: microsoft-graph-event-structure
- name: Microsoft Graph Event Update Request Structure
  property_count: 11
  slug: microsoft-graph-event-update-request-structure
- name: Microsoft Graph Followup Flag Structure
  property_count: 1
  slug: microsoft-graph-followup-flag-structure
- name: Microsoft Graph Group Collection Response Structure
  property_count: 4
  slug: microsoft-graph-group-collection-response-structure
- name: Microsoft Graph Group Create Request Structure
  property_count: 9
  slug: microsoft-graph-group-create-request-structure
- name: Microsoft Graph Group Structure
  property_count: 17
  slug: microsoft-graph-group-structure
- name: Microsoft Graph Group Update Request Structure
  property_count: 5
  slug: microsoft-graph-group-update-request-structure
- name: Microsoft Graph Item Body Structure
  property_count: 2
  slug: microsoft-graph-item-body-structure
- name: Microsoft Graph Location Structure
  property_count: 5
  slug: microsoft-graph-location-structure
- name: Microsoft Graph Mail Folder Collection Response Structure
  property_count: 3
  slug: microsoft-graph-mail-folder-collection-response-structure
- name: Microsoft Graph Mail Folder Structure
  property_count: 7
  slug: microsoft-graph-mail-folder-structure
- name: Microsoft Graph Message Collection Response Structure
  property_count: 4
  slug: microsoft-graph-message-collection-response-structure
- name: Microsoft Graph Message Create Request Structure
  property_count: 9
  slug: microsoft-graph-message-create-request-structure
- name: Microsoft Graph Message Structure
  property_count: 24
  slug: microsoft-graph-message-structure
- name: Microsoft Graph Message Update Request Structure
  property_count: 8
  slug: microsoft-graph-message-update-request-structure
- name: Microsoft Graph O Data Error Structure
  property_count: 1
  slug: microsoft-graph-o-data-error-structure
- name: Microsoft Graph Object Identity Structure
  property_count: 3
  slug: microsoft-graph-object-identity-structure
- name: Microsoft Graph Online Meeting Info Structure
  property_count: 6
  slug: microsoft-graph-online-meeting-info-structure
- name: Microsoft Graph Outlook Geo Coordinates Structure
  property_count: 5
  slug: microsoft-graph-outlook-geo-coordinates-structure
- name: Microsoft Graph Password Profile Structure
  property_count: 3
  slug: microsoft-graph-password-profile-structure
- name: Microsoft Graph Patterned Recurrence Structure
  property_count: 0
  slug: microsoft-graph-patterned-recurrence-structure
- name: Microsoft Graph Physical Address Structure
  property_count: 5
  slug: microsoft-graph-physical-address-structure
- name: Microsoft Graph Recipient Structure
  property_count: 0
  slug: microsoft-graph-recipient-structure
- name: Microsoft Graph Recurrence Pattern Structure
  property_count: 7
  slug: microsoft-graph-recurrence-pattern-structure
- name: Microsoft Graph Recurrence Range Structure
  property_count: 5
  slug: microsoft-graph-recurrence-range-structure
- name: Microsoft Graph Response Status Structure
  property_count: 2
  slug: microsoft-graph-response-status-structure
- name: Microsoft Graph Time Slot Structure
  property_count: 0
  slug: microsoft-graph-time-slot-structure
- name: Microsoft Graph User Collection Response Structure
  property_count: 4
  slug: microsoft-graph-user-collection-response-structure
- name: Microsoft Graph User Create Request Structure
  property_count: 11
  slug: microsoft-graph-user-create-request-structure
- name: Microsoft Graph User Structure
  property_count: 25
  slug: microsoft-graph-user-structure
- name: Microsoft Graph User Update Request Structure
  property_count: 16
  slug: microsoft-graph-user-update-request-structure
- name: Microsoft Office 365 Structure
  property_count: 0
  slug: microsoft-office-365-structure
jsonld:
- class_count: 0
  name: Microsoft Graph Context
  property_count: 0
  slug: microsoft-graph-context
- class_count: 0
  name: Microsoft Office 365 Context
  property_count: 10
  slug: microsoft-office-365-context
layout: provider
mcp_servers:
- description: Microsoft-hosted MCP server that translates natural language requests into read-only Microsoft Graph API calls against a Microsoft Entra tenant.
  name: Microsoft MCP Server for Enterprise
  slug: microsoft-mcp-server-for-enterprise
modified: '2026-09-15'
name: Microsoft Office 365
nav: Providers
network: true
overview: 'Microsoft Office 365 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Calendar API, Groups API, Mail API, and 14 more. Tagged areas include Cloud, Collaboration, Enterprise, Microsoft, and Productivity.


  The Microsoft Office 365 catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Microsoft Office 365''s developer surface includes pricing, authentication, support, engineering blog, developer console, changelog, release notes, and 71 more developer resources.'
plans:
- name: Microsoft Office 365 Plans Pricing
  plan_count: 7
  slug: microsoft-office-365-plans-pricing
- name: Microsoft Office 365 Price Estimates
  plan_count: 0
  slug: microsoft-office-365-price-estimates
random_paper: 10
rate_limits:
- limit_count: 0
  name: Microsoft Office 365 Rate Limits
  slug: microsoft-office-365-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Microsoft Office 365 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: microsoft-office-365-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Microsoft Office 365 API Rules
  rule_count: 73
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 6
  slug: microsoft-office-365-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Microsoft Office 365 API Rules
  rule_count: 18
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 9
  slug: microsoft-office-365-spectral-rules
scopes:
- name: Microsoft Office 365 Scopes
  scope_count: 18
  slug: microsoft-office-365-scopes
  summary_line: 18 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 72.4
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
    base: 68.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.38
  coverage:
    artifact_dirs: 47
    catalog_earned: 67.4
    catalog_earned_first_party: 12.0
    catalog_gap: 47.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 79.3
    developer_ergonomics: 72.7
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 72.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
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
screenshot: https://apis.io/screenshots/microsoft-office-365/microsoft-office-365-2026-06-20T185511.png
security:
- kind: authentication
  name: Microsoft Office 365 Authentication
  slug: microsoft-office-365-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Microsoft Office 365 Domain Security
  slug: microsoft-office-365-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Office 365 Vulnerability Disclosure
  slug: microsoft-office-365-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Office 365 Trust Center
  slug: microsoft-office-365-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: manage-group-membership
  slug: microsoft-office-365-manage-group-membership
  url: https://artifacts.apis.io/microsoft-office-365/skills/microsoft-office-365-manage-group-membership.md
- name: schedule-meeting
  slug: microsoft-office-365-schedule-meeting
  url: https://artifacts.apis.io/microsoft-office-365/skills/microsoft-office-365-schedule-meeting.md
- name: send-mail
  slug: microsoft-office-365-send-mail
  url: https://artifacts.apis.io/microsoft-office-365/skills/microsoft-office-365-send-mail.md
slug: microsoft-office-365
tags:
- Cloud
- Collaboration
- Enterprise
- Microsoft
- Productivity
use_cases:
- description: Build applications that integrate email, calendar, and file management into unified productivity workflows.
  name: Enterprise Productivity Integration
- description: Generate automated reports by pulling data from mail, calendar, and user profiles across the organization.
  name: Automated Reporting
- description: Manage user provisioning, group membership, and directory synchronization for enterprise identity workflows.
  name: Identity and Access Management
- description: Automate team notifications, channel management, and messaging workflows across Microsoft Teams.
  name: Team Communication Automation
- description: Enable multi-user document editing, sharing, and version tracking through OneDrive and SharePoint APIs.
  name: Document Collaboration
website: https://www.microsoft.com/
---
