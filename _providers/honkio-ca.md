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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 8
  name: honkio-ca Agentic Access
  operation_count: 135
  slug: honkio-ca-agentic-access
  summary_line: 135 operations · 81 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Account management and API keys
  name: honkio-ca Accounts API
  phrasing_intents:
  - id: postV1Accounts
    intent: Create a new account
    question: How do I sign up a new business account with a password and email?
  - id: patchV1AccountsById
    intent: Rename an account or change settings
    question: How do I rename my account?
  - id: getV1AccountsById
    intent: Get an account's details
    question: What are the details of a specific account?
  - id: getV1AccountsMe
    intent: Get the account behind my API key
    question: Which account does my current API key belong to?
  - id: getV1AccountsByIdTopupAllowance
    intent: Get top-up allowance limits
    question: What is my account's top-up allowance and rolling 30-day cap?
  - id: getV1AccountsByIdUsage
    intent: Get an account's usage summary
    question: How many messages did my account send this month?
  - id: getV1AccountsByIdTransactions
    intent: List an account's balance transactions
    question: Where can I see the ledger of top-ups, refunds and fees?
  - id: postV1AccountsByIdApiKeys
    intent: Issue a new API key
    question: How do I create a new API key for my account?
  phrasing_ops: 25
  slug: honkio-ca-accounts-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Dashboard login and password management
  name: honkio-ca Auth API
  phrasing_intents:
  - id: postV1AuthLogin
    intent: Log in and get API keys
    question: How do I sign in to the dashboard and get my API key prefix list?
  - id: postV1AuthSetPassword
    intent: Change my account password
    question: How do I change my password and revoke all connected apps at once?
  - id: postV1AuthForgotPassword
    intent: Request a password reset email
    question: How do I get a password reset link sent to my email?
  - id: postV1AuthResetPassword
    intent: Reset a password with an emailed token
    question: How do I reset my account password using the token from the email?
  - id: postV1AuthStepUp
    intent: Issue a short-lived elevated-permission token
    question: How do I get a token with elevated permissions after re-entering my password?
  - id: postV1AuthVerifyEmail
    intent: Confirm my account email address
    question: How do I confirm my email address with the link from the signup email?
  - id: postV1AuthResendVerification
    intent: Resend the email verification link
    question: How do I get another verification email sent to my account email?
  phrasing_ops: 7
  slug: honkio-ca-auth-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: CASL consent and opt-out management
  name: honkio-ca Compliance / CASL API
  phrasing_intents:
  - id: postV1ComplianceConsents
    intent: Record CASL consent for a number or email
    question: How do I record express consent for a phone number under CASL?
  - id: getV1ComplianceConsents
    intent: List consent records for subscribers
    question: Which phone numbers have valid CASL consent on my account?
  - id: postV1ComplianceConsentsBatch
    intent: Record consent for up to 5,000 numbers in bulk
    question: How do I bulk upload consent records for my subscribers?
  - id: getV1ComplianceConsentBatches
    intent: List bulk consent uploads
    question: How do I see all the bulk consent batches I've uploaded?
  - id: getV1ComplianceConsentBatchesById
    intent: Get one bulk consent upload
    question: What happened to a particular consent batch I uploaded?
  - id: getV1ComplianceConsentsCheck
    intent: Check if a number has valid CASL consent
    question: Does a given phone number still have valid CASL consent?
  - id: deleteV1ComplianceConsentsByPhone
    intent: Revoke consent for a phone number
    question: How do I revoke consent for a number so I can't text it again?
  - id: deleteV1ComplianceConsentsEmailByAddress
    intent: Revoke email consent for an address
    question: Can I stop sending commercial email to a customer by revoking their email consent?
  phrasing_ops: 12
  slug: honkio-ca-compliance-casl-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: CRTC Do Not Call List lookups (coming soon)
  name: honkio-ca Compliance / DNCL API
  phrasing_intents:
  - id: postV1ComplianceDnclCheck
    intent: Check one number against the Do Not Call list
    question: Is a particular phone number on the CRTC Do Not Call List?
  - id: postV1ComplianceDnclBatchCheck
    intent: Check many numbers against the Do Not Call list
    question: Can I check a list of phone numbers against the Do Not Call List at once?
  phrasing_ops: 2
  slug: honkio-ca-compliance-dncl-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Privacy compliance and right to erasure
  name: honkio-ca Compliance / PIPEDA API
  phrasing_intents:
  - id: postV1ComplianceErasure
    intent: Delete all personal data for a phone number
    question: How do I honor a PIPEDA right-to-erasure request for a number?
  phrasing_ops: 1
  slug: honkio-ca-compliance-pipeda-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Group contacts and send group broadcasts
  name: honkio-ca Contact Groups API
  phrasing_intents:
  - id: getV1ContactGroups
    intent: List contact groups
    question: Which contact groups have I created?
  - id: postV1ContactGroups
    intent: Create a contact group
    question: How do I create a group of contacts for SMS messages?
  - id: getV1ContactGroupsById
    intent: Get a contact group with its members
    question: Who are the members of a particular contact group?
  - id: patchV1ContactGroupsById
    intent: Update a contact group
    question: Can I rename an existing contact group?
  - id: deleteV1ContactGroupsById
    intent: Delete a contact group
    question: How do I delete a contact group I no longer use?
  - id: postV1ContactGroupsByIdMembers
    intent: Add a member to a contact group
    question: How do I add a phone number to a contact group?
  - id: deleteV1ContactGroupsByIdMembersByContactId
    intent: Remove a member from a contact group
    question: How do I take a phone number out of a contact group?
  - id: postV1ContactGroupsByIdMessages
    intent: Send an SMS to a contact group
    question: How do I text every member of a contact group at once?
  phrasing_ops: 8
  slug: honkio-ca-contact-groups-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Manage contact phone numbers and metadata
  name: honkio-ca Contacts API
  phrasing_intents:
  - id: getV1Contacts
    intent: List contacts
    question: How do I see all the contacts in my contact list?
  - id: postV1Contacts
    intent: Add a contact
    question: How do I add a new contact to my contact list?
  - id: getV1ContactsById
    intent: Get a contact
    question: How do I look up one contact by id?
  - id: patchV1ContactsById
    intent: Update a contact
    question: How do I change a contact's phone number or email?
  - id: deleteV1ContactsById
    intent: Delete a contact
    question: How do I remove a contact from my list?
  phrasing_ops: 5
  slug: honkio-ca-contacts-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Verify sending domains for email
  name: honkio-ca Email Domains API
  phrasing_intents:
  - id: postV1EmailDomains
    intent: Add a sending email domain
    question: How do I start sending email from my own domain?
  - id: getV1EmailDomains
    intent: List sending email domains
    question: Which email domains have I set up for sending?
  - id: getV1EmailDomainsById
    intent: Get a sending email domain
    question: Is a particular sending domain verified?
  - id: patchV1EmailDomainsById
    intent: Turn on open and click tracking for a domain
    question: Can I track opens and clicks on emails from one domain?
  - id: deleteV1EmailDomainsById
    intent: Delete a sending email domain
    question: How do I stop sending from a domain?
  - id: postV1EmailDomainsByIdVerify
    intent: Re-check a sending domain's DNS verification
    question: My sending domain's DNS records changed; how do I re-check verification?
  phrasing_ops: 6
  slug: honkio-ca-email-domains-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Manage email suppression lists
  name: honkio-ca Email Suppressions API
  phrasing_intents:
  - id: postV1EmailSuppressions
    intent: Suppress an email address
    question: How do I stop sending emails to a customer who unsubscribed?
  - id: getV1EmailSuppressions
    intent: List email addresses on suppression list
    question: Which email addresses are on the suppression list?
  - id: deleteV1EmailSuppressionsByAddress
    intent: Remove an email address from the suppression list
    question: How do I allow sending emails to an address again?
  phrasing_ops: 3
  slug: honkio-ca-email-suppressions-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Store email templates and publish versions to send by id or alias
  name: honkio-ca Email Templates API
  phrasing_intents:
  - id: postV1EmailTemplates
    intent: Create an email template
    question: How do I save a reusable email template?
  - id: getV1EmailTemplates
    intent: List email templates
    question: Which email templates have I saved?
  - id: getV1EmailTemplatesByIdOrAlias
    intent: Get an email template
    question: What subject and body does a saved email template have?
  - id: patchV1EmailTemplatesByIdOrAlias
    intent: Edit an email template draft
    question: Can I change the subject of a template draft?
  - id: deleteV1EmailTemplatesByIdOrAlias
    intent: Delete an email template
    question: How do I permanently delete an email template?
  - id: postV1EmailTemplatesByIdOrAliasPublish
    intent: Publish a template draft
    question: How do I make my template draft live?
  - id: postV1EmailTemplatesByIdOrAliasRollback
    intent: Roll back a template to an earlier version
    question: Can I revert a template to an earlier published version?
  - id: getV1EmailTemplatesByIdOrAliasVersions
    intent: List a template's published versions
    question: Which versions of a template have been published?
  phrasing_ops: 8
  slug: honkio-ca-email-templates-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Send and read email
  name: honkio-ca Emails API
  phrasing_intents:
  - id: getV1EmailsReceivedAddress
    intent: Get my managed inbound email address
    question: What is the managed email address I can receive mail at?
  - id: patchV1EmailsReceivedAddress
    intent: Turn my managed inbound address on or off
    question: How do I stop receiving mail at my managed address?
  - id: getV1EmailsReceived
    intent: List emails received at my managed address
    question: Which emails have been received at my managed address?
  - id: postV1EmailsReceivedSimulate
    intent: Simulate an inbound email (test keys only)
    question: How do I test how my app handles inbound emails?
  - id: getV1EmailsReceivedById
    intent: Get one received email
    question: What did a specific inbound email contain?
  - id: getV1EmailsReceivedByIdRaw
    intent: Download the raw MIME of a received email
    question: Can I download the original raw email for an inbound message?
  - id: getV1EmailsReceivedByIdAttachmentsByAttachmentId
    intent: Download an attachment from a received email
    question: Can I download an attachment from an email received at my managed address?
  - id: postV1Emails
    intent: Send an email
    question: How do I send an email through HonkIO?
  phrasing_ops: 13
  slug: honkio-ca-emails-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Allow/deny contact lists assignable to API keys
  name: honkio-ca Lists API
  phrasing_intents:
  - id: getV1Lists
    intent: List contact lists
    question: Which contact lists have I created?
  - id: postV1Lists
    intent: Create a contact list
    question: How do I create a new contact list for SMS?
  - id: getV1ListsById
    intent: Get a contact list with its entries
    question: What entries are in a particular contact list?
  - id: patchV1ListsById
    intent: Rename or redescribe a contact list
    question: Can I rename an existing contact list?
  - id: deleteV1ListsById
    intent: Delete a contact list
    question: How do I delete a contact list I no longer need?
  - id: postV1ListsByIdEntries
    intent: Add a phone number to a contact list
    question: How do I add a phone number to an existing contact list?
  - id: deleteV1ListsByIdEntriesByEntryId
    intent: Remove an entry from a contact list
    question: How do I remove one phone number from a contact list?
  phrasing_ops: 7
  slug: honkio-ca-lists-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Send and receive SMS messages
  name: honkio-ca Messages API
  phrasing_intents:
  - id: postV1Messages
    intent: Send an SMS message
    question: How do I send a text message to a Canadian number?
  - id: getV1Messages
    intent: List SMS messages
    question: How do I see all the text messages sent from my account?
  - id: getV1MessagesById
    intent: Retrieve one SMS message
    question: How do I look up a single text message by its ID?
  phrasing_ops: 3
  slug: honkio-ca-messages-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: 'OAuth 2.1 authorization server used by MCP clients (Claude, ChatGPT, Gemini) to sign in instead of carrying an API key. Discovery: /.well-known/oauth-authorization-server'
  name: honkio-ca OAuth API
  phrasing_intents:
  - id: getOauthAuthorize
    intent: Start OAuth authorization in the browser
    question: How do I send a user to the HonkIO consent screen?
  - id: postOauthToken
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into access and refresh tokens?
  - id: postOauthRegister
    intent: Register a public client dynamically
    question: How do I register a public client without a secret?
  - id: postOauthRevoke
    intent: Revoke a grant by token
    question: How do I revoke a user's access and API key?
  phrasing_ops: 4
  slug: honkio-ca-oauth-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Provision and manage Canadian phone numbers
  name: honkio-ca Phone Numbers API
  phrasing_intents:
  - id: getV1PhoneNumbersAreaCodes
    intent: List provinces and active Canadian area codes
    question: Which Canadian area codes are currently active for phone numbers?
  - id: getV1PhoneNumbersSearch
    intent: Search available Canadian phone numbers
    question: Which Canadian phone numbers are still available to provision?
  - id: postV1PhoneNumbers
    intent: Provision a Canadian phone number
    question: How do I buy a Canadian phone number for SMS messaging?
  - id: getV1PhoneNumbers
    intent: List provisioned phone numbers
    question: Which phone numbers have I provisioned on my account?
  - id: getV1PhoneNumbersById
    intent: Get a provisioned phone number
    question: What are the details of one phone number I provisioned?
  - id: deleteV1PhoneNumbersById
    intent: Release a phone number
    question: How do I cancel and release a phone number I no longer need?
  - id: postV1PhoneNumbersAllowanceRequests
    intent: Request a higher phone number allowance
    question: How do I ask for a higher limit on how many phone numbers I can hold?
  - id: getV1PhoneNumbersAllowanceRequests
    intent: List phone number allowance requests
    question: Have I already requested a higher phone number allowance?
  phrasing_ops: 15
  slug: honkio-ca-phone-numbers-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  conformant_ops: 1
  description: Current per-send prices, so an integrator can quote a cost before sending
  name: honkio-ca Pricing API
  phrasing_intents:
  - id: getV1Pricing
    intent: Get current per-send prices in cents
    question: How much does it cost to send an SMS in Canada right now?
  phrasing_ops: 1
  slug: honkio-ca-pricing-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Phone number verification (SMS OTP) with per-verification upcharge
  name: honkio-ca Verify API
  phrasing_intents:
  - id: getV1Verify
    intent: List phone number verifications
    question: Which phone number verifications have I sent?
  - id: postV1Verify
    intent: Send a phone number verification code
    question: How do I send a one-time code to a Canadian phone number?
  - id: getV1VerifyById
    intent: Get a phone number verification
    question: What happened to a specific verification?
  - id: postV1VerifyByIdCheck
    intent: Submit a verification code
    question: How do I confirm the code a user received?
  phrasing_ops: 4
  slug: honkio-ca-verify-api
