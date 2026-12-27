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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: Google Workspace Agentic Access
  operation_count: 79
  slug: google-workspace-agentic-access
  summary_line: 79 operations · 39 acting
api_count: 12
apis:
- description: Send and read email, manage drafts and labels, and handle mailbox settings.
  name: Gmail API
  slug: gmail
- description: Store and synchronize files across devices, manage file metadata and permissions.
  name: Google Drive API
  slug: drive
- description: Create and manage calendars, events, and attendees.
  name: Google Calendar API
  slug: calendar
- description: Create and manage video conferencing meetings, spaces, recordings, and transcripts.
  name: Google Meet REST API
  slug: meet
- description: Create and edit documents programmatically.
  name: Google Docs API
  slug: docs
- description: Read and write data in Google Sheets.
  name: Google Sheets API
  slug: sheets
- description: Create and modify presentations.
  name: Google Slides API
  slug: slides
- description: Build bots and integrations for Google Chat.
  name: Google Chat API
  slug: chat
- description: View audit and usage reports for a Google Workspace domain including user activity and admin actions.
  name: Admin SDK Reports API
  slug: admin-reports
- description: Create and modify forms and quizzes, retrieve form responses and quiz grades.
  name: Google Forms API
  slug: forms
- description: Search, read, and update Google Tasks content and metadata.
  name: Google Tasks API
  slug: tasks
- description: Manage Google Keep notes including creating, listing, and deleting notes and managing permissions.
  name: Google Keep API
  slug: keep
- description: Manage eDiscovery for your organization including matters, holds, and exports across Google Workspace services.
  name: Google Vault API
  slug: vault
- description: Manage classes, rosters, invitations, and coursework in Google Classroom.
  name: Google Classroom API
  slug: classroom
- description: Read and manage the authenticated user contacts and profiles, and search the directory.
  name: People API
  slug: people
- description: Index non-Google Workspace data and search across all organizational data sources.
  name: Google Cloud Search API
  slug: cloud-search
- description: Retrieve information about changes made to objects within a user Google Drive.
  name: Drive Activity API
  slug: drive-activity
- description: Create and manage labels to organize and classify files in Google Drive.
  name: Drive Labels API
  slug: drive-labels
- description: Manage alerts on issues affecting your Google Workspace domain including security and compliance warnings.
  name: Alert Center API
  slug: alert-center
- description: Update and retrieve settings for existing Google Groups including permissions and access controls.
  name: Groups Settings API
  slug: groups-settings
- description: Migrate shared emails from public folders and distribution lists to Google Groups discussion archives.
  name: Groups Migration API
  slug: groups-migration
- description: Transfer ownership of user data from one user to another within a domain.
  name: Admin SDK Data Transfer API
  slug: data-transfer
- description: Manage Google Workspace and related product licenses for all users of a customer.
  name: Enterprise License Manager API
  slug: license-manager
- description: Perform common reseller functions at scale including placing orders and managing customer subscriptions.
  name: Google Workspace Reseller API
  slug: reseller
- description: Gather statistics on bulk emails sent to Gmail users including spam reports and delivery errors.
  name: Gmail Postmaster Tools API
  slug: postmaster
- description: Manage customer and user license status for Google Workspace Marketplace applications.
  name: Google Workspace Marketplace API
  slug: marketplace
- description: The Google Meet API allows developers to build applications that integrate with Google Meet.
  name: Google Meet API
  slug: google-meet-api
- baseURL: https://cloudidentity.googleapis.com
  baseurl_source: declared
  description: The AllowlistedDomains API from Google Workspace — 2 operation(s) for allowlisteddomains.
  name: Google Workspace Allowlisted Domains API
  phrasing_intents:
  - id: cloudidentity.allowlistedDomains.get
    intent: Get a domain on the allowlist
    question: Is a particular domain on our allowlist?
  - id: cloudidentity.allowlistedDomains.delete
    intent: Remove a domain from the allowlist
    question: How do I take a domain off the allowlist?
  - id: cloudidentity.allowlistedDomains.create
    intent: Add a domain to the allowlist
    question: How do I allow a new domain for my users?
  - id: cloudidentity.allowlistedDomains.list
    intent: List domains on the allowlist
    question: Which domains are on our allowlist?
  phrasing_ops: 4
  slug: google-workspace-allowlisteddomains-api
- baseURL: https://appsmarket.googleapis.com
  baseurl_source: declared
  description: The CustomerLicense API from Google Workspace — 1 operation(s) for customerlicense.
  name: Google Workspace Customer License API
  phrasing_intents:
  - id: appsmarket.customerLicense.get
    intent: Check a customer's license for an app
    question: Has a particular customer been licensed for an app?
  phrasing_ops: 1
  slug: google-workspace-customerlicense-api
