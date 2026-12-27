---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 220
  human_in_the_loop: 5
  name: samva-dev Agentic Access
  operation_count: 376
  slug: samva-dev-agentic-access
  summary_line: 376 operations · 220 acting · 5 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Agents that answer conversations on your mailbox endpoints, with a draft, published versions, and rules for supervision, hours, and staff takeover
  name: samva-dev Agents API
  phrasing_intents:
  - id: agents.list
    intent: List my agents
    question: Which agents can I reach in Samva?
  - id: agents.create
    intent: Create an agent
    question: How do I create an agent that answers on my own endpoints?
  - id: agents.get
    intent: Get an agent with its draft
    question: What does my agent's current draft say?
  - id: agents.update
    intent: Rename an agent
    question: How do I rename an existing agent?
  - id: agents.remove
    intent: Delete an agent
    question: Can I delete an agent and its published versions?
  - id: agents.replaceDraft
    intent: Replace an agent's draft
    question: How do I replace an agent's draft without publishing it?
  - id: agents.publish
    intent: Publish an agent's draft
    question: How do I publish an agent's draft so it answers conversations?
  - id: agents.listVersions
    intent: List an agent's published versions
    question: Which versions of an agent have been published?
  phrasing_ops: 9
  slug: samva-dev-agents-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Messaging analytics, channel stats, and data export. Every date range is half-open — `after` inclusive, `before` exclusive — and may span at most 366 days. Both bounds are absolute ISO-8601 instants c
  name: samva-dev Analytics API
  phrasing_intents:
  - id: analytics.getStats
    intent: Get message volume by day, week or month
    question: How many messages did my app send each day last month?
  - id: analytics.getChannelStats
    intent: Get channel delivery performance
    question: What's my email channel open and click rate for last month?
  - id: analytics.getTopContacts
    intent: List contacts with the most messages
    question: Who are the top contacts my app has sent the most messages to?
  - id: analytics.getHourlyDistribution
    intent: Get message volume by hour of day
    question: When do my messages get sent most often each day?
  - id: analytics.getDeliveryMetrics
    intent: Get delivery rates and average delivery time
    question: What percentage of my messages were delivered, failed or are still pending?
  - id: analytics.exportData
    intent: Export messaging analytics as CSV or JSON
    question: Can I download all my messages accepted in a date range as a CSV?
  phrasing_ops: 6
  slug: samva-dev-analytics-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: API key management, rotation, and usage statistics
  name: samva-dev API Keys API
  phrasing_intents:
  - id: apiKeys.create
    intent: Create an API key
    question: How do I create a new API key for my organization?
  - id: apiKeys.list
    intent: List API keys
    question: Which API keys does my organization have?
  - id: apiKeys.get
    intent: Get an API key
    question: What access does a particular API key have?
  - id: apiKeys.update
    intent: Update an API key
    question: Can I rename an existing API key?
  - id: apiKeys.revoke
    intent: Revoke an API key
    question: Can I deactivate an API key so it stops authenticating?
  - id: apiKeys.rotate
    intent: Rotate an API key
    question: How do I rotate an API key and get a new secret?
  - id: apiKeys.getStats
    intent: Get send statistics for an API key
    question: How many emails has a given API key sent?
  - id: apiKeys.getActivity
    intent: List sends attributed to an API key
    question: What emails have been sent under a particular API key?
  phrasing_ops: 8
  slug: samva-dev-api-keys-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Email attachment metadata and secure download URLs
  name: samva-dev Attachments API
  phrasing_intents:
  - id: attachments.getById
    intent: Get an attachment's metadata
    question: What filename, type and size does an attachment have?
  - id: attachments.remove
    intent: Delete an attachment
    question: How do I delete an attachment?
  - id: attachments.list
    intent: List the attachments of a message
    question: Which attachments belong to a message?
  - id: attachments.downloadUrl
    intent: Get a presigned download URL for an attachment
    question: How do I download an attachment?
  phrasing_ops: 4
  slug: samva-dev-attachments-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Brand themes, logos and footers that templates import with `samva:brand`.
  name: samva-dev Brands API
  phrasing_intents:
  - id: brands.list
    intent: List email brands
    question: Which email brands does my organization have?
  - id: brands.create
    intent: Create an email brand
    question: How do I add a new brand to my organization?
  - id: brands.get
    intent: Get an email brand
    question: What CSS and footer does a particular brand use?
  - id: brands.update
    intent: Update an email brand
    question: Can I change the CSS of an existing brand?
  - id: brands.remove
    intent: Delete an email brand
    question: Can I delete a brand that domains still send from?
  - id: brands.setDefault
    intent: Make a brand the default
    question: How do I make a brand the default for domains without one?
  phrasing_ops: 6
  slug: samva-dev-brands-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Campaign drafts and scheduled campaign runs
  name: samva-dev Campaigns API
  phrasing_intents:
  - id: campaigns.preview
    intent: Preview a campaign email before sending
    question: How do I see what a campaign email will look like to a contact?
  - id: campaigns.sendTest
    intent: Send a test of a campaign to my own email
    question: How do I send a test of a campaign to my own email address?
  - id: campaigns.create
    intent: Create an email campaign draft
    question: How do I create a new email campaign draft?
  - id: campaigns.list
    intent: List email campaigns
    question: Which email campaigns have I created?
  - id: campaigns.get
    intent: Get an email campaign
    question: What content and audience does a specific campaign have?
  - id: campaigns.update
    intent: Update an email campaign draft
    question: Can I change the content of a campaign draft?
  - id: campaigns.archive
    intent: Archive an email campaign draft
    question: How do I archive a campaign draft so it can't be scheduled?
  - id: campaigns.scheduleRun
    intent: Schedule a campaign run
    question: How do I send a campaign at a specific time?
  phrasing_ops: 15
  slug: samva-dev-campaigns-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: A contact's custom and lifecycle event timeline
  name: samva-dev Contact events API
  phrasing_intents:
  - id: contactEvents.listEvents
    intent: List events for a contact
    question: What events have happened for a contact, newest first?
  phrasing_ops: 1
  slug: samva-dev-contact-events-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Segment management — static and dynamic groups with membership operations
  name: samva-dev Contact Groups API
  phrasing_intents:
  - id: contactGroups.list
    intent: List contact groups
    question: Which contact groups exist in my organization?
  - id: contactGroups.create
    intent: Create a contact group
    question: How do I create a static contact group?
  - id: contactGroups.getById
    intent: Get a contact group
    question: What are the details of one contact group?
  - id: contactGroups.update
    intent: Update a contact group
    question: Can I rename an existing contact group?
  - id: contactGroups.remove
    intent: Delete a contact group
    question: How do I permanently delete a contact group?
  - id: contactGroups.addMembers
    intent: Add contacts to a contact group
    question: How do I add contacts to a contact group?
  - id: contactGroups.removeMembers
    intent: Remove contacts from a contact group
    question: How do I take contacts out of a contact group?
  - id: contactGroups.getMembers
    intent: List a contact group's members
    question: Who are the members of a contact group?
  phrasing_ops: 10
  slug: samva-dev-contact-groups-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Contact CRUD, bulk operations, engagement metrics, and activity timeline
  name: samva-dev Contacts API
  phrasing_intents:
  - id: contacts.list
    intent: List contacts
    question: How do I list all the contacts in my organization?
  - id: contacts.create
    intent: Create a contact
    question: How do I add a new person to my contact list?
  - id: contacts.find
    intent: Find a contact by email or phone
    question: How do I look up a contact by their email address?
  - id: contacts.findOrCreate
    intent: Find or create a contact
    question: How do I create a contact only if it doesn't already exist?
  - id: contacts.get
    intent: Get a contact
    question: How do I see the identities, profile and tags of one contact?
  - id: contacts.update
    intent: Update a contact's name or status
    question: How do I change a contact's name or status?
  - id: contacts.remove
    intent: Delete a contact
    question: How do I permanently delete a contact?
  - id: contacts.addIdentity
    intent: Add an email or phone to a contact
    question: How do I add another email address to a contact?
  phrasing_ops: 22
  slug: samva-dev-contacts-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Create, update, and list conversations with your contacts.
  name: samva-dev Conversations API
  phrasing_intents:
  - id: conversations.list
    intent: List conversations
    question: Which conversations are open or resolved right now?
  - id: conversations.create
    intent: Start a conversation
    question: How do I open a new conversation with a customer?
  - id: conversations.getById
    intent: Get a conversation
    question: Who are the contacts in a particular conversation?
  - id: conversations.update
    intent: Update a conversation
    question: Can I change the status or priority of an existing conversation?
  - id: conversations.listMessages
    intent: List a conversation's messages
    question: What messages have been sent in a conversation?
  - id: conversations.addTags
    intent: Add tags to a conversation
    question: Can I tag an existing conversation?
  - id: conversations.removeTags
    intent: Remove tags from a conversation
    question: Can I remove tags from a conversation?
  - id: conversations.addCategories
    intent: Add categories to a conversation
    question: Can I categorize an existing conversation?
  phrasing_ops: 13
  slug: samva-dev-conversations-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Custom field definitions for contact metadata
  name: samva-dev Custom Fields API
  phrasing_intents:
  - id: customFields.list
    intent: List custom fields
    question: What custom fields are defined for my organization?
  - id: customFields.create
    intent: Create a custom field
    question: How do I add a custom field to my organization?
  - id: customFields.update
    intent: Update a custom field
    question: How do I rename an existing custom field?
  - id: customFields.remove
    intent: Delete a custom field
    question: How do I permanently remove a custom field?
  phrasing_ops: 4
  slug: samva-dev-custom-fields-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Unified email domain for sending, domains, templates, threads, catch-all, blocking, forwarding, and onboarding
  name: samva-dev Email API
  phrasing_intents:
  - id: email.getOnboardingReview
    intent: Check email onboarding review status
    question: Has my organization's email onboarding review been decided yet?
  - id: email.reapplyOnboardingReview
    intent: Resubmit for email onboarding review
    question: Can I resubmit my organization for email review after it was rejected?
  - id: email.respondToOnboardingInformationRequest
    intent: Respond to an email onboarding information request
    question: How do I answer an email review information request with evidence?
  - id: email.getTrackingDefaults
    intent: Get email open and click tracking defaults
    question: Are open and click tracking turned on for my organization by default?
  - id: email.updateTrackingDefaults
    intent: Update email open and click tracking defaults
    question: How do I turn off open tracking for my organization?
  - id: email.getRecipientTrackingPreference
    intent: Check a recipient's email tracking preference
    question: Has a particular recipient opted out of email open tracking?
  - id: email.updateRecipientTrackingPreference
    intent: Opt a recipient in or out of email tracking
    question: How do I opt a recipient out of open and click tracking?
  - id: email.addDomain
    intent: Register a sending domain
    question: How do I register a new domain for sending email?
  phrasing_ops: 62
  slug: samva-dev-email-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Custom contact event ingestion
  name: samva-dev Events API
  phrasing_intents:
  - id: events.create
    intent: Record a custom contact event
    question: How do I record a custom event for a contact?
  - id: events.batch
    intent: Record several contact events at once
    question: Can I send a batch of contact events in one request?
  phrasing_ops: 2
  slug: samva-dev-events-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Extension versions installed into the organization, each acting as its own principal
  name: samva-dev Extension installations API
  phrasing_intents:
  - id: extensionInstallations.list
    intent: List installed extensions
    question: Which extensions are installed on my organization?
  - id: extensionInstallations.install
    intent: Install an extension
    question: How do I install a published extension with a webhook?
  - id: extensionInstallations.get
    intent: Get an extension installation
    question: What permissions and scope does an installed extension have?
  - id: extensionInstallations.uninstall
    intent: Uninstall an extension
    question: How do I remove an extension installation and its webhook?
  - id: extensionInstallations.upgrade
    intent: Upgrade or roll back an extension
    question: How do I roll an extension back to an older version?
  - id: extensionInstallations.disable
    intent: Disable an extension installation
    question: How do I stop an extension from processing events right away?
  - id: extensionInstallations.enable
    intent: Re-enable a disabled extension
    question: How do I turn a disabled extension back on?
  - id: extensionInstallations.listRuns
    intent: List a hosted installation's runs
    question: What runs has my hosted extension installation completed?
  phrasing_ops: 9
  slug: samva-dev-extension-installations-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Code that receives mailbox events and acts through the mailbox API
  name: samva-dev Extensions API
  phrasing_intents:
  - id: extensions.list
    intent: List published email extensions
    question: Which email extensions has my organization published?
  - id: extensions.publish
    intent: Publish a new version of an email extension
    question: How do I publish a new version of an email extension?
  - id: extensions.get
    intent: Get an email extension
    question: What is published about a particular email extension?
  - id: extensions.listVersions
    intent: List an extension's published versions
    question: Which versions of an extension have been published?
  - id: extensions.getVersion
    intent: Get one version of an extension
    question: What manifest was a particular extension version published with?
  phrasing_ops: 5
  slug: samva-dev-extensions-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Reports to Samva about the API itself.
  name: samva-dev Feedback API
  phrasing_intents:
  - id: feedback.send
    intent: Report a confusing or broken API operation
    question: How do I tell Samva what was confusing or broken in an API operation?
  phrasing_ops: 1
  slug: samva-dev-feedback-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Event-triggered, per-contact email flows defined as versioned node graphs
  name: samva-dev Journeys API
  phrasing_intents:
  - id: journeys.list
    intent: List journeys
    question: Which journeys have I defined in Samva?
  - id: journeys.create
    intent: Create a journey
    question: How do I create a journey from a trigger and a graph of nodes?
  - id: journeys.get
    intent: Get a journey's draft and versions
    question: What does a journey's current draft look like?
  - id: journeys.update
    intent: Rename a journey
    question: Can I rename a journey after it is created?
  - id: journeys.remove
    intent: Delete an unpublished journey
    question: How do I delete a journey that has never been published?
  - id: journeys.replaceDraft
    intent: Replace a journey's draft
    question: How do I overwrite a journey's draft definition?
  - id: journeys.publish
    intent: Publish a journey's draft
    question: How do I publish a journey so new runs start on it?
  - id: journeys.pause
    intent: Pause a journey
    question: How do I stop new enrollments into a journey?
  phrasing_ops: 14
  slug: samva-dev-journeys-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: 'Mailboxes: endpoints, threads, messages, drafts, and governed sends'
  name: samva-dev Mailboxes API
  phrasing_intents:
  - id: mailboxes.list
    intent: List mailboxes
    question: Which mailboxes does my organization have?
  - id: mailboxes.create
    intent: Create a mailbox
    question: How do I create a new mailbox for my organization?
  - id: mailboxes.get
    intent: Get a mailbox
    question: What endpoints and metadata does a mailbox have?
  - id: mailboxes.update
    intent: Update a mailbox's name or metadata
    question: Can I rename a mailbox or change its metadata?
  - id: mailboxes.remove
    intent: Delete a mailbox
    question: How do I delete a mailbox and its threads?
  - id: mailboxes.createEndpoint
    intent: Add an endpoint to a mailbox
    question: How do I add an email or phone endpoint to a mailbox?
  - id: mailboxes.updateEndpoint
    intent: Update a mailbox endpoint
    question: Can I change the sender name or default of a mailbox endpoint?
  - id: mailboxes.removeEndpoint
    intent: Remove an endpoint from a mailbox
    question: How do I stop a mailbox receiving mail on one endpoint?
  phrasing_ops: 62
  slug: samva-dev-mailboxes-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Media objects and the presigned uploads that fill them
  name: samva-dev Media API
  phrasing_intents:
  - id: media.create
    intent: Create a media object for an email attachment
    question: How do I upload an image or file to attach to an email?
  - id: media.complete
    intent: Mark a media upload as complete
    question: How do I confirm an uploaded file is ready to use?
  - id: media.remove
    intent: Delete a pending media object
    question: Can I delete a media object that hasn't been uploaded yet?
  - id: media.getById
    intent: Get a media object's status and metadata
    question: Is my uploaded media object ready yet?
  - id: media.downloadUrl
    intent: Get a download link for a ready media object
    question: How do I get a link to download a ready media object?
  phrasing_ops: 5
  slug: samva-dev-media-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Send messages and read their delivery state and timeline.
  name: samva-dev Messages API
  phrasing_intents:
  - id: messages.list
    intent: List sent and received messages
    question: Which messages have I sent or received on a channel?
  - id: messages.send
    intent: Send a message
    question: How do I send an email to a customer?
  - id: messages.get
    intent: Get a message's status and addresses
    question: Has a particular message been delivered yet?
  - id: messages.remove
    intent: Delete a message
    question: How do I permanently delete a message?
  - id: messages.listDeliveries
    intent: List delivery status per recipient
    question: Did each recipient get my message?
  - id: messages.getContent
    intent: Get a message's sent or received content
    question: What did the recipient actually see in my message?
  - id: messages.getEmail
    intent: Get email delivery details
    question: Can I download the raw MIME of an email?
  - id: messages.validateEmail
    intent: Validate an email without sending it
    question: Can I check an email address resolves before sending?
  phrasing_ops: 10
  slug: samva-dev-messages-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Sub-tenants that confine domains, senders, mailboxes, contacts, templates, and API keys inside an organization
  name: samva-dev Namespaces API
  phrasing_intents:
  - id: namespaces.list
    intent: List email namespaces
    question: Which email namespaces exist in my organization?
  - id: namespaces.create
    intent: Create an email namespace
    question: How do I create a new email namespace for a customer?
  - id: namespaces.get
    intent: Get an email namespace
    question: What is the name and status of a particular namespace?
  - id: namespaces.update
    intent: Rename or update a namespace
    question: Can I rename an existing email namespace?
  - id: namespaces.remove
    intent: Delete an empty email namespace
    question: How do I delete a namespace that is no longer used?
  - id: namespaces.assignResource
    intent: Move a resource into a namespace
    question: How do I move a domain into a namespace?
  - id: namespaces.removeResource
    intent: Move a resource back to the organization
    question: How do I move a namespace resource back to organization level?
  - id: namespaces.getUsage
    intent: Get a namespace's usage
    question: How many messages has a namespace sent and received?
  phrasing_ops: 8
  slug: samva-dev-namespaces-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Custom domains for newsletter archives
  name: samva-dev Newsletter domains API
  phrasing_intents:
  - id: newsletterDomains.list
    intent: List a newsletter's publication domains
    question: Which hostnames does my newsletter publish on?
  - id: newsletterDomains.add
    intent: Add a publication domain to a newsletter
    question: How do I publish a newsletter on a custom hostname?
  - id: newsletterDomains.get
    intent: Check a newsletter domain's verification status
    question: Is my newsletter's custom domain still verified?
  - id: newsletterDomains.remove
    intent: Remove a newsletter publication domain
    question: How do I stop publishing a newsletter on a hostname?
  phrasing_ops: 4
  slug: samva-dev-newsletter-domains-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Newsletter-owned newsletter Markdown files and their Git workspace
  name: samva-dev Newsletter issues API
  phrasing_intents:
  - id: newsletterIssues.list
    intent: List a newsletter's Markdown issues
    question: Which Markdown files are in my newsletter's shared Git workspace?
  - id: newsletterIssues.create
    intent: Create an unsaved newsletter issue
    question: How do I create a new Markdown issue in a newsletter's workspace without saving it?
  - id: newsletterIssues.update
    intent: Replace a newsletter issue's Markdown
    question: How do I replace the full content of an existing newsletter issue?
  - id: newsletterIssues.open
    intent: Open a newsletter's issue workspace
    question: How do I open the shared Git workspace for a newsletter's issues?
  - id: newsletterIssues.get
    intent: Read one newsletter issue file
    question: How do I read a single issues/*.md file in a newsletter's workspace?
  - id: newsletterIssues.remove
    intent: Remove a newsletter issue file
    question: How do I delete a Markdown file from a newsletter's workspace?
  - id: newsletterIssues.save
    intent: Save newsletter issues as a Git commit
    question: How do I commit my newsletter draft changes to Git?
  - id: newsletterIssues.check
    intent: Check a newsletter issue for diagnostics
    question: How do I compile a newsletter issue at a revision and see diagnostics?
  phrasing_ops: 11
  slug: samva-dev-newsletter-issues-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Newsletters, their consent topics, and publishing settings
  name: samva-dev Newsletters API
  phrasing_intents:
  - id: newsletters.list
    intent: List newsletters and their topics
    question: Which newsletters and consent topics can I see?
  - id: newsletters.create
    intent: Create a newsletter opt-in topic
    question: How do I create a newsletter with its own opt-in topic?
  - id: newsletters.get
    intent: Get a newsletter's settings
    question: What consent topic and archive status does a newsletter have?
  - id: newsletters.update
    intent: Enable or disable a newsletter's archive
    question: How do I turn on the archive for a newsletter?
  - id: newsletters.remove
    intent: Delete a newsletter's archive
    question: How do I remove a newsletter's public archive?
  phrasing_ops: 5
  slug: samva-dev-newsletters-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Status of accepted asynchronous mutations
  name: samva-dev Operations API
  phrasing_intents:
  - id: operations.list
    intent: List asynchronous operations
    question: Which asynchronous operations have run against my organization?
  - id: operations.get
    intent: Get an asynchronous operation
    question: What happened when a particular operation ran?
  - id: operations.retry
    intent: Retry a failed operation
    question: Can I retry an operation that failed with a retryable error?
  phrasing_ops: 3
  slug: samva-dev-operations-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Organization management and usage statistics
  name: samva-dev Organizations API
  phrasing_intents:
  - id: organizations.create
    intent: Create an organization
    question: How do I create a new organization under my billing account?
  - id: organizations.get
    intent: Get my organization
    question: Which organization does my current credential belong to?
  - id: organizations.update
    intent: Update my organization's profile
    question: How do I change my organization's name or timezone?
  - id: organizations.getProfile
    intent: Get my identity in the organization
    question: What is my stable user ID in the organization?
  - id: organizations.assignPersonalMailbox
    intent: Assign a personal mailbox to a member
    question: How do I give a team member their own personal mailbox address?
  - id: organizations.listPersonalMailboxAssignments
    intent: List members with personal mailboxes
    question: Which members of my organization have personal mailboxes assigned?
  - id: organizations.getPersonalMailboxAddressOptions
    intent: Get domains for personal mailboxes
    question: Which receiving domains can I use for personal mailboxes?
  - id: organizations.getTrustTier
    intent: Check sending limits and trust tier
    question: What trust tier is my organization on and what sending limits apply?
  phrasing_ops: 11
  slug: samva-dev-organizations-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: One-off scheduled message timers
  name: samva-dev Scheduled Messages API
  phrasing_intents:
  - id: scheduledMessages.create
    intent: Schedule a message for later
    question: How do I send an email at a specific time in the future?
  - id: scheduledMessages.list
    intent: List scheduled messages
    question: Which messages have I scheduled for later?
  - id: scheduledMessages.get
    intent: Get a scheduled message
    question: What are the details of one scheduled message?
  - id: scheduledMessages.cancel
    intent: Cancel a scheduled message
    question: How do I stop a scheduled message from being sent?
  - id: scheduledMessages.resume
    intent: Resume a review-paused scheduled message
    question: How do I send a message that was paused for review?
  phrasing_ops: 5
  slug: samva-dev-scheduled-messages-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Recipient-confirmed topic subscriptions
  name: samva-dev Subscriptions API
  phrasing_intents:
  - id: subscriptions.subscribe
    intent: Request a subscriber's confirmation
    question: How do I get someone to confirm they want to subscribe to a topic?
  phrasing_ops: 1
  slug: samva-dev-subscriptions-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Git-backed email template projects, workspace editing, immutable publications, and delivery defaults
  name: samva-dev Templates API
  phrasing_intents:
  - id: templates.list
    intent: List email templates
    question: Which email templates exist in my organization?
  - id: templates.create
    intent: Create an email template
    question: How do I create a new email template from a starter?
  - id: templates.listFamilies
    intent: List template families
    question: What template families exist in my organization?
  - id: templates.createFamily
    intent: Create a template family
    question: How do I group templates into a family?
  - id: templates.getFamily
    intent: Get a template family
    question: What templates are in a particular family?
  - id: templates.renameFamily
    intent: Rename a template family
    question: Can I rename a template family?
  - id: templates.deleteFamily
    intent: Delete a template family
    question: How do I remove a template family without deleting its templates?
  - id: templates.createFamilyFromTemplate
    intent: Create a family from a template
    question: Can I turn an existing template into a family?
  phrasing_ops: 34
  slug: samva-dev-templates-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Hosted and embedded double opt-in signup forms for topics
  name: samva-dev Topic forms API
  phrasing_intents:
  - id: topicForms.list
    intent: List a topic's signup forms
    question: Which signup forms exist for one of my topics?
  - id: topicForms.create
    intent: Create a signup form for a topic
    question: How do I let people subscribe to a topic by email?
  - id: topicForms.get
    intent: Get a topic form
    question: What are the allowed origins and success copy of one form?
  - id: topicForms.update
    intent: Update a topic form
    question: Can I change the confirmation message on an existing form?
  - id: topicForms.remove
    intent: Delete a topic form
    question: How do I stop people signing up to a topic form?
  phrasing_ops: 5
  slug: samva-dev-topic-forms-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Topics and per-channel contact subscriptions
  name: samva-dev Topics API
  phrasing_intents:
  - id: topics.list
    intent: List message topics
    question: Which message topics are set up in my namespace?
  - id: topics.create
    intent: Create a message topic
    question: How do I create a new topic for sending messages?
  - id: topics.checkSubscription
    intent: Check a contact's topic subscription
    question: Is a given email subscribed to a topic?
  - id: topics.get
    intent: Get a message topic
    question: What are the sending defaults of a topic?
  - id: topics.update
    intent: Update a message topic
    question: How do I change a topic's default sender?
  - id: topics.remove
    intent: Delete a message topic
    question: Can I delete a topic that a campaign is using?
  - id: topics.setDefault
    intent: Make a topic the default
    question: How do I make a topic the default category of messages?
  - id: topics.listSubscriptions
    intent: List a topic's subscriptions
    question: Who is subscribed to a topic on a given channel?
  phrasing_ops: 9
  slug: samva-dev-topics-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: Customer event webhook management, testing, and delivery logs
  name: samva-dev Webhooks API
  phrasing_intents:
  - id: webhooks.create
    intent: Create a webhook endpoint
    question: How do I get Samva delivery events sent to my own server?
  - id: webhooks.list
    intent: List webhook endpoints
    question: Which webhook endpoints does my organization have?
  - id: webhooks.get
    intent: Get a webhook endpoint
    question: What URL and events does a particular webhook endpoint subscribe to?
  - id: webhooks.update
    intent: Update a webhook endpoint
    question: Can I change the URL or events a webhook receives?
  - id: webhooks.remove
    intent: Delete a webhook endpoint
    question: How do I stop a webhook from receiving events?
  - id: webhooks.test
    intent: Send a test webhook delivery
    question: Can I send a test event to a webhook to check it works?
  - id: webhooks.getLogs
    intent: List a webhook's delivery logs
    question: Which events has a webhook received, and did each delivery succeed?
  - id: webhooks.getStats
    intent: Get a webhook's delivery statistics
    question: How many events has a webhook delivered versus exhausted?
  phrasing_ops: 11
  slug: samva-dev-webhooks-api
- baseURL: https://api.samva.dev
  baseurl_source: declared
  description: The organization and credential behind the request.
  name: samva-dev Whoami API
  phrasing_intents:
  - id: whoami.get
    intent: Identify the calling credential
    question: Which organization is this API request acting in?
  phrasing_ops: 1
  slug: samva-dev-whoami-api
artifact_total: 114
asyncapis:
- description: ''
  name: Samva Dev Webhooks
  slug: samva-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/samva-dev/capabilities/samva-dev-capability-edges.yml
  title: samva-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/samva-dev-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://samva.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://samva.dev/legal/privacy
- group: agent
  href: https://artifacts.apis.io/samva-dev/agentic-access/samva-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/samva-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/samva-dev/plans/samva-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/samva-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/samva-dev/rules/samva-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/samva-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/samva-dev/json-ld/samva-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/samva-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/samva-dev/vocabulary/samva-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/samva-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/samva-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/samva-dev/asyncapi/samva-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/samva-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/samva-dev/data-model/samva-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/samva-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/samva-dev/cli/samva-dev-cli.yml
  title: ''
  type: CLI
  url: cli/samva-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/samva-dev/conventions/samva-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/samva-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/samva-dev/conventions/samva-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/samva-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/samva-dev/authentication/samva-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/samva-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/samva-dev/errors/samva-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/samva-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/samva-dev/conformance/samva-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/samva-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/samva-dev/llms/samva-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/samva-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/samva-dev/mcp/samva-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/samva-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/samva-dev/well-known/samva-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/samva-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/samva-dev/hosts/samva-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/samva-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/samva-dev/vendors/samva-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/samva-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.samva.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://samva.dev/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://samva.dev/changelog
- group: auth
  href: https://artifacts.apis.io/samva-dev/security/samva-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samva-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://samva.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://samva.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://samva.dev/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://samva.dev/docs/developers
- group: operate
  title: ''
  type: Support
  url: https://samva.dev/contact
- group: company
  title: ''
  type: Blog
  url: https://samva.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://samva.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://samva.dev/signup?entry=marketing_page
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/samva-dev/workspace
- group: commercial
  href: https://artifacts.apis.io/samva-dev/terms/samva-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/samva-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/samva-dev/privacy/samva-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/samva-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/samva-dev/eligibility/samva-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/samva-dev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/samva-dev/data-license/samva-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/samva-dev-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://samva.dev/.well-known/agent-skills/index.json
created: '2026-10-31'
description: Samva provides a developer-friendly Email API platform enabling transactional, inbound, and campaign email sending, along with webhook events and a hosted MCP server for AI agents. It offers a TypeScript SDK, CLI, and REST endpoints, supporting domain verification, template management, and integration with WhatsApp soon. Ideal for SaaS apps, support teams, and businesses needing reliable email communication.
finops:
- has_sources: true
  method: derived
  name: samva-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: samva-dev-finops
  template: false
image: https://samva.dev/og/home/index.png
json_schemas:
- name: AgentPage
  property_count: 2
  slug: samva-dev-agent-page
- name: Agent
  property_count: 9
  slug: samva-dev-agent
- name: AgentVersionPage
  property_count: 2
  slug: samva-dev-agent-version-page
- name: AgentVersion
  property_count: 4
  slug: samva-dev-agent-version
- name: ApiKeyAccess
  property_count: 0
  slug: samva-dev-api-key-access
- name: ApiKeyActivityPage
  property_count: 2
  slug: samva-dev-api-key-activity-page
- name: ApiKeyMailboxAccessUpdate
  property_count: 1
  slug: samva-dev-api-key-mailbox-access-update
- name: ApiKeyPage
  property_count: 2
  slug: samva-dev-api-key-page
- name: ApiKey
  property_count: 12
  slug: samva-dev-api-key
- name: ApiKeyWithSecret
  property_count: 12
  slug: samva-dev-api-key-with-secret
- name: AttachmentId
  property_count: 0
  slug: samva-dev-attachment-id
- name: AttachmentList
  property_count: 1
  slug: samva-dev-attachment-list
- name: BatchEventsPayload
  property_count: 1
  slug: samva-dev-batch-events-payload
- name: BatchEventsResult
  property_count: 4
  slug: samva-dev-batch-events-result
- name: BrandList
  property_count: 1
  slug: samva-dev-brand-list
- name: Brand
  property_count: 10
  slug: samva-dev-brand
- name: CampaignAudience
  property_count: 5
  slug: samva-dev-campaign-audience
- name: CampaignContentInput
  property_count: 7
  slug: samva-dev-campaign-content-input
- name: CampaignRecipientPage
  property_count: 2
  slug: samva-dev-campaign-recipient-page
- name: CampaignRunReport
  property_count: 14
  slug: samva-dev-campaign-run-report
- name: CampaignRun
  property_count: 28
  slug: samva-dev-campaign-run
- name: Campaign
  property_count: 13
  slug: samva-dev-campaign
- name: ContactEventPage
  property_count: 2
  slug: samva-dev-contact-event-page
- name: ContactEvent
  property_count: 7
  slug: samva-dev-contact-event
- name: ContactGroupId
  property_count: 0
  slug: samva-dev-contact-group-id
- name: ContactGroupMemberPage
  property_count: 2
  slug: samva-dev-contact-group-member-page
- name: ContactGroupPage
  property_count: 2
  slug: samva-dev-contact-group-page
- name: ContactId
  property_count: 0
  slug: samva-dev-contact-id
- name: Contact
  property_count: 16
  slug: samva-dev-contact
- name: Conversation
  property_count: 30
  slug: samva-dev-conversation
- name: CreateAgentPayload
  property_count: 3
  slug: samva-dev-create-agent-payload
- name: CreateBrand
  property_count: 6
  slug: samva-dev-create-brand
- name: CreateEventPayload
  property_count: 4
  slug: samva-dev-create-event-payload
- name: CreatedMedia
  property_count: 15
  slug: samva-dev-created-media
- name: CustomFieldDefinitionId
  property_count: 0
  slug: samva-dev-custom-field-definition-id
- name: CustomFieldList
  property_count: 1
  slug: samva-dev-custom-field-list
- name: EmailDomainVerification
  property_count: 15
  slug: samva-dev-email-domain-verification
- name: ExtensionInstallation
  property_count: 15
  slug: samva-dev-extension-installation
- name: ExtensionPage
  property_count: 2
  slug: samva-dev-extension-page
- name: ExtensionRun
  property_count: 9
  slug: samva-dev-extension-run
- name: Extension
  property_count: 8
  slug: samva-dev-extension
- name: ExtensionVersionPage
  property_count: 2
  slug: samva-dev-extension-version-page
- name: ExtensionVersion
  property_count: 6
  slug: samva-dev-extension-version
- name: FeedbackReceipt
  property_count: 2
  slug: samva-dev-feedback-receipt
- name: InstallExtensionPayload
  property_count: 7
  slug: samva-dev-install-extension-payload
- name: InstallExtensionResponse
  property_count: 2
  slug: samva-dev-install-extension-response
- name: JourneyPage
  property_count: 2
  slug: samva-dev-journey-page
- name: JourneyRunDetail
  property_count: 14
  slug: samva-dev-journey-run-detail
- name: JourneyRunPage
  property_count: 2
  slug: samva-dev-journey-run-page
- name: Journey
  property_count: 9
  slug: samva-dev-journey
- name: JourneyStats
  property_count: 4
  slug: samva-dev-journey-stats
- name: JourneyVersion
  property_count: 4
  slug: samva-dev-journey-version
- name: JsonValue
  property_count: 0
  slug: samva-dev-json-value
- name: MailboxMessage
  property_count: 18
  slug: samva-dev-mailbox-message
- name: MessageId
  property_count: 0
  slug: samva-dev-message-id
- name: Message
  property_count: 23
  slug: samva-dev-message
- name: OrganizationId
  property_count: 0
  slug: samva-dev-organization-id
- name: PublishAgentResponse
  property_count: 3
  slug: samva-dev-publish-agent-response
- name: PublishExtensionVersionPayload
  property_count: 2
  slug: samva-dev-publish-extension-version-payload
- name: PublishExtensionVersionResponse
  property_count: 2
  slug: samva-dev-publish-extension-version-response
- name: SendFeedback
  property_count: 3
  slug: samva-dev-send-feedback
- name: SuccessResponse
  property_count: 1
  slug: samva-dev-success-response
- name: Template
  property_count: 26
  slug: samva-dev-template
- name: UpdateBrand
  property_count: 5
  slug: samva-dev-update-brand
- name: UpgradeExtensionPayload
  property_count: 3
  slug: samva-dev-upgrade-extension-payload
- name: UpgradeExtensionResponse
  property_count: 6
  slug: samva-dev-upgrade-extension-response
jsonld:
- class_count: 120
  name: Samva Dev Context
  property_count: 178
  slug: samva-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at samva.dev.
  name: samva-dev MCP Server
  slug: samva-dev-mcp-yml
modified: '2026-10-31'
name: samva-dev
nav: Providers
network: true
overview: 'samva-dev publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Agents API, Analytics API, API Keys API, and 30 more. Tagged areas include Company, Email, Software-as-a-Service, and Developers.


  The samva-dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  samva-dev''s developer surface includes CLI, authentication, changelog, documentation, API reference, getting-started guide, support, and 33 more developer resources.'
plans:
- name: samva-dev Plans Pricing
  plan_count: 9
  slug: samva-dev-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 8
  name: samva-dev Rate Limits
  slug: samva-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: samva-dev API Rules
  rule_count: 15
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 0
  slug: samva-dev-rules
score:
  band: exemplar
  composite: 75.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: 7.07
      facet: upsert
      mean: 7.06
      score: 77.8
      weight: 0.1
    base: 67.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.67
  coverage:
    artifact_dirs: 44
    catalog_earned: 84.0
    catalog_earned_first_party: 24.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 80.9
    contract_governance: 19.7
    contract_quality: 76.6
    developer_ergonomics: 69.2
    discoverability: 76.7
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 75.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 77.8
screenshot: https://apis.io/screenshots/samva-dev/samva-dev-2026-11-03T142707.png
security:
- kind: authentication
  name: samva-dev Authentication
  slug: samva-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: samva-dev Domain Security
  slug: samva-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: samva-dev-create-contact-with-tags
  slug: samva-dev-create-contact-with-tags
  url: https://artifacts.apis.io/samva-dev/skills/samva-dev-create-contact-with-tags.md
- name: samva-dev-create-organization
  slug: samva-dev-create-organization
  url: https://artifacts.apis.io/samva-dev/skills/samva-dev-create-organization.md
- name: samva-dev-monitor-and-retry-operations
  slug: samva-dev-monitor-and-retry-operations
  url: https://artifacts.apis.io/samva-dev/skills/samva-dev-monitor-and-retry-operations.md
- name: samva
  slug: samva-dev-samva
  url: https://artifacts.apis.io/samva-dev/skills/samva-dev-samva.md
- name: samva-dev-webhook-create-and-test
  slug: samva-dev-webhook-create-and-test
  url: https://artifacts.apis.io/samva-dev/skills/samva-dev-webhook-create-and-test.md
slug: samva-dev
tags:
- Company
- Email
- Software-as-a-Service
- Developers
website: https://samva.dev/
---