- baseURL: https://api.honkio.ca
  baseurl_source: declared
  description: Register endpoints to receive event notifications
  name: honkio-ca Webhooks API
  phrasing_intents:
  - id: postV1Webhooks
    intent: Register a webhook endpoint
    question: How do I get SMS delivery events sent to my own HTTPS endpoint?
  - id: getV1Webhooks
    intent: List registered webhooks
    question: Which webhook endpoints have I registered to receive SMS delivery events?
  - id: getV1WebhooksById
    intent: Get a webhook by ID
    question: What URL and events does a specific webhook listen for?
  - id: patchV1WebhooksById
    intent: Update a webhook
    question: Can I change the URL of an existing webhook?
  - id: deleteV1WebhooksById
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events permanently?
  - id: getV1WebhooksByIdDeliveries
    intent: List recent delivery attempts for a webhook
    question: Did my webhook endpoint receive the latest delivery attempts?
  - id: getV1WebhooksByIdDeadLetters
    intent: List events that failed all deliveries
    question: Which SMS delivery events failed every attempt and are in the dead-letter queue?
  - id: postV1WebhooksDeadLettersByDlidReplay
    intent: Replay a dead-lettered event
    question: How do I resend an event that failed delivery to my webhook?
  phrasing_ops: 11
  slug: honkio-ca-webhooks-api