- baseURL: https://cloudidentity.googleapis.com
  baseurl_source: declared
  description: The Customers API from Google Workspace — 5 operation(s) for customers.
  name: Google Workspace Customers API
  phrasing_intents:
  - id: cloudidentity.customers.userinvitations.cancel
    intent: Cancel a sent user invitation
    question: How do I withdraw an invitation I already sent to a consumer account?
  - id: cloudidentity.customers.userinvitations.get
    intent: Get a user invitation
    question: What is the current state of a user invitation I sent?
  - id: cloudidentity.customers.userinvitations.isInvitableUser
    intent: Check if an email can receive a user invitation
    question: Is a given consumer account eligible to receive a user invitation?
  - id: cloudidentity.customers.userinvitations.send
    intent: Send a user invitation
    question: How do I invite a consumer account to my customer?
  - id: cloudidentity.customers.userinvitations.list
    intent: List user invitations
    question: Which user invitations have I sent out?
  phrasing_ops: 5
  slug: google-workspace-customers-api
- baseURL: https://cloudidentity.googleapis.com
  baseurl_source: declared
  description: The Devices API from Google Workspace — 13 operation(s) for devices.
  name: Google Workspace Devices API
  phrasing_intents:
  - id: cloudidentity.devices.list
    intent: List company-owned devices
    question: Which company-owned devices are enrolled in Cloud Identity?
  - id: cloudidentity.devices.create
    intent: Enroll a company-owned device
    question: How do I enroll a new company-owned Android phone into Cloud Identity?
  - id: cloudidentity.devices.delete
    intent: Remove a device
    question: How do I remove a device from Cloud Identity?
  - id: cloudidentity.devices.get
    intent: Get a device
    question: What model and OS version does a specific enrolled device have?
  - id: cloudidentity.devices.wipe
    intent: Wipe a device
    question: How do I wipe all data from a lost company-owned phone?
  - id: cloudidentity.devices.cancelWipe
    intent: Cancel a pending device wipe
    question: Can I cancel a device wipe that hasn't started yet?
  - id: cloudidentity.devices.deviceUsers.wipe
    intent: Wipe a user's account on a device
    question: How do I wipe only the work account from a company-owned device?
  - id: cloudidentity.devices.deviceUsers.block
    intent: Block a user from a device
    question: How do I block a user's access to a company-owned device?
  phrasing_ops: 17
  slug: google-workspace-devices-api
- baseURL: https://cloudidentity.googleapis.com
  baseurl_source: declared
  description: The Groups API from Google Workspace — 14 operation(s) for groups.
  name: Google Workspace Groups API
  phrasing_intents:
  - id: cloudidentity.groups.patch
    intent: Update a group's details
    question: How do I rename a group or change its description?
  - id: cloudidentity.groups.delete
    intent: Delete a group
    question: How do I delete a group?
  - id: cloudidentity.groups.get
    intent: Get a group
    question: How do I look up a group's details by its ID?
  - id: cloudidentity.groups.list
    intent: List groups under a parent
    question: Which groups exist under a given parent?
  - id: cloudidentity.groups.create
    intent: Create a group
    question: How do I create a new group?
  - id: cloudidentity.groups.lookup
    intent: Look up a group by its entity key
    question: How do I find the resource name of a group when I only know its email address?
  - id: cloudidentity.groups.getSecuritySettings
    intent: Get a group's security settings
    question: What security settings are configured on a group?
  - id: cloudidentity.groups.updateSecuritySettings
    intent: Update a group's security settings
    question: How do I change who can join a group?
  phrasing_ops: 20
  slug: google-workspace-groups-api
- baseURL: https://cloudidentity.googleapis.com
  baseurl_source: declared
  description: The InboundOidcSsoProfiles API from Google Workspace — 2 operation(s) for inboundoidcssoprofiles.
  name: Google Workspace Inbound Oidc SSO Profiles API
  phrasing_intents:
  - id: cloudidentity.inboundOidcSsoProfiles.delete
    intent: Delete an inbound OIDC SSO profile
    question: How do I remove an inbound OIDC SSO profile?
  - id: cloudidentity.inboundOidcSsoProfiles.get
    intent: Get an inbound OIDC SSO profile
    question: How do I look up an inbound OIDC SSO profile by its ID?
  - id: cloudidentity.inboundOidcSsoProfiles.patch
    intent: Update an inbound OIDC SSO profile
    question: Can I change the relying party settings of an inbound OIDC SSO profile?
  - id: cloudidentity.inboundOidcSsoProfiles.list
    intent: List inbound OIDC SSO profiles
    question: Which inbound OIDC SSO profiles exist for my customer?
  - id: cloudidentity.inboundOidcSsoProfiles.create
    intent: Create an inbound OIDC SSO profile
    question: How do I set up inbound OIDC SSO for my customer?
  phrasing_ops: 5
  slug: google-workspace-inboundoidcssoprofiles-api
