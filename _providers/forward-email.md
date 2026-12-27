---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 1
  name: Forward Email Agentic Access
  operation_count: 76
  slug: forward-email-agentic-access
  summary_line: 76 operations · 47 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Account management endpoints
  name: Forward Email Account API
  phrasing_intents:
  - id: retrieveAccount
    intent: Get my account details
    question: What plan and storage does my account have?
  - id: updateAccount
    intent: Update my account settings
    question: How do I change my account's locale or display name?
  - id: disableApiToken
    intent: Disable my API token
    question: How do I revoke my API token?
  phrasing_ops: 3
  slug: forward-email-account-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Domain alias management endpoints
  name: Forward Email Aliases API
  phrasing_intents:
  - id: postV1DomainsByDomainIdAliasesByAliasIdGeneratePassword
    intent: Generate a password for an alias
    question: How do I get the password for an email alias?
  - id: getV1DomainsByDomainIdAliases
    intent: List a domain's aliases
    question: Which email aliases exist on my domain?
  - id: postV1DomainsByDomainIdAliases
    intent: Create an email alias
    question: How do I create a new forwarding email alias?
  - id: getV1DomainsByDomainIdAliasesByAliasId
    intent: Get an email alias
    question: What recipients and settings does one alias have?
  - id: putV1DomainsByDomainIdAliasesByAliasId
    intent: Update an email alias
    question: How do I change the recipients of an existing alias?
  - id: deleteV1DomainsByDomainIdAliasesByAliasId
    intent: Delete an email alias
    question: How do I delete an email alias I no longer need?
  phrasing_ops: 6
  slug: forward-email-aliases-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Alias calendar events management endpoints (CalDAV) >[!NOTE] > Unlike other API endpoints, these require [Authentication](#description/authentication) "username" equal to the alias username and "passw
  name: Forward Email Calendar Events API
  phrasing_intents:
  - id: listCalendarEvents
    intent: List calendar events
    question: What calendar events are scheduled for my alias?
  - id: createCalendarEvent
    intent: Create a calendar event from iCalendar data
    question: How do I import an iCalendar event into my calendar?
  - id: retrieveCalendarEvent
    intent: Get a calendar event
    question: What are the details of a specific calendar event?
  - id: updateCalendarEvent
    intent: Update a calendar event
    question: How do I change the time or date of an existing calendar event?
  - id: deleteCalendarEvent
    intent: Delete a calendar event
    question: How do I remove an event from my calendar?
  phrasing_ops: 5
  slug: forward-email-calendar-events-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Alias calendars management endpoints (CalDAV) >[!NOTE] > Unlike other API endpoints, these require [Authentication](#description/authentication) "username" equal to the alias username and "password" e
  name: Forward Email Calendars API
  phrasing_intents:
  - id: listCalendars
    intent: List my calendars
    question: Which calendars do I have set up for my alias?
  - id: createCalendar
    intent: Create a calendar
    question: How do I create a new calendar for my alias?
  - id: retrieveCalendar
    intent: Get a calendar
    question: What timezone and color is a specific calendar set to?
  - id: updateCalendar
    intent: Update a calendar
    question: Can I change the timezone or color of an existing calendar?
  - id: deleteCalendar
    intent: Delete a calendar
    question: Does deleting a calendar also remove all the events in it?
  phrasing_ops: 5
  slug: forward-email-calendars-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Alias contacts management endpoints (CardDAV) >[!NOTE] >Unlike other API endpoints, these require Authentication "username" equal to the alias username and "password" equal to the alias generated pass
  name: Forward Email Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: How do I see all the contacts saved for my alias?
  - id: createContact
    intent: Create a contact
    question: How do I add a new contact to my alias?
  - id: retrieveContact
    intent: Get a contact
    question: How do I look up one contact by its ID?
  - id: updateContact
    intent: Update a contact
    question: How do I change an existing contact's details?
  - id: deleteContact
    intent: Delete a contact
    question: How do I permanently remove a contact?
  phrasing_ops: 5
  slug: forward-email-contacts-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: '> [!TIP] > Domain endpoints with a domain''s name <code>/v1/domains/:domain\_name</code> as their endpoint are interchangeable with a domain''s ID <code>:domain\_id</code>. This means you can refer to t'
  name: Forward Email Domains API
  phrasing_intents:
  - id: getV1Domains
    intent: List domains
    question: Which domains have I registered?
  - id: postV1Domains
    intent: Register a domain
    question: How do I register a new domain for email forwarding?
  - id: getV1DomainsByDomainId
    intent: Get a domain's DNS zone file
    question: What DNS records does a domain need to verify?
  - id: putV1DomainsByDomainId
    intent: Update a domain's settings
    question: How do I turn on virus protection for a domain?
  - id: deleteV1DomainsByDomainId
    intent: Delete a domain
    question: How do I remove a domain I no longer use?
  - id: getV1DomainsByDomainIdVerifyRecords
    intent: Verify a domain's DNS records
    question: Are all the DNS records for my domain correct?
  - id: verifySmtpRecords
    intent: Verify a domain's SMTP records
    question: Do the MX, SPF and DKIM records for my domain accept mail?
  - id: testS3Connection
    intent: Test a custom S3 connection for a domain
    question: How do I check that my custom S3 bucket is accessible for a domain?
  phrasing_ops: 13
  slug: forward-email-domains-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Email management endpoints
  name: Forward Email Emails API
  phrasing_intents:
  - id: getV1Emails
    intent: List outbound SMTP emails
    question: Which emails have I sent through Forward via SMTP?
  - id: postV1Emails
    intent: Send an outbound SMTP email
    question: How do I send an email through my domain's SMTP?
  - id: getV1EmailsLimit
    intent: Check my SMTP email limit
    question: What is my current outbound SMTP email limit?
  - id: getV1EmailsById
    intent: Retrieve an outbound SMTP email
    question: How do I read the full headers and body of one sent email?
  - id: deleteV1EmailsById
    intent: Cancel a pending SMTP email
    question: How do I stop an email that hasn't been sent yet?
  phrasing_ops: 5
  slug: forward-email-emails-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Encryption endpoints
  name: Forward Email Encrypt API
  phrasing_intents:
  - id: postV1Encrypt
    intent: Encrypt a TXT record
    question: How do I encrypt a TXT record for a domain?
  phrasing_ops: 1
  slug: forward-email-encrypt-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Alias folders management endpoints (IMAP/POP3) >[!TIP] > Folder endpoints with a folder's path <code>/v1/folders/:path</code> as their endpoint are interchangeable with a folder's ID <code>:id</code>.
  name: Forward Email Folders API
  phrasing_intents:
  - id: listFolders
    intent: List IMAP folders for an alias
    question: What IMAP folders does my alias have?
  - id: createFolder
    intent: Create an IMAP folder
    question: How do I create a new IMAP folder for my alias?
  - id: retrieveFolder
    intent: Get an IMAP folder
    question: How do I look up one folder by its path?
  - id: updateFolder
    intent: Rename an IMAP folder
    question: Can I rename an existing folder?
  - id: deleteFolder
    intent: Delete an IMAP folder
    question: How do I delete a folder?
  phrasing_ops: 5
  slug: forward-email-folders-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Domain invite management endpoints
  name: Forward Email Invites API
  phrasing_intents:
  - id: postV1DomainsByDomainIdInvites
    intent: Invite someone to a domain
    question: How do I add a teammate to my Forward domain?
  - id: deleteV1DomainsByDomainIdInvites
    intent: Revoke a domain invite
    question: How do I withdraw an invitation to a domain?
  - id: getV1DomainsByDomainIdInvitesByToken
    intent: Accept a domain invite
    question: How do I accept an invitation to join a domain?
  phrasing_ops: 3
  slug: forward-email-invites-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Log management endpoints
  name: Forward Email Logs API
  phrasing_intents:
  - id: getV1LogsDownload
    intent: Download delivery logs
    question: How do I get a CSV of my email delivery logs?
  phrasing_ops: 1
  slug: forward-email-logs-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Domain member management endpoints
  name: Forward Email Members API
  phrasing_intents:
  - id: putV1DomainsByDomainIdMembersByMemberId
    intent: Make a domain member an admin
    question: How do I promote a domain member to admin?
  - id: deleteV1DomainsByDomainIdMembersByMemberId
    intent: Remove a domain member
    question: How do I remove someone from my domain?
  phrasing_ops: 2
  slug: forward-email-members-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Alias messages management endpoints (IMAP/POP3) >[!NOTE] > Unlike other API endpoints, these require [Authentication](#description/authentication) "username" equal to the alias username and "password"
  name: Forward Email Messages API
  phrasing_intents:
  - id: listMessages
    intent: List and search messages
    question: How do I find unread messages in a folder?
  - id: createMessage
    intent: Create or append a message to a folder
    question: How do I send a new email into a specific folder?
  - id: retrieveMessage
    intent: Get a message by ID
    question: How do I read a single message's full content?
  - id: updateMessage
    intent: Update a message's flags, labels or folder
    question: How do I mark an existing message as read or flagged?
  - id: deleteMessage
    intent: Permanently delete a message
    question: How do I permanently delete a message so it's gone for good?
  phrasing_ops: 5
  slug: forward-email-messages-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Register and manage push notification tokens for APNs, FCM, UnifiedPush, and Web Push. Tokens are scoped to an alias and used to deliver notifications when the app is backgrounded or closed.
  name: Forward Email Push Tokens API
  phrasing_intents:
  - id: listPushTokens
    intent: List push tokens for an alias
    question: Which devices have registered push tokens for my alias?
  - id: createPushToken
    intent: Register a push token for an alias
    question: How do I register a device so push notifications work?
  - id: removeAllPushTokens
    intent: Remove all push tokens for an alias
    question: How do I clear every registered push token at once?
  - id: removePushToken
    intent: Remove one push token
    question: How do I unregister a single device's push token?
  phrasing_ops: 4
  slug: forward-email-push-tokens-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: Sieve script management endpoints >[!NOTE] > Sieve is a powerful email filtering language defined in RFC 5228. Scripts are executed on incoming mail to automatically organize, filter, and respond to m
  name: Forward Email Sieve Scripts API
  phrasing_intents:
  - id: getV1DomainsByDomainIdAliasesByAliasIdSieve
    intent: List Sieve scripts for an alias
    question: Which Sieve scripts are set up on a particular alias?
  - id: postV1DomainsByDomainIdAliasesByAliasIdSieve
    intent: Create a Sieve script on an alias
    question: How do I filter incoming mail on a specific alias with a Sieve script?
  - id: getV1DomainsByDomainIdAliasesByAliasIdSieveByScriptId
    intent: Get one Sieve script on an alias
    question: What does a specific Sieve script on an alias contain?
  - id: putV1DomainsByDomainIdAliasesByAliasIdSieveByScriptId
    intent: Update a Sieve script on an alias
    question: How do I change the filtering code of an alias's Sieve script?
  - id: deleteV1DomainsByDomainIdAliasesByAliasIdSieveByScriptId
    intent: Delete a Sieve script on an alias
    question: Can I delete a Sieve script from an alias?
  - id: postV1DomainsByDomainIdAliasesByAliasIdSieveByScriptIdActivate
    intent: Activate a Sieve script on an alias
    question: How do I turn on a Sieve script on an alias?
  - id: getV1SieveScripts
    intent: List Sieve scripts for the authenticated alias
    question: Which Sieve scripts are set up on the alias I'm signed in as?
  - id: postV1SieveScripts
    intent: Create a Sieve script for the authenticated alias
    question: How do I filter incoming mail on the alias I'm signed in as?
  phrasing_ops: 12
  slug: forward-email-sieve-scripts-api
- baseURL: https://api.forwardemail.net
  baseurl_source: declared
  description: 'Real-time push notifications via WebSocket. Connect to the /v1/ws endpoint to receive live events. Authentication is optional: authenticated clients receive per-alias events (IMAP, CalDAV, CardDAV) an'
  name: Forward Email WebSockets API
  phrasing_intents:
  - id: websocketNotifications
    intent: Connect to real-time notifications
    question: How do I get real-time push notifications when emails arrive?
  phrasing_ops: 1
  slug: forward-email-websockets-api
artifact_total: 51
asyncapis:
- description: ''
  name: Forward Email Webhooks
  slug: forward-email-webhooks
common:
- group: other
  href: https://artifacts.apis.io/forward-email/capabilities/forward-email-capability-edges.yml
  title: Forward Email Business Capability Map
  type: CapabilityMap
  url: capabilities/forward-email-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/forward-email/agentic-access/forward-email-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forward-email-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/forward-email/plans/forward-email-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forward-email-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/forward-email/rules/forward-email-rules.yml
  title: ''
  type: Spectral
  url: rules/forward-email-rules.yml
- group: design
  href: https://artifacts.apis.io/forward-email/json-ld/forward-email-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/forward-email-context.jsonld
- group: design
  href: https://artifacts.apis.io/forward-email/vocabulary/forward-email-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forward-email-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/forward-email/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/forward-email/asyncapi/forward-email-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/forward-email-webhooks.yml
- group: design
  href: https://artifacts.apis.io/forward-email/data-model/forward-email-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forward-email-data-model.yml
- group: design
  href: https://artifacts.apis.io/forward-email/errors/forward-email-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/forward-email-problem-types.yml
- group: design
  href: https://artifacts.apis.io/forward-email/conformance/forward-email-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forward-email-conformance.yml
- group: agent
  href: https://artifacts.apis.io/forward-email/llms/forward-email-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forward-email-llms.txt
- group: agent
  href: https://artifacts.apis.io/forward-email/mcp/forward-email-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/forward-email-mcp.yml
- group: auth
  href: https://artifacts.apis.io/forward-email/well-known/forward-email-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/forward-email-security.txt
- group: agent
  href: https://artifacts.apis.io/forward-email/well-known/forward-email-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forward-email-well-known.yml
- group: other
  href: https://artifacts.apis.io/forward-email/hosts/forward-email-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forward-email-hosts.yml
- group: build
  href: https://artifacts.apis.io/forward-email/packages/forward-email-packages.yml
  title: ''
  type: SDKs
  url: packages/forward-email-packages.yml
- group: build
  href: https://artifacts.apis.io/forward-email/packages/forward-email-packages.yml
  title: ''
  type: Packages
  url: packages/forward-email-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forwardemail.net/en/terms
- group: operate
  title: ''
  type: Support
  url: https://forwardemail.net/en/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.forwardemail.net/
- group: auth
  title: ''
  type: Security
  url: https://forwardemail.net/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forwardemail.net/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://forwardemail.net/en/press
- group: start
  title: ''
  type: Login
  url: https://forwardemail.net/en/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/isaacs
- group: docs
  title: ''
  type: Documentation
  url: https://forwardemail.net/en/guides
- group: company
  title: ''
  type: Blog
  url: https://forwardemail.net/blog/feed/atom
- group: start
  title: ''
  type: GettingStarted
  url: https://forwardemail.net/en/faq#how-do-i-get-started-and-set-up-email-forwarding
- group: docs
  title: ''
  type: APIReference
  url: https://forwardemail.net/en/email-api
- group: auth
  href: https://artifacts.apis.io/forward-email/authentication/forward-email-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forward-email-authentication.yml
- group: auth
  href: https://artifacts.apis.io/forward-email/security/forward-email-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forward-email-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forward-email/security/forward-email-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forward-email-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forwardemail.net/
- group: commercial
  href: https://artifacts.apis.io/forward-email/terms/forward-email-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forward-email-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forward-email/privacy/forward-email-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forward-email-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/forward-email/eligibility/forward-email-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forward-email-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/forwardemail/skills
created: '2026-10-26'
description: Forward Email provides free email forwarding for custom domains with an open-source, privacy‑focused service. It offers API access to manage domains, aliases, messages, calendars, contacts and webhooks, supports SMTP, IMAP, POP3, CalDAV and CardDAV, and includes features like encrypted SQLite mailboxes, DKIM, SPF, DMARC, and detailed analytics. The platform serves over 1.6 million domains, offers unlimited aliases, and provides SDKs and client apps for desktop, mobile and terminal environments.
finops:
- has_sources: true
  method: derived
  name: Forward Email Finops
  primary_unit: seat
  service_category: ''
  slug: forward-email-finops
  template: false
image: https://forwardemail.net/en/index.png?v=1793035193245
json_schemas:
- name: AliasAccount
  property_count: 18
  slug: forward-email-alias-account
- name: AliasInput
  property_count: 21
  slug: forward-email-alias-input
- name: CalendarEventInput
  property_count: 3
  slug: forward-email-calendar-event-input
- name: CalendarEvent
  property_count: 15
  slug: forward-email-calendar-event
- name: CalendarEventUpdateInput
  property_count: 2
  slug: forward-email-calendar-event-update-input
- name: CalendarInput
  property_count: 6
  slug: forward-email-calendar-input
- name: Calendar
  property_count: 9
  slug: forward-email-calendar
- name: CalendarUpdateInput
  property_count: 5
  slug: forward-email-calendar-update-input
- name: ContactInput
  property_count: 9
  slug: forward-email-contact-input
- name: Contact
  property_count: 11
  slug: forward-email-contact
- name: ContactUpdateInput
  property_count: 7
  slug: forward-email-contact-update-input
- name: Domain
  property_count: 53
  slug: forward-email-domain
- name: FolderInput
  property_count: 1
  slug: forward-email-folder-input
- name: Folder
  property_count: 14
  slug: forward-email-folder
- name: FolderUpdateInput
  property_count: 1
  slug: forward-email-folder-update-input
- name: Invite
  property_count: 1
  slug: forward-email-invite
- name: Member
  property_count: 3
  slug: forward-email-member
- name: Message
  property_count: 32
  slug: forward-email-message
- name: PushTokenDeletion
  property_count: 2
  slug: forward-email-push-token-deletion
- name: PushTokenInput
  property_count: 4
  slug: forward-email-push-token-input
- name: PushToken
  property_count: 11
  slug: forward-email-push-token
- name: SieveScript
  property_count: 9
  slug: forward-email-sieve-script
- name: SMTP
  property_count: 26
  slug: forward-email-smtp
- name: UpdateDomainInput
  property_count: 20
  slug: forward-email-update-domain-input
jsonld:
- class_count: 37
  name: Forward Email Context
  property_count: 216
  slug: forward-email-context
layout: provider
mcp_servers:
- description: ''
  name: Forward Email MCP Server
  slug: forward-email-mcp-yml
modified: '2026-10-26'
name: Forward Email
nav: Providers
network: true
overview: 'Forward Email publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Aliases API, Calendar Events API, and 13 more. Tagged areas include Email Forwarding, Email Hosting, Open Source, and Secure Email.


  The Forward Email catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Forward Email''s developer surface includes support, documentation, engineering blog, getting-started guide, API reference, authentication, and 32 more developer resources.'
plans:
- name: Forward Email Plans Pricing
  plan_count: 4
  slug: forward-email-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Forward Email API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 6
  slug: forward-email-rules
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 59.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.94
  coverage:
    artifact_dirs: 36
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 76.2
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/forward-email/forward-email-2026-11-03T132258.png
security:
- kind: authentication
  name: Forward Email Authentication
  slug: forward-email-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Forward Email Domain Security
  slug: forward-email-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Forward Email Vulnerability Disclosure
  slug: forward-email-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: getting-started
  slug: forward-email-getting_started
  url: https://artifacts.apis.io/forward-email/skills/forward-email-getting_started.md
slug: forward-email
tags:
- Email Forwarding
- Email Hosting
- Open Source
- Secure Email
website: https://forwardemail.net/
---