artifact_total: 46
common:
- group: other
  href: https://artifacts.apis.io/honkio-ca/capabilities/honkio-ca-capability-edges.yml
  title: honkio-ca Business Capability Map
  type: CapabilityMap
  url: capabilities/honkio-ca-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/honkio-ca/agentic-access/honkio-ca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/honkio-ca-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/honkio-ca/rate-limits/honkio-ca-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/honkio-ca-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/honkio-ca/plans/honkio-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/honkio-ca-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/honkio-ca/rules/honkio-ca-rules.yml
  title: ''
  type: Spectral
  url: rules/honkio-ca-rules.yml
- group: design
  href: https://artifacts.apis.io/honkio-ca/json-ld/honkio-ca-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/honkio-ca-context.jsonld
- group: design
  href: https://artifacts.apis.io/honkio-ca/vocabulary/honkio-ca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/honkio-ca-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/honkio-ca/data-model/honkio-ca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/honkio-ca-data-model.yml
- group: design
  href: https://artifacts.apis.io/honkio-ca/conventions/honkio-ca-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/honkio-ca-conventions.yml
- group: design
  href: https://artifacts.apis.io/honkio-ca/conventions/honkio-ca-conventions.yml
  title: ''
  type: Conventions
  url: conventions/honkio-ca-conventions.yml