- baseURL: https://cloudidentity.googleapis.com
  baseurl_source: declared
  description: The InboundSamlSsoProfiles API from Google Workspace — 5 operation(s) for inboundsamlssoprofiles.
  name: Google Workspace Inbound Saml SSO Profiles API
  phrasing_intents:
  - id: cloudidentity.inboundSamlSsoProfiles.create
    intent: Create an inbound SAML SSO profile
    question: How do I set up inbound SAML single sign-on for my customer?
  - id: cloudidentity.inboundSamlSsoProfiles.list
    intent: List inbound SAML SSO profiles
    question: Which inbound SAML SSO profiles exist for my customer?
  - id: cloudidentity.inboundSamlSsoProfiles.get
    intent: Get an inbound SAML SSO profile
    question: What are the details of one inbound SAML SSO profile?
  - id: cloudidentity.inboundSamlSsoProfiles.delete
    intent: Delete an inbound SAML SSO profile
    question: How do I remove an inbound SAML SSO profile?
  - id: cloudidentity.inboundSamlSsoProfiles.patch
    intent: Update an inbound SAML SSO profile
    question: Can I rotate the identity provider certificate on an inbound SAML profile?
  - id: cloudidentity.inboundSamlSsoProfiles.idpCredentials.get
    intent: Get an inbound SAML IDP credential
    question: What public key certificate is stored for an inbound SAML identity provider credential?
  - id: cloudidentity.inboundSamlSsoProfiles.idpCredentials.delete
    intent: Delete an inbound SAML IDP credential
    question: How do I remove an old identity provider certificate from an inbound SAML profile?
  - id: cloudidentity.inboundSamlSsoProfiles.idpCredentials.add
    intent: Add an IDP credential to an inbound SAML profile
    question: How do I rotate the identity provider certificate on an inbound SAML profile?
  phrasing_ops: 9
  slug: google-workspace-inboundsamlssoprofiles-api
- baseURL: https://cloudidentity.googleapis.com
  baseurl_source: declared
  description: The InboundSsoAssignments API from Google Workspace — 2 operation(s) for inboundssoassignments.
  name: Google Workspace Inbound SSO Assignments API
  phrasing_intents:
  - id: cloudidentity.inboundSsoAssignments.delete
    intent: Delete an inbound SSO assignment
    question: How do I remove an inbound SSO assignment for a group?
  - id: cloudidentity.inboundSsoAssignments.patch
    intent: Update an inbound SSO assignment
    question: How do I change the sign-in behavior of an inbound SSO assignment?
  - id: cloudidentity.inboundSsoAssignments.get
    intent: Get an inbound SSO assignment
    question: How do I read one inbound SSO assignment for a group or org unit?
  - id: cloudidentity.inboundSsoAssignments.list
    intent: List inbound SSO assignments
    question: Which inbound SSO assignments exist for a customer?
  - id: cloudidentity.inboundSsoAssignments.create
    intent: Create an inbound SSO assignment
    question: How do I require SSO for a group of users?
  phrasing_ops: 5
  slug: google-workspace-inboundssoassignments-api
- baseURL: https://workspaceevents.googleapis.com
  baseurl_source: declared
  description: The Operations API from Google Workspace — 1 operation(s) for operations.
  name: Google Workspace Operations API
  phrasing_intents:
  - id: workspaceevents.operations.get
    intent: Check a long-running Workspace Events operation
    question: Has my long-running Workspace Events operation finished?
  phrasing_ops: 1
  slug: google-workspace-operations-api
- baseURL: https://cloudidentity.googleapis.com
  baseurl_source: declared
  description: The Policies API from Google Workspace — 2 operation(s) for policies.
  name: Google Workspace Policies API
  phrasing_intents:
  - id: cloudidentity.policies.get
    intent: Get a Cloud Identity policy
    question: What does a particular Cloud Identity policy contain?
  - id: cloudidentity.policies.delete
    intent: Delete a Cloud Identity policy
    question: How do I remove a Cloud Identity policy?
  - id: cloudidentity.policies.patch
    intent: Update a Cloud Identity policy
    question: Can I change the setting of an existing Cloud Identity policy?
  - id: cloudidentity.policies.list
    intent: List Cloud Identity policies
    question: Which Cloud Identity policies are configured?
  - id: cloudidentity.policies.create
    intent: Create a Cloud Identity policy
    question: How do I create a new Cloud Identity policy?
  phrasing_ops: 5
  slug: google-workspace-policies-api