- group: auth
  href: https://artifacts.apis.io/honkio-ca/authentication/honkio-ca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/honkio-ca-authentication.yml
- group: design
  href: https://artifacts.apis.io/honkio-ca/errors/honkio-ca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/honkio-ca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/honkio-ca/conformance/honkio-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/honkio-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/honkio-ca/llms/honkio-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honkio-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/honkio-ca/mcp/honkio-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/honkio-ca-mcp.yml
- group: agent
  href: https://artifacts.apis.io/honkio-ca/well-known/honkio-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honkio-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/honkio-ca/hosts/honkio-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honkio-ca-hosts.yml
- group: build
  href: https://artifacts.apis.io/honkio-ca/packages/honkio-ca-packages.yml
  title: ''
  type: SDKs
  url: packages/honkio-ca-packages.yml
- group: build
  href: https://artifacts.apis.io/honkio-ca/packages/honkio-ca-packages.yml
  title: ''
  type: Packages
  url: packages/honkio-ca-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://honkio.ca/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://honkio.ca/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://honkio.ca/legal/privacy
- group: auth
  href: https://artifacts.apis.io/honkio-ca/security/honkio-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honkio-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://honkio.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://honkio.ca/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://honkio.ca/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://honkio.ca/pricing
- group: start
  title: ''
  type: SignUp
  url: https://honkio.ca/signup