- baseURL: https://workspaceevents.googleapis.com
  baseurl_source: declared
  description: The Subscriptions API from Google Workspace — 3 operation(s) for subscriptions.
  name: Google Workspace Subscriptions API
  phrasing_intents:
  - id: workspaceevents.subscriptions.create
    intent: Create a Workspace event subscription
    question: How do I subscribe to Workspace events like Drive or Chat?
  - id: workspaceevents.subscriptions.list
    intent: List Workspace event subscriptions
    question: Which Google Workspace event subscriptions are set up?
  - id: workspaceevents.subscriptions.delete
    intent: Delete a Workspace event subscription
    question: How do I stop receiving Workspace events by deleting a subscription?
  - id: workspaceevents.subscriptions.patch
    intent: Update or renew a Workspace event subscription
    question: Can I renew an expiring subscription without recreating it?
  - id: workspaceevents.subscriptions.get
    intent: Get a Workspace event subscription
    question: What events and endpoint does a specific subscription use?
  - id: workspaceevents.subscriptions.reactivate
    intent: Reactivate a suspended Workspace subscription
    question: How do I bring back a subscription that got suspended?
  phrasing_ops: 6
  slug: google-workspace-subscriptions-api
- baseURL: https://appsmarket.googleapis.com
  baseurl_source: declared
  description: The UserLicense API from Google Workspace — 1 operation(s) for userlicense.
  name: Google Workspace User License API
  phrasing_intents:
  - id: appsmarket.userLicense.get
    intent: Check a user's license for an app
    question: Has a given user been licensed to use a Marketplace app?
  phrasing_ops: 1
  slug: google-workspace-userlicense-api
arazzos:
- description: Confirm a user exists, then list every group the user belongs to.
  name: Google Workspace Audit a User's Group Memberships
  slug: google-workspace-audit-user-groups-workflow
- description: Create a group with an email and description, then read it back.
  name: Google Workspace Create a Group
  slug: google-workspace-create-group-workflow
- description: Create an organizational unit, then move a user into it and confirm.
  name: Google Workspace Create an Org Unit and Assign a User
  slug: google-workspace-create-org-unit-and-assign-user-workflow
- description: Move a user out of an org unit, then delete the now-empty unit.
  name: Google Workspace Decommission an Org Unit
  slug: google-workspace-decommission-org-unit-workflow
- description: Look up a user, confirm it exists, then delete the account.
  name: Google Workspace Delete a User Safely
  slug: google-workspace-delete-user-safely-workflow
- description: Search groups by query, branch on a match, then delete the group.
  name: Google Workspace Find and Delete a Group
  slug: google-workspace-find-and-delete-group-workflow
- description: Search users by query, branch on whether a match was found, then patch it.
  name: Google Workspace Find and Update a User
  slug: google-workspace-find-and-update-user-workflow
- description: List all child org units under a path, then read the first one in detail.
  name: Google Workspace Inspect the Org Unit Tree
  slug: google-workspace-inspect-org-unit-tree-workflow
- description: Verify the target org unit exists, then move a user into it and confirm.
  name: Google Workspace Move a User to Another Org Unit
  slug: google-workspace-move-user-org-unit-workflow
- description: Suspend a departing user, sign them out of all sessions, and confirm the state.
  name: Google Workspace Offboard a User
  slug: google-workspace-offboard-user-workflow
- description: Confirm a user exists, grant super admin, then verify the admin flag.
  name: Google Workspace Promote a User to Super Administrator
  slug: google-workspace-promote-user-to-admin-workflow
- description: Create a new user account, place it in an organizational unit, and read it back.
  name: Google Workspace Provision a User
  slug: google-workspace-provision-user-workflow
- description: Read a group, patch its name and description, then confirm the change.
  name: Google Workspace Rename a Group
  slug: google-workspace-rename-group-workflow
- description: Read an org unit, patch its name and description, then confirm.
  name: Google Workspace Rename an Org Unit
  slug: google-workspace-rename-org-unit-workflow
- description: Confirm a user, set a new password forcing change at next login, sign them out.
  name: Google Workspace Reset a User Password
  slug: google-workspace-reset-user-password-workflow
- description: Find a recently deleted user, undelete it into an org unit, and confirm.
  name: Google Workspace Restore a Deleted User
  slug: google-workspace-restore-deleted-user-workflow
artifact_total: 166
collections:
- collection_type: postman
  name: Google Workspace Admin SDK Directory API
  slug: postman-admin-sdk-directory-api
- collection_type: open
  name: Google Workspace Admin SDK Directory API
  slug: open-admin-sdk-directory-api
- collection_type: open
  name: Google Workspace Admin SDK Directory Groups API
  slug: open-google-workspace-groups-api
- collection_type: open
  name: Google Workspace Admin SDK Directory Groups OrgUnits API
  slug: open-google-workspace-orgunits-api
- collection_type: open
  name: Google Workspace Admin SDK Directory Groups Users API
  slug: open-google-workspace-users-api
common:
- group: design
  href: https://artifacts.apis.io/google-workspace/rules/google-workspace-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-workspace-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/rules/google-workspace-rules.yml
  title: ''
  type: Spectral
  url: rules/google-workspace-rules.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/rules/google-workspace-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-workspace-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/json-ld/admin-sdk-directory-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/admin-sdk-directory-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-workspace/vocabulary/google-workspace-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-workspace-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-workspace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/data-model/google-workspace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-workspace-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-workspace/cli/google-workspace-cli.yml
  title: ''
  type: CLI
  url: cli/google-workspace-cli.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/conventions/google-workspace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-workspace-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/lifecycle/google-workspace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-workspace-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/errors/google-workspace-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-workspace-error-codes.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/errors/google-workspace-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-workspace-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/conformance/google-workspace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-workspace-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-workspace/llms/google-workspace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-workspace-llms.txt
- group: build
  href: https://artifacts.apis.io/google-workspace/mcp/google-workspace-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-workspace-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-workspace/mcp/google-workspace-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-workspace-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-workspace/well-known/google-workspace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-workspace-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-workspace/hosts/google-workspace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-workspace-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-workspace/integrations/google-workspace-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-workspace-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-workspace/packages/google-workspace-packages.yml
  title: ''
  type: SDKs
  url: packages/google-workspace-packages.yml
- group: build
  href: https://artifacts.apis.io/google-workspace/packages/google-workspace-packages.yml
  title: ''
  type: Packages
  url: packages/google-workspace-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://workspace.google.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://cloud.google.com/press/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1862456855:1793821621910294
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: commercial
  href: https://artifacts.apis.io/google-workspace/finops/google-workspace-finops.yml
  title: ''
  type: FinOps
  url: finops/google-workspace-finops.yml
- group: operate
  href: https://artifacts.apis.io/google-workspace/rate-limits/google-workspace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-workspace-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-workspace/plans/google-workspace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-workspace-plans-pricing.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: company
  title: ''
  type: Website
  url: https://workspace.google.com/
- group: other
  href: https://artifacts.apis.io/google-workspace/capabilities/google-workspace-capability-edges.yml
  title: Google Workspace Business Capability Map
  type: CapabilityMap
  url: capabilities/google-workspace-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/google-workspace/agentic-access/google-workspace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-workspace-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-workspace/security/google-workspace-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-workspace-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-workspace/security/google-workspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-workspace-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-workspace/authentication/google-workspace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-workspace-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-workspace/scopes/google-workspace-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-workspace-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-workspace/overview
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-audit-user-groups-workflow.yml
  title: Google Workspace Audit a User's Group Memberships
  type: Arazzo
  url: arazzo/google-workspace-audit-user-groups-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-create-group-workflow.yml
  title: Google Workspace Create a Group
  type: Arazzo
  url: arazzo/google-workspace-create-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-create-org-unit-and-assign-user-workflow.yml
  title: Google Workspace Create an Org Unit and Assign a User
  type: Arazzo
  url: arazzo/google-workspace-create-org-unit-and-assign-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-decommission-org-unit-workflow.yml
  title: Google Workspace Decommission an Org Unit
  type: Arazzo
  url: arazzo/google-workspace-decommission-org-unit-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-delete-user-safely-workflow.yml
  title: Google Workspace Delete a User Safely
  type: Arazzo
  url: arazzo/google-workspace-delete-user-safely-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-find-and-delete-group-workflow.yml
  title: Google Workspace Find and Delete a Group
  type: Arazzo
  url: arazzo/google-workspace-find-and-delete-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-find-and-update-user-workflow.yml
  title: Google Workspace Find and Update a User
  type: Arazzo
  url: arazzo/google-workspace-find-and-update-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-inspect-org-unit-tree-workflow.yml
  title: Google Workspace Inspect the Org Unit Tree
  type: Arazzo
  url: arazzo/google-workspace-inspect-org-unit-tree-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-move-user-org-unit-workflow.yml
  title: Google Workspace Move a User to Another Org Unit
  type: Arazzo
  url: arazzo/google-workspace-move-user-org-unit-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-offboard-user-workflow.yml
  title: Google Workspace Offboard a User
  type: Arazzo
  url: arazzo/google-workspace-offboard-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-promote-user-to-admin-workflow.yml
  title: Google Workspace Promote a User to Super Administrator
  type: Arazzo
  url: arazzo/google-workspace-promote-user-to-admin-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-provision-user-workflow.yml
  title: Google Workspace Provision a User
  type: Arazzo
  url: arazzo/google-workspace-provision-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-rename-group-workflow.yml
  title: Google Workspace Rename a Group
  type: Arazzo
  url: arazzo/google-workspace-rename-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-rename-org-unit-workflow.yml
  title: Google Workspace Rename an Org Unit
  type: Arazzo
  url: arazzo/google-workspace-rename-org-unit-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-reset-user-password-workflow.yml
  title: Google Workspace Reset a User Password
  type: Arazzo
  url: arazzo/google-workspace-reset-user-password-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-workspace/arazzo/google-workspace-restore-deleted-user-workflow.yml
  title: Google Workspace Restore a Deleted User
  type: Arazzo
  url: arazzo/google-workspace-restore-deleted-user-workflow.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleworkspace
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/googleworkspace
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/identity/protocols/oauth2
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workspace.google.com/terms/service-terms/
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/workspace
- group: operate
  title: ''
  type: StatusPage
  url: https://www.google.com/appsstatus/dashboard/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/workspace