- group: start
  title: ''
  type: Login
  url: https://honkio.ca/login
- group: company
  title: ''
  type: Blog
  url: https://honkio.ca/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/honkio
- group: commercial
  href: https://artifacts.apis.io/honkio-ca/terms/honkio-ca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/honkio-ca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/honkio-ca/privacy/honkio-ca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/honkio-ca-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/honkio-ca/eligibility/honkio-ca-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/honkio-ca-eligibility.yml
created: '2026-10-30'
description: HonkIO provides a Canadian‑focused SMS and email API that includes built‑in CASL compliance, PIPEDA‑ready data residency, and upcoming CRTC DNCL checking. The service stores all data in Montréal, offers pay‑per‑message pricing in CAD, and supports features such as consent management, STOP handling, bounce suppression, phone verification, email templates, batch sending, scheduling, and HMAC‑signed webhooks. Developers can access SDKs for Node.js and an MCP server, and a sandbox environment is available for testing.
finops:
- has_sources: true
  method: derived
  name: honkio-ca Finops
  primary_unit: ''
  service_category: ''
  slug: honkio-ca-finops
  template: true
image: https://honkio.ca/logo.png
json_schemas:
- name: AccountDocument
  property_count: 4
  slug: honkio-ca-account-document
- name: AccountMeDocument
  property_count: 5
  slug: honkio-ca-account-me-document
- name: ApiKey
  property_count: 10
  slug: honkio-ca-api-key
- name: ConsentBatch
  property_count: 8
  slug: honkio-ca-consent-batch
- name: Consent
  property_count: 18
  slug: honkio-ca-consent
- name: ContactGroup
  property_count: 7
  slug: honkio-ca-contact-group
- name: ContactList
  property_count: 7
  slug: honkio-ca-contact-list
- name: Contact
  property_count: 7
  slug: honkio-ca-contact
- name: Message
  property_count: 19
  slug: honkio-ca-message
- name: OptInConfirmation
  property_count: 11
  slug: honkio-ca-opt-in-confirmation
- name: OptOut
  property_count: 11
  slug: honkio-ca-opt-out
- name: PaginationOffset
  property_count: 3
  slug: honkio-ca-pagination-offset
- name: SendLimit
  property_count: 14
  slug: honkio-ca-send-limit
- name: SentMessage
  property_count: 20
  slug: honkio-ca-sent-message
- name: TollFreeVerification
  property_count: 15
  slug: honkio-ca-toll-free-verification
- name: Verification
  property_count: 12
  slug: honkio-ca-verification
- name: WebhookDeadLetter
  property_count: 7
  slug: honkio-ca-webhook-dead-letter
- name: WebhookDelivery
  property_count: 9
  slug: honkio-ca-webhook-delivery
- name: Webhook
  property_count: 13
  slug: honkio-ca-webhook
jsonld:
- class_count: 33
  name: Honkio Ca Context
  property_count: 208
  slug: honkio-ca-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.honkio.ca requiring an API key.
  name: honkio-ca MCP Server
  slug: honkio-ca-mcp-yml
modified: '2026-10-30'
name: honkio-ca
nav: Providers
network: true
overview: 'honkio-ca publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounts API, Auth API, Compliance / CASL API, and 15 more. Tagged areas include SMS, Email, Canada, CASL, and PIPEDA.


  The honkio-ca catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  honkio-ca''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, engineering blog, and 28 more developer resources.'
plans:
- name: honkio-ca Plans Pricing
  plan_count: 1
  slug: honkio-ca-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: honkio-ca Rate Limits
  slug: honkio-ca-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: honkio-ca API Rules
  rule_count: 15
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 5
  slug: honkio-ca-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 20.4
      score: 17.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 56.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.32
  coverage:
    artifact_dirs: 39
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 72.2
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/honkio-ca/honkio-ca-2026-11-03T133439.png
security:
- kind: authentication
  name: honkio-ca Authentication
  slug: honkio-ca-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: honkio-ca Domain Security
  slug: honkio-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: honkio-ca
tags:
- SMS
- Email
- Canada
- CASL
- PIPEDA
- Company
website: https://honkio.ca/
---