- group: commercial
  title: ''
  type: Pricing
  url: https://workspace.google.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://workspaceupdates.googleblog.com
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developers.google.com/workspace/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/workspace/guides/get-started
- group: commercial
  href: https://artifacts.apis.io/google-workspace/terms/google-workspace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-workspace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-workspace/privacy/google-workspace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-workspace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-workspace/eligibility/google-workspace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-workspace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-workspace/ai-preferences/google-workspace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-workspace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-workspace/data-license/google-workspace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-workspace-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googleworkspace/cli
created: '2024-01-01'
description: A collection of productivity and collaboration tools from Google including Gmail, Drive, Calendar, Meet, and more.
examples:
- key_count: 1
  name: Admin Sdk Directory Error Example
  slug: admin-sdk-directory-error-example
- key_count: 10
  name: Admin Sdk Directory Group Example
  slug: admin-sdk-directory-group-example
- key_count: 4
  name: Admin Sdk Directory Groups Example
  slug: admin-sdk-directory-groups-example
- key_count: 9
  name: Admin Sdk Directory Org Unit Example
  slug: admin-sdk-directory-org-unit-example
- key_count: 3
  name: Admin Sdk Directory Org Units Example
  slug: admin-sdk-directory-org-units-example
- key_count: 41
  name: Admin Sdk Directory User Example
  slug: admin-sdk-directory-user-example
- key_count: 4
  name: Admin Sdk Directory User Name Example
  slug: admin-sdk-directory-user-name-example
- key_count: 5
  name: Admin Sdk Directory Users Example
  slug: admin-sdk-directory-users-example
features:
- description: Send, receive, and manage email with Gmail API, build chat bots with Chat API, and host video meetings with Meet API.
  name: Email and Communication
- description: Create and edit documents, spreadsheets, presentations, and forms programmatically across Google Workspace apps.
  name: Document Collaboration
- description: Store, sync, and manage files with Drive API including permissions, metadata, labels, and activity tracking.
  name: File Storage and Management
- description: Manage users, groups, organizational units, and devices across a Google Workspace domain with Admin SDK.
  name: Directory and User Management
- description: Create and manage calendars, events, and attendees with automatic conflict detection and resource booking.
  name: Calendar and Scheduling
- description: Monitor security alerts, manage eDiscovery holds, and generate audit reports for compliance requirements.
  name: Security and Compliance
- description: Index and search across Google Workspace and external data sources with Cloud Search API.
  name: Enterprise Search
- description: Manage tasks and notes programmatically with Tasks API and Keep API for productivity workflows.
  name: Task and Note Management
finops:
- has_sources: true
  method: derived
  name: Google Workspace Finops
  primary_unit: user
  service_category: ''
  slug: google-workspace-finops
  template: false
image: https://workspace.google.com/static/img/logo.svg
integrations:
- description: Sync contacts, calendar events, and emails between Google Workspace and Salesforce CRM.
  name: Salesforce
- description: Bridge Google Workspace content and notifications with Slack channels for unified collaboration.
  name: Slack
- description: Interoperability support for document sharing and calendar synchronization with Microsoft Office apps.
  name: Microsoft 365
- description: Link Google Drive files, create documents from Jira issues, and sync calendar events with project timelines.
  name: Jira
- description: Connect Google Workspace apps with thousands of services through Zapier automation workflows.
  name: Zapier
- description: Integrate Google Drive attachments, Calendar events, and Gmail notifications with Asana project management.
  name: Asana
json_schemas:
- name: Error
  property_count: 1
  slug: admin-sdk-directory-error
- name: Group
  property_count: 10
  slug: admin-sdk-directory-group
- name: Groups
  property_count: 4
  slug: admin-sdk-directory-groups
- name: OrgUnit
  property_count: 9
  slug: admin-sdk-directory-org-unit
- name: OrgUnits
  property_count: 3
  slug: admin-sdk-directory-org-units
- name: UserName
  property_count: 4
  slug: admin-sdk-directory-user-name
- name: User
  property_count: 41
  slug: admin-sdk-directory-user
- name: Users
  property_count: 5
  slug: admin-sdk-directory-users
- name: AddIdpCredentialRequest
  property_count: 1
  slug: google-workspace-add-idp-credential-request
- name: AllowlistedDomain
  property_count: 2
  slug: google-workspace-allowlisted-domain
- name: CancelUserInvitationRequest
  property_count: 0
  slug: google-workspace-cancel-user-invitation-request
- name: CheckTransitiveMembershipResponse
  property_count: 1
  slug: google-workspace-check-transitive-membership-response
- name: CustomerLicense
  property_count: 6
  slug: google-workspace-customer-license
- name: Error
  property_count: 1
  slug: google-workspace-error
- name: Event
  property_count: 8
  slug: google-workspace-event
- name: File
  property_count: 6
  slug: google-workspace-file
- name: GoogleAppsCloudidentityDevicesV1ClientState
  property_count: 12
  slug: google-workspace-google-apps-cloudidentity-devices-v1-client-state
- name: GoogleAppsCloudidentityDevicesV1Device
  property_count: 32
  slug: google-workspace-google-apps-cloudidentity-devices-v1-device
- name: GoogleAppsCloudidentityDevicesV1DeviceUser
  property_count: 10
  slug: google-workspace-google-apps-cloudidentity-devices-v1-device-user
- name: GoogleAppsCloudidentityDevicesV1LookupSelfDeviceUsersResponse
  property_count: 3
  slug: google-workspace-google-apps-cloudidentity-devices-v1-lookup-self-device-users-response
- name: GoogleAppsCloudidentityDevicesV1WipeDeviceRequest
  property_count: 2
  slug: google-workspace-google-apps-cloudidentity-devices-v1-wipe-device-request
- name: Group
  property_count: 10
  slug: google-workspace-group
- name: Groups
  property_count: 4
  slug: google-workspace-groups
- name: IdpCredential
  property_count: 4
  slug: google-workspace-idp-credential
- name: InboundOidcSsoProfile
  property_count: 5
  slug: google-workspace-inbound-oidc-sso-profile
- name: InboundSamlSsoProfile
  property_count: 5
  slug: google-workspace-inbound-saml-sso-profile
- name: InboundSsoAssignment
  property_count: 9
  slug: google-workspace-inbound-sso-assignment
- name: IsInvitableUserResponse
  property_count: 1
  slug: google-workspace-is-invitable-user-response
- name: ListAllowlistedDomainsResponse
  property_count: 2
  slug: google-workspace-list-allowlisted-domains-response
- name: ListIdpCredentialsResponse
  property_count: 2
  slug: google-workspace-list-idp-credentials-response
- name: ListInboundOidcSsoProfilesResponse
  property_count: 2
  slug: google-workspace-list-inbound-oidc-sso-profiles-response
- name: ListInboundSamlSsoProfilesResponse
  property_count: 2
  slug: google-workspace-list-inbound-saml-sso-profiles-response
- name: ListInboundSsoAssignmentsResponse
  property_count: 2
  slug: google-workspace-list-inbound-sso-assignments-response
- name: ListPoliciesResponse
  property_count: 2
  slug: google-workspace-list-policies-response
- name: ListSubscriptionsResponse
  property_count: 2
  slug: google-workspace-list-subscriptions-response
- name: ListUserInvitationsResponse
  property_count: 2
  slug: google-workspace-list-user-invitations-response
- name: Membership
  property_count: 7
  slug: google-workspace-membership
- name: Message
  property_count: 4
  slug: google-workspace-message
- name: ModifyMembershipRolesRequest
  property_count: 3
  slug: google-workspace-modify-membership-roles-request
- name: Operation
  property_count: 5
  slug: google-workspace-operation
- name: OrgUnit
  property_count: 9
  slug: google-workspace-orgunit
- name: OrgUnits
  property_count: 3
  slug: google-workspace-orgunits
- name: Policy
  property_count: 5
  slug: google-workspace-policy
- name: ReactivateSubscriptionRequest
  property_count: 0
  slug: google-workspace-reactivate-subscription-request
- name: SearchTransitiveGroupsResponse
  property_count: 2
  slug: google-workspace-search-transitive-groups-response
- name: SendUserInvitationRequest
  property_count: 0
  slug: google-workspace-send-user-invitation-request
- name: Subscription
  property_count: 18
  slug: google-workspace-subscription
- name: UserInvitation
  property_count: 4
  slug: google-workspace-user-invitation
- name: UserLicense
  property_count: 8
  slug: google-workspace-user-license
- name: Google Workspace Admin SDK Directory API Models
  property_count: 0
  slug: google-workspace-user
- name: UserName
  property_count: 4
  slug: google-workspace-username
- name: Users
  property_count: 5
  slug: google-workspace-users
json_structures:
- name: Admin Sdk Directory Error Structure
  property_count: 1
  slug: admin-sdk-directory-error-structure
- name: Admin Sdk Directory Group Structure
  property_count: 10
  slug: admin-sdk-directory-group-structure
- name: Admin Sdk Directory Groups Structure
  property_count: 4
  slug: admin-sdk-directory-groups-structure
- name: Admin Sdk Directory Org Unit Structure
  property_count: 9
  slug: admin-sdk-directory-org-unit-structure
- name: Admin Sdk Directory Org Units Structure
  property_count: 3
  slug: admin-sdk-directory-org-units-structure
- name: Admin Sdk Directory User Name Structure
  property_count: 4
  slug: admin-sdk-directory-user-name-structure
- name: Admin Sdk Directory User Structure
  property_count: 41
  slug: admin-sdk-directory-user-structure
- name: Admin Sdk Directory Users Structure
  property_count: 5
  slug: admin-sdk-directory-users-structure
- name: Google Workspace Structure
  property_count: 0
  slug: google-workspace-structure
jsonld:
- class_count: 0
  name: Admin Sdk Directory Context
  property_count: 0
  slug: admin-sdk-directory-context
- class_count: 0
  name: Google Workspace Context
  property_count: 3
  slug: google-workspace-context
layout: provider
mcp_servers:
- description: Google documents one remote MCP server per Workspace product (Developer Preview). tools/list was probed live on each documented endpoint on 2026-11-04 and answered anonymously; tool calls require OAut
  name: Google Workspace MCP servers
  slug: google-workspace-mcp-servers
modified: '2026-05-19'
name: Google Workspace
nav: Providers
network: true
overview: 'Google Workspace publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Allowlisted Domains API, Customer License API, Customers API, and 36 more. Tagged areas include Calendar, Collaboration, Email, Productivity, and Storage.


  The Google Workspace catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Google Workspace''s developer surface includes CLI, documentation, authentication, developer console, support, pricing, engineering blog, and 64 more developer resources.'
plans:
- name: Google Workspace Plans Pricing
  plan_count: 4
  slug: google-workspace-plans-pricing
- name: Google Workspace Price Estimates
  plan_count: 0
  slug: google-workspace-price-estimates
random_paper: 17
rate_limits:
- limit_count: 4
  name: Google Workspace Rate Limits
  slug: google-workspace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Workspace — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-workspace-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Workspace API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 8
  slug: google-workspace-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Google Workspace API Rules
  rule_count: 18
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 9
  slug: google-workspace-spectral-rules
scopes:
- name: Google Workspace Scopes
  scope_count: 6
  slug: google-workspace-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: exemplar
  composite: 74.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.74
  coverage:
    artifact_dirs: 52
    catalog_earned: 85.0
    catalog_earned_first_party: 24.0
    catalog_gap: 30.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 81.7
    developer_ergonomics: 70.3
    discoverability: 73.3
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 74.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-workspace/google-workspace-2026-06-20T182248.png
security:
- kind: authentication
  name: Google Workspace Authentication
  slug: google-workspace-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Workspace Domain Security
  slug: google-workspace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Workspace Vulnerability Disclosure
  slug: google-workspace-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: provision-directory-user
  slug: google-workspace-provision-directory-user
  url: https://artifacts.apis.io/google-workspace/skills/google-workspace-provision-directory-user.md
- name: schedule-calendar-event
  slug: google-workspace-schedule-calendar-event
  url: https://artifacts.apis.io/google-workspace/skills/google-workspace-schedule-calendar-event.md
- name: send-gmail-message
  slug: google-workspace-send-gmail-message
  url: https://artifacts.apis.io/google-workspace/skills/google-workspace-send-gmail-message.md
slug: google-workspace
tags:
- Calendar
- Collaboration
- Email
- Productivity
- Storage
- Video Conferencing
- Google Workspace
use_cases:
- description: Provision user accounts, assign groups and licenses, and configure organizational units for new employee onboarding.
  name: Automated Onboarding
- description: Automate document creation, approval workflows, and distribution using Docs, Sheets, and Drive APIs.
  name: Document Workflow Automation
- description: Schedule meetings, manage recordings and transcripts, and integrate video conferencing into custom applications.
  name: Meeting Management
- description: Monitor security alerts, audit user activity, and enforce compliance policies across the Google Workspace domain.
  name: Security Monitoring
- description: Automate email campaigns, manage support inboxes, and integrate Gmail with CRM and helpdesk systems.
  name: Customer Communication
website: https://workspace.google.com/
---
