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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 75.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 0
  name: AhaSend Agentic Access
  operation_count: 100
  slug: ahasend-agentic-access
  summary_line: 100 operations · 59 acting
api_count: 2
apis:
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Manage account settings and members
  name: AhaSend Accounts API
  phrasing_intents:
  - id: getAccount
    intent: View account details
    question: What settings and details are stored on my AhaSend account?
  - id: updateAccount
    intent: Change account settings
    question: How do I turn on click tracking by default for my whole account?
  - id: getAccountMembers
    intent: List account team members
    question: Who has access to my email sending account?
  - id: addAccountMember
    intent: Invite a user to the account
    question: How do I give a colleague access to our account?
  - id: removeAccountMember
    intent: Remove a user from the account
    question: How do I revoke a former employee's access to our account?
  phrasing_ops: 5
  slug: ahasend-accounts-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Manage API keys for authentication and access control
  name: AhaSend API Keys API
  phrasing_intents:
  - id: getAPIKeys
    intent: List the account's API keys
    question: Which API keys exist on my AhaSend account?
  - id: createAPIKey
    intent: Create a new API key
    question: How do I generate a new API key with only the scopes it needs?
  - id: getAPIKey
    intent: Look up one API key
    question: What scopes does a specific API key of mine have?
  - id: updateAPIKey
    intent: Change an existing API key's label or scopes
    question: How do I add or remove scopes on a key I already created?
  - id: deleteAPIKey
    intent: Delete an API key
    question: How do I revoke an API key that may have leaked?
  phrasing_ops: 5
  slug: ahasend-api-keys-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Manage sending domains
  name: AhaSend Domains API
  phrasing_intents:
  - id: getDomains
    intent: List sending domains
    question: Which sending domains have I added to my account?
  - id: createDomain
    intent: Add a sending domain
    question: How do I add a new domain to send email from in AhaSend?
  - id: getDomain
    intent: View one domain and its DNS records
    question: What DNS records do I need to publish for my domain?
  - id: updateDomain
    intent: Change a domain's subdomains or DKIM settings
    question: How do I change the return-path subdomain on a domain I already added?
  - id: deleteDomain
    intent: Remove a sending domain
    question: How do I remove a domain I no longer send from?
  - id: checkDomainDNS
    intent: Re-check a domain's DNS records
    question: How do I verify my DNS records after I've published them?
  phrasing_ops: 6
  slug: ahasend-domains-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: APIs for sending emails
  name: AhaSend Email API
  phrasing_intents:
  - id: sendEmail
    intent: Send an email with the v1 send endpoint
    question: How do I send an email through the AhaSend v1 email send endpoint?
  phrasing_ops: 1
  slug: ahasend-email-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Send and manage transactional messages
  name: AhaSend Messages API
  phrasing_intents:
  - id: getMessages
    intent: Search sent messages
    question: Which of my emails bounced in the last day?
  - id: createMessage
    intent: Send a transactional email
    question: How do I send a templated email with per-recipient substitutions?
  - id: createConversationMessage
    intent: Send a person-to-person email with CC or BCC
    question: How do I send an email that copies other people on CC or BCC?
  - id: getMessage
    intent: View one message's full content
    question: Can I see the raw content of an email I sent earlier?
  - id: cancelMessage
    intent: Cancel a scheduled message
    question: How do I stop a scheduled email before it goes out?
  phrasing_ops: 5
  slug: ahasend-messages-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Manage inbound email routing
  name: AhaSend Routes API
  phrasing_intents:
  - id: getRoutes
    intent: List inbound email routes
    question: Which inbound email routes are set up on my account?
  - id: createRoute
    intent: Route inbound email to a webhook
    question: How do I forward incoming email for an address to my own webhook?
  - id: getRoute
    intent: View one inbound route
    question: Where does a particular inbound route send its email?
  - id: updateRoute
    intent: Change an existing inbound route
    question: How do I point an existing inbound route at a new webhook URL?
  - id: deleteRoute
    intent: Delete an inbound route
    question: How do I stop receiving inbound email at my webhook for good?
  phrasing_ops: 5
  slug: ahasend-routes-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Manage SMTP authentication credentials
  name: AhaSend SMTP Credentials API
  phrasing_intents:
  - id: getSMTPCredentials
    intent: List SMTP credentials
    question: Which SMTP usernames have been created for my account?
  - id: createSMTPCredential
    intent: Create an SMTP login
    question: How do I get SMTP credentials so my app can send over SMTP?
  - id: getSMTPCredential
    intent: View one SMTP credential
    question: Which domains is a particular SMTP credential tied to?
  - id: deleteSMTPCredential
    intent: Delete an SMTP credential
    question: How do I revoke SMTP access for an app we retired?
  phrasing_ops: 4
  slug: ahasend-smtp-credentials-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Access transactional email statistics
  name: AhaSend Statistics API
  phrasing_intents:
  - id: getDeliverabilityStatistics
    intent: Report delivery outcomes by status
    question: How many of my transactional emails were delivered versus deferred or failed?
  - id: getBounceStatistics
    intent: Report bounces by classification
    question: Why are my emails bouncing — what bounce classifications show up most?
  - id: getDeliveryTimeStatistics
    intent: Report how long delivery takes per domain
    question: How long does it take my emails to reach each recipient domain?
  phrasing_ops: 3
  slug: ahasend-statistics-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Manage email suppressions
  name: AhaSend Suppressions API
  phrasing_intents:
  - id: getSuppressions
    intent: List suppressed email addresses
    question: Which addresses am I currently blocked from emailing?
  - id: createSuppression
    intent: Stop sending to an email address
    question: How do I block emails to an address that asked not to be contacted?
  - id: deleteSuppression
    intent: Unsuppress one email address
    question: How do I allow sending to an address that was suppressed by mistake?
  - id: deleteAllSuppressions
    intent: Clear the entire suppression list
    question: How do I wipe every suppression on my account at once?
  phrasing_ops: 4
  slug: ahasend-suppressions-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Utility endpoints for health checks and diagnostics
  name: AhaSend Utility API
  phrasing_intents:
  - id: ping
    intent: Check that the API is up
    question: Is the AhaSend API reachable right now?
  phrasing_ops: 1
  slug: ahasend-utility-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Manage webhook notifications
  name: AhaSend Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List event webhooks
    question: Which event notification webhooks are configured on my account?
  - id: createWebhook
    intent: Subscribe a URL to email events
    question: How do I get notified at my URL when an email is delivered or bounces?
  - id: getWebhook
    intent: View one webhook
    question: Which events is a specific webhook subscribed to?
  - id: updateWebhook
    intent: Change an existing webhook
    question: How do I add click events to a webhook I already set up?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop sending email event notifications to an old endpoint?
  phrasing_ops: 5
  slug: ahasend-webhooks-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Create, change, read and delete the account's campaign templates, the designs a campaign copies when it is made from one
  name: AhaSend Campaign Templates API
  phrasing_intents:
  - id: listCampaignTemplates
    intent: List campaign templates
    question: What campaign templates exist in my account?
  - id: createCampaignTemplate
    intent: Create a campaign template
    question: How do I create a reusable campaign template?
  - id: getCampaignTemplate
    intent: Get a campaign template's content
    question: What content does a campaign template hold?
  - id: updateCampaignTemplate
    intent: Update a campaign template
    question: How do I rename a campaign template?
  - id: deleteCampaignTemplate
    intent: Delete a campaign template
    question: How do I delete a campaign template?
  phrasing_ops: 5
  slug: ahasend-campaign-templates-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Create, change, read, duplicate, delete, test and send the account's marketing campaigns, and read their stats and recipients
  name: AhaSend Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List marketing campaigns
    question: What marketing campaigns have I created in AhaSend?
  - id: createCampaign
    intent: Create a draft marketing campaign
    question: How do I create a draft email campaign without sending it yet?
  - id: getCampaign
    intent: Get a marketing campaign
    question: What lists, content and issues does a draft campaign have?
  - id: updateCampaign
    intent: Update a draft marketing campaign
    question: How do I change the subject or sender of a draft campaign?
  - id: deleteCampaign
    intent: Delete a draft marketing campaign
    question: How do I delete a draft campaign I no longer need?
  - id: duplicateCampaign
    intent: Duplicate a marketing campaign
    question: How do I make a copy of an existing campaign?
  - id: sendCampaign
    intent: Send a draft marketing campaign
    question: How do I send a draft campaign immediately?
  - id: unscheduleCampaign
    intent: Cancel a scheduled campaign
    question: How do I cancel a campaign that is scheduled to send?
  phrasing_ops: 11
  slug: ahasend-campaigns-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Read, create, update, batch upsert, and delete account-global contacts
  name: AhaSend Contacts API
  phrasing_intents:
  - id: createContact
    intent: Create an account-wide contact
    question: How do I add a new contact to my account without adding them to a list?
  - id: getContacts
    intent: List account-wide contacts
    question: Which contacts exist across my whole account?
  - id: batchUpsertContacts
    intent: Create or update many contacts at once
    question: Can I upsert up to 1,000 contacts in one request?
  - id: getContact
    intent: Get one account contact
    question: How do I look up a single contact by email?
  - id: updateContact
    intent: Update an existing contact
    question: How do I change a contact's name or status?
  - id: deleteContact
    intent: Permanently delete a contact
    question: How do I permanently remove a contact from my account?
  phrasing_ops: 6
  slug: ahasend-contacts-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Manage contact lists and the contacts on them
  name: AhaSend Lists API
  phrasing_intents:
  - id: getLists
    intent: List the account's contact lists
    question: What contact lists exist in my account?
  - id: createList
    intent: Create a contact list
    question: How do I create a new list to send campaigns to?
  - id: getList
    intent: Get a contact list
    question: How many members does a particular list have?
  - id: updateList
    intent: Update a contact list
    question: How do I rename a list or change its description?
  - id: deleteList
    intent: Delete a contact list
    question: How do I delete a list I no longer use?
  - id: getListContacts
    intent: List the members of a list
    question: Who is on a particular list?
  - id: batchAddListContacts
    intent: Add many contacts to a list at once
    question: How do I bulk add existing contacts to a list?
  - id: upsertListContact
    intent: Add or update a contact on a list
    question: How do I add an existing contact to a list?
  phrasing_ops: 10
  slug: ahasend-lists-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: Create, change, publish and delete the account's transactional templates, and read them with their drafts, their published versions and the variables a send must supply
  name: AhaSend Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List transactional email templates
    question: Which transactional email templates exist in my account?
  - id: createTemplate
    intent: Create a transactional email template
    question: How do I create a new transactional email template for my account?
  - id: getTemplate
    intent: Get a transactional template's published copy
    question: What subject, from address and content does my published email template have?
  - id: updateTemplate
    intent: Update a transactional template's draft
    question: How do I change the subject line of an email template before it is published?
  - id: deleteTemplate
    intent: Delete a transactional template
    question: How do I delete an email template so no more sends can use it?
  - id: getTemplateDraft
    intent: Get a template's unpublished draft
    question: What changes have I made to a template that aren't published yet?
  - id: discardTemplateDraft
    intent: Discard a template's draft
    question: How do I throw away the draft of an email template without publishing it?
  - id: publishTemplate
    intent: Publish a template's draft
    question: How do I publish the draft of a transactional template so sends use it?
  phrasing_ops: 11
  slug: ahasend-templates-api
- baseURL: https://api.ahasend.com
  baseurl_source: declared
  description: The Subaccounts API from AhaSend — 8 operation(s) for subaccounts.
  name: AhaSend Subaccounts API
  phrasing_intents:
  - id: listSubAccounts
    intent: List sub accounts
    question: Which sub accounts sit under my parent account?
  - id: createSubAccount
    intent: Create a sub account
    question: How do I set up a separate sub account for one of my customers?
  - id: getSubAccountsUsage
    intent: See usage and cost per sub account
    question: How much has each sub account used this billing period?
  - id: getSubAccount
    intent: View one sub account
    question: What name, website and monthly cap does a particular sub account have?
  - id: updateSubAccount
    intent: Change a sub account's settings
    question: How do I raise the monthly cap on an existing sub account?
  - id: deleteSubAccount
    intent: Delete a sub account
    question: How do I shut down a sub account for a customer who left?
  - id: suspendSubAccount
    intent: Suspend a sub account
    question: How do I temporarily stop a sub account from sending?
  - id: unsuspendSubAccount
    intent: Reactivate a suspended sub account
    question: How do I restore a sub account that I suspended earlier?
  phrasing_ops: 13
  slug: ahasend-subaccounts-api
artifact_total: 271
asyncapis:
- description: 'AhaSend webhook events documentation. This specification describes all webhook events that AhaSend sends to your configured webhook URLs. ## Overview Webhooks are HTTP callbacks that AhaSend sends to '
  name: AhaSend Webhooks
  slug: ahasend-webhooks-openapi
- description: ''
  name: Ahasend Webhooks
  slug: ahasend-webhooks
collections:
- collection_type: postman
  name: AhaSend API v2 Accounts API
  slug: postman-ahasend-accounts-api
- collection_type: postman
  name: AhaSend API v2 Accounts API Keys API
  slug: postman-ahasend-api-keys-api
- collection_type: postman
  name: AhaSend API v2 Accounts Domains API
  slug: postman-ahasend-domains-api
- collection_type: postman
  name: AhaSend API v2 Accounts Email API
  slug: postman-ahasend-email-api
- collection_type: postman
  name: AhaSend API v2 Accounts Messages API
  slug: postman-ahasend-messages-api
- collection_type: postman
  name: AhaSend API v2 Accounts Routes API
  slug: postman-ahasend-routes-api
- collection_type: postman
  name: AhaSend API v2 Accounts SMTP Credentials API
  slug: postman-ahasend-smtp-credentials-api
- collection_type: postman
  name: AhaSend API v2 Accounts Statistics API
  slug: postman-ahasend-statistics-api
- collection_type: postman
  name: AhaSend API v2 Accounts Suppressions API
  slug: postman-ahasend-suppressions-api
- collection_type: postman
  name: AhaSend API v2 Accounts Utility API
  slug: postman-ahasend-utility-api
- collection_type: postman
  name: AhaSend API v2 Accounts Webhooks API
  slug: postman-ahasend-webhooks-api
- collection_type: open
  name: AhaSend API v2 Accounts API
  slug: open-ahasend-accounts-api
- collection_type: open
  name: AhaSend API v2 Accounts API Keys API
  slug: open-ahasend-api-keys-api
- collection_type: open
  name: AhaSend API v2 Accounts Domains API
  slug: open-ahasend-domains-api
- collection_type: open
  name: AhaSend API v2 Accounts Email API
  slug: open-ahasend-email-api
- collection_type: open
  name: AhaSend API v2 Accounts Messages API
  slug: open-ahasend-messages-api
- collection_type: open
  name: AhaSend API v2 Accounts Routes API
  slug: open-ahasend-routes-api
- collection_type: open
  name: AhaSend API v2 Accounts SMTP Credentials API
  slug: open-ahasend-smtp-credentials-api
- collection_type: open
  name: AhaSend API v2 Accounts Statistics API
  slug: open-ahasend-statistics-api
- collection_type: open
  name: AhaSend API v2 Accounts Suppressions API
  slug: open-ahasend-suppressions-api
- collection_type: open
  name: AhaSend API v2 Accounts Utility API
  slug: open-ahasend-utility-api
- collection_type: open
  name: AhaSend API v2 Accounts Webhooks API
  slug: open-ahasend-webhooks-api
- collection_type: open
  name: AhaSend Email API
  slug: open-ahasend
common:
- group: agent
  href: https://artifacts.apis.io/ahasend/mcp/ahasend-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/ahasend-hosted-mcp.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://ahasend.com/pricing
- group: commercial
  href: https://artifacts.apis.io/ahasend/finops/ahasend-finops.yml
  title: ''
  type: FinOps
  url: finops/ahasend-finops.yml
- group: other
  href: https://artifacts.apis.io/ahasend/capabilities/ahasend-capability-edges.yml
  title: AhaSend Business Capability Map
  type: CapabilityMap
  url: capabilities/ahasend-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ahasend/overlays/ahasend-sub-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ahasend-sub-accounts-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://ahasend.com/
- group: auth
  href: https://artifacts.apis.io/ahasend/security/ahasend-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ahasend-trust-center.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ahasend/overview
- group: agent
  href: https://artifacts.apis.io/ahasend/agentic-access/ahasend-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ahasend-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ahasend/security/ahasend-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ahasend-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ahasend/security/ahasend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ahasend-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ahasend/authentication/ahasend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ahasend-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ahasend
- group: commercial
  title: AhaSend Pricing
  type: Pricing
  url: https://ahasend.com/pricing
- group: company
  title: AhaSend Blog
  type: Blog
  url: https://ahasend.com/blog
- group: operate
  title: AhaSend Help Center
  type: Support
  url: https://ahasend.com/help
- group: commercial
  title: AhaSend Privacy Policy
  type: PrivacyPolicy
  url: https://ahasend.com/privacy
- group: commercial
  title: AhaSend Terms of Service
  type: TermsOfService
  url: https://ahasend.com/terms
- group: start
  title: AhaSend Sign Up
  type: Signup
  url: https://dash.ahasend.com/user/register
- group: start
  title: AhaSend Login
  type: Login
  url: https://dash.ahasend.com/user/login
- group: build
  title: AhaSend GitHub Organization
  type: GitHubOrganization
  url: https://github.com/AhaSend
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/AhaSend/ahasend-go
- group: build
  title: AhaSend CLI
  type: CLI
  url: https://github.com/AhaSend/ahasend-cli
- group: build
  title: AhaSend WordPress Plugin
  type: Integrations
  url: https://github.com/AhaSend/wordpress-plugin
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/AhaSend/ahasend-java-client
- group: other
  title: AhaSend Affiliate Program
  type: Affiliate
  url: https://ahasend.com/affiliates
- group: design
  href: https://artifacts.apis.io/ahasend/rules/ahasend-spectral-rules.yml
  title: AhaSend Spectral Rules
  type: SpectralRules
  url: rules/ahasend-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ahasend/vocabulary/ahasend-vocabulary.yaml
  title: AhaSend Vocabulary
  type: Vocabulary
  url: vocabulary/ahasend-vocabulary.yaml
- group: agent
  href: https://artifacts.apis.io/ahasend/llms/ahasend-llms.txt
  title: AhaSend llms.txt
  type: LLMsTxt
  url: llms/ahasend-llms.txt
- group: build
  href: https://artifacts.apis.io/ahasend/packages/ahasend-packages.yml
  title: AhaSend Client Libraries
  type: Packages
  url: packages/ahasend-packages.yml
- group: build
  href: https://artifacts.apis.io/ahasend/packages/ahasend-packages.yml
  title: AhaSend SDK Inventory
  type: SDKs
  url: packages/ahasend-packages.yml
- group: design
  href: https://artifacts.apis.io/ahasend/conventions/ahasend-conventions.yml
  title: AhaSend API Conventions
  type: Conventions
  url: conventions/ahasend-conventions.yml
- group: design
  href: https://artifacts.apis.io/ahasend/conventions/ahasend-conventions.yml
  title: AhaSend Request Idempotency
  type: Idempotency
  url: conventions/ahasend-conventions.yml
- group: design
  href: https://artifacts.apis.io/ahasend/errors/ahasend-problem-types.yml
  title: AhaSend Error Catalog
  type: ErrorCatalog
  url: errors/ahasend-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ahasend/lifecycle/ahasend-lifecycle.yml
  title: AhaSend API Lifecycle
  type: Lifecycle
  url: lifecycle/ahasend-lifecycle.yml
- group: operate
  title: AhaSend Status
  type: StatusPage
  url: https://status.ahasend.com
- group: operate
  title: AhaSend Changelog
  type: ChangeLog
  url: https://ahasend.com/docs/changelog
- group: operate
  href: https://artifacts.apis.io/ahasend/changelog/ahasend-changelog.yml
  title: AhaSend Changelog Digest
  type: ChangeLog
  url: changelog/ahasend-changelog.yml
- group: operate
  title: AhaSend Roadmap
  type: Roadmap
  url: https://ahasend.com/docs/roadmap
- group: auth
  href: https://artifacts.apis.io/ahasend/scopes/ahasend-scopes.yml
  title: AhaSend API Key Scopes
  type: OAuthScopes
  url: scopes/ahasend-scopes.yml
- group: design
  href: https://artifacts.apis.io/ahasend/conformance/ahasend-conformance.yml
  title: AhaSend Standards Conformance
  type: Conformance
  url: conformance/ahasend-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ahasend/conformance/ahasend-conformance.yml
  title: AhaSend Compliance Posture
  type: Compliance
  url: conformance/ahasend-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ahasend/security/ahasend-vulnerability-disclosure.yml
  title: AhaSend Responsible Disclosure
  type: Security
  url: security/ahasend-vulnerability-disclosure.yml
- group: start
  href: https://artifacts.apis.io/ahasend/sandbox/ahasend-sandbox.yml
  title: AhaSend Sandbox Mode
  type: Sandbox
  url: sandbox/ahasend-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ahasend/asyncapi/ahasend-webhooks.yml
  title: AhaSend Webhook Events
  type: Webhooks
  url: asyncapi/ahasend-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ahasend/data-model/ahasend-data-model.yml
  title: AhaSend Data Model
  type: DataModel
  url: data-model/ahasend-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ahasend/rate-limits/ahasend-rate-limits.yml
  title: AhaSend Rate Limits
  type: RateLimits
  url: rate-limits/ahasend-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ahasend/plans/ahasend-plans-pricing.yml
  title: AhaSend Plans and Pricing
  type: Plans
  url: plans/ahasend-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ahasend/skills/_index.yml
  title: AhaSend Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/ahasend/cli/ahasend-cli.yml
  title: AhaSend CLI Reference
  type: CLI
  url: cli/ahasend-cli.yml
- group: start
  title: AhaSend Developer Documentation
  type: DeveloperPortal
  url: https://ahasend.com/docs
- group: build
  title: AhaSend Integrations
  type: Integrations
  url: https://ahasend.com/integration
- group: operate
  title: AhaSend Discord
  type: Community
  url: https://discord.com/invite/WN4puKFqAA
- group: commercial
  title: AhaSend Data Processing Agreement
  type: DataProcessingAgreement
  url: https://ahasend.com/dpa
- group: commercial
  href: https://artifacts.apis.io/ahasend/terms/ahasend-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ahasend-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ahasend/privacy/ahasend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ahasend-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ahasend/compliance/ahasend-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ahasend-compliance.yml
- group: other
  href: https://artifacts.apis.io/ahasend/eligibility/ahasend-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ahasend-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ahasend/ai-preferences/ahasend-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ahasend-ai-preferences.yml
created: '2025-02-06'
description: AhaSend is a developer-focused transactional email platform providing fast, reliable email delivery via REST API and SMTP relay. It offers features including email tracking, webhooks, email routing, suppression management, domain management, SMTP credentials, and detailed delivery statistics.
examples:
- key_count: 1
  name: Api Access Denied Response Example
  slug: api-access-denied-response-example
- key_count: 4
  name: Api Attachment Example
  slug: api-attachment-example
- key_count: 1
  name: Api Bad Request Response Example
  slug: api-bad-request-response-example
- key_count: 2
  name: Api Contact Example
  slug: api-contact-example
- key_count: 4
  name: Api Content Example
  slug: api-content-example
- key_count: 3
  name: Api Email Example
  slug: api-email-example
- key_count: 4
  name: Api Successful Response Example
  slug: api-successful-response-example
- key_count: 4
  name: Openapi V2 Account Example
  slug: openapi-v2-account-example
- key_count: 2
  name: Openapi V2 Account Members Response Example
  slug: openapi-v2-account-members-response-example
- key_count: 3
  name: Openapi V2 Add Member Request Example
  slug: openapi-v2-add-member-request-example
- key_count: 2
  name: Openapi V2 Address Example
  slug: openapi-v2-address-example
- key_count: 4
  name: Openapi V2 Api Key Example
  slug: openapi-v2-api-key-example
- key_count: 4
  name: Openapi V2 Api Key Scope Example
  slug: openapi-v2-api-key-scope-example
- key_count: 4
  name: Openapi V2 Attachment Example
  slug: openapi-v2-attachment-example
- key_count: 2
  name: Openapi V2 Bounce Example
  slug: openapi-v2-bounce-example
- key_count: 3
  name: Openapi V2 Bounce Statistics Example
  slug: openapi-v2-bounce-statistics-example
- key_count: 2
  name: Openapi V2 Bounce Statistics Response Example
  slug: openapi-v2-bounce-statistics-response-example
- key_count: 2
  name: Openapi V2 Create Api Key Request Example
  slug: openapi-v2-create-api-key-request-example
- key_count: 4
  name: Openapi V2 Create Conversation Message Request Example
  slug: openapi-v2-create-conversation-message-request-example
- key_count: 4
  name: Openapi V2 Create Domain Request Example
  slug: openapi-v2-create-domain-request-example
- key_count: 4
  name: Openapi V2 Create Message Request Example
  slug: openapi-v2-create-message-request-example
- key_count: 2
  name: Openapi V2 Create Message Response Example
  slug: openapi-v2-create-message-response-example
- key_count: 4
  name: Openapi V2 Create Route Request Example
  slug: openapi-v2-create-route-request-example
- key_count: 4
  name: Openapi V2 Create Single Message Response Example
  slug: openapi-v2-create-single-message-response-example
- key_count: 4
  name: Openapi V2 Create Smtp Credential Request Example
  slug: openapi-v2-create-smtp-credential-request-example
- key_count: 4
  name: Openapi V2 Create Suppression Request Example
  slug: openapi-v2-create-suppression-request-example
- key_count: 2
  name: Openapi V2 Create Suppression Response Example
  slug: openapi-v2-create-suppression-response-example
- key_count: 4
  name: Openapi V2 Create Webhook Request Example
  slug: openapi-v2-create-webhook-request-example
- key_count: 4
  name: Openapi V2 Deliverability Statistics Example
  slug: openapi-v2-deliverability-statistics-example
- key_count: 2
  name: Openapi V2 Deliverability Statistics Response Example
  slug: openapi-v2-deliverability-statistics-response-example
- key_count: 3
  name: Openapi V2 Delivery Event Example
  slug: openapi-v2-delivery-event-example
- key_count: 2
  name: Openapi V2 Delivery Time Example
  slug: openapi-v2-delivery-time-example
- key_count: 4
  name: Openapi V2 Delivery Time Statistics Example
  slug: openapi-v2-delivery-time-statistics-example
- key_count: 2
  name: Openapi V2 Delivery Time Statistics Response Example
  slug: openapi-v2-delivery-time-statistics-response-example
- key_count: 4
  name: Openapi V2 Dns Record Example
  slug: openapi-v2-dns-record-example
- key_count: 4
  name: Openapi V2 Domain Example
  slug: openapi-v2-domain-example
- key_count: 4
  name: Openapi V2 Message Attachment Example
  slug: openapi-v2-message-attachment-example
- key_count: 3
  name: Openapi V2 Message Content Parsed Example
  slug: openapi-v2-message-content-parsed-example
- key_count: 2
  name: Openapi V2 Message Content Part Example
  slug: openapi-v2-message-content-part-example
- key_count: 2
  name: Openapi V2 Message Schedule Example
  slug: openapi-v2-message-schedule-example
- key_count: 4
  name: Openapi V2 Message Summary Example
  slug: openapi-v2-message-summary-example
- key_count: 3
  name: Openapi V2 Paginated Api Keys Response Example
  slug: openapi-v2-paginated-api-keys-response-example
- key_count: 3
  name: Openapi V2 Paginated Domains Response Example
  slug: openapi-v2-paginated-domains-response-example
- key_count: 3
  name: Openapi V2 Paginated Messages Response Example
  slug: openapi-v2-paginated-messages-response-example
- key_count: 3
  name: Openapi V2 Paginated Routes Response Example
  slug: openapi-v2-paginated-routes-response-example
- key_count: 3
  name: Openapi V2 Paginated Smtp Credentials Response Example
  slug: openapi-v2-paginated-smtp-credentials-response-example
- key_count: 3
  name: Openapi V2 Paginated Suppressions Response Example
  slug: openapi-v2-paginated-suppressions-response-example
- key_count: 3
  name: Openapi V2 Paginated Webhooks Response Example
  slug: openapi-v2-paginated-webhooks-response-example
- key_count: 3
  name: Openapi V2 Pagination Info Example
  slug: openapi-v2-pagination-info-example
- key_count: 3
  name: Openapi V2 Recipient Example
  slug: openapi-v2-recipient-example
- key_count: 2
  name: Openapi V2 Retention Example
  slug: openapi-v2-retention-example
- key_count: 4
  name: Openapi V2 Route Example
  slug: openapi-v2-route-example
- key_count: 4
  name: Openapi V2 Smtp Credential Example
  slug: openapi-v2-smtp-credential-example
- key_count: 4
  name: Openapi V2 Suppression Example
  slug: openapi-v2-suppression-example
- key_count: 2
  name: Openapi V2 Tracking Example
  slug: openapi-v2-tracking-example
- key_count: 4
  name: Openapi V2 Update Account Request Example
  slug: openapi-v2-update-account-request-example
- key_count: 2
  name: Openapi V2 Update Api Key Request Example
  slug: openapi-v2-update-api-key-request-example
- key_count: 4
  name: Openapi V2 Update Domain Request Example
  slug: openapi-v2-update-domain-request-example
- key_count: 4
  name: Openapi V2 Update Route Request Example
  slug: openapi-v2-update-route-request-example
- key_count: 4
  name: Openapi V2 Update Webhook Request Example
  slug: openapi-v2-update-webhook-request-example
- key_count: 4
  name: Openapi V2 User Account Example
  slug: openapi-v2-user-account-example
- key_count: 4
  name: Openapi V2 Webhook Example
  slug: openapi-v2-webhook-example
features:
- description: Fast delivery of transactional emails including OTPs and confirmations, targeting sub-2-second delivery to Gmail at 99th percentile.
  name: Transactional Email Delivery
- description: Track email opens and link clicks with real-time analytics.
  name: Email Tracking
- description: Real-time webhook events for delivery, bounces, opens, clicks, and account alerts.
  name: Webhook Notifications
- description: Route incoming emails to HTTP endpoints with automatic parsing of signatures and quoted replies.
  name: Email Routing
- description: Automated handling of bounces, complaints, and unsubscribes with suppression lists.
  name: Suppression Management
- description: Manage sending domains including DNS validation, DKIM rotation, and whitelabeling.
  name: Domain Management
- description: Compatible SMTP relay supporting any programming language or software.
  name: SMTP Relay
- description: Free dedicated IPs for high-volume senders exceeding 300k emails per month.
  name: Dedicated IPs
- description: Archive emails to S3-compatible storage with configurable retention policies.
  name: S3-Compatible Archiving
- description: Enterprise single sign-on via OpenID Connect with granular API credential scoping.
  name: SSO with OIDC
finops:
- has_sources: true
  method: derived
  name: AhaSend Finops
  primary_unit: emails
  service_category: ''
  slug: ahasend-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ahasend.png
integrations:
- description: Native Node.js integration with code examples and SDK support.
  name: Node.js
- description: Python integration examples for sending emails via API or SMTP.
  name: Python
- description: PHP integration including Symfony Mailer transport support.
  name: PHP / Symfony
- description: Ruby integration with Rails ActionMailer transport.
  name: Ruby on Rails
- description: Official Go SDK for the AhaSend API.
  name: Go
- description: WordPress plugin for routing site emails through AhaSend.
  name: WordPress
- description: Java client generated from OpenAPI spec.
  name: Java
json_schemas:
- name: AccessDeniedResponse
  property_count: 1
  slug: api-access-denied-response
- name: Attachment
  property_count: 5
  slug: api-attachment
- name: BadRequestResponse
  property_count: 1
  slug: api-bad-request-response
- name: Contact
  property_count: 2
  slug: api-contact
- name: Content
  property_count: 6
  slug: api-content
- name: Email
  property_count: 3
  slug: api-email
- name: SuccessfulResponse
  property_count: 4
  slug: api-successful-response
- name: AccountMembersResponse
  property_count: 2
  slug: openapi-v2-account-members-response
- name: Account
  property_count: 13
  slug: openapi-v2-account
- name: AddMemberRequest
  property_count: 3
  slug: openapi-v2-add-member-request
- name: Address
  property_count: 2
  slug: openapi-v2-address
- name: APIKey
  property_count: 10
  slug: openapi-v2-api-key
- name: APIKeyScope
  property_count: 6
  slug: openapi-v2-api-key-scope
- name: Attachment
  property_count: 6
  slug: openapi-v2-attachment
- name: Bounce
  property_count: 2
  slug: openapi-v2-bounce
- name: BounceStatisticsResponse
  property_count: 2
  slug: openapi-v2-bounce-statistics-response
- name: BounceStatistics
  property_count: 3
  slug: openapi-v2-bounce-statistics
- name: CreateAPIKeyRequest
  property_count: 2
  slug: openapi-v2-create-api-key-request
- name: CreateConversationMessageRequest
  property_count: 17
  slug: openapi-v2-create-conversation-message-request
- name: CreateDomainRequest
  property_count: 7
  slug: openapi-v2-create-domain-request
- name: CreateMessageRequest
  property_count: 16
  slug: openapi-v2-create-message-request
- name: CreateMessageResponse
  property_count: 2
  slug: openapi-v2-create-message-response
- name: CreateRouteRequest
  property_count: 8
  slug: openapi-v2-create-route-request
- name: CreateSingleMessageResponse
  property_count: 6
  slug: openapi-v2-create-single-message-response
- name: CreateSMTPCredentialRequest
  property_count: 4
  slug: openapi-v2-create-smtp-credential-request
- name: CreateSuppressionRequest
  property_count: 4
  slug: openapi-v2-create-suppression-request
- name: CreateSuppressionResponse
  property_count: 2
  slug: openapi-v2-create-suppression-response
- name: CreateWebhookRequest
  property_count: 15
  slug: openapi-v2-create-webhook-request
- name: DeliverabilityStatisticsResponse
  property_count: 2
  slug: openapi-v2-deliverability-statistics-response
- name: DeliverabilityStatistics
  property_count: 10
  slug: openapi-v2-deliverability-statistics
- name: DeliveryEvent
  property_count: 3
  slug: openapi-v2-delivery-event
- name: DeliveryTime
  property_count: 2
  slug: openapi-v2-delivery-time
- name: DeliveryTimeStatisticsResponse
  property_count: 2
  slug: openapi-v2-delivery-time-statistics-response
- name: DeliveryTimeStatistics
  property_count: 5
  slug: openapi-v2-delivery-time-statistics
- name: DNSRecord
  property_count: 5
  slug: openapi-v2-dns-record
- name: Domain
  property_count: 15
  slug: openapi-v2-domain
- name: MessageAttachment
  property_count: 4
  slug: openapi-v2-message-attachment
- name: MessageContentParsed
  property_count: 3
  slug: openapi-v2-message-content-parsed
- name: MessageContentPart
  property_count: 2
  slug: openapi-v2-message-content-part
- name: MessageSchedule
  property_count: 2
  slug: openapi-v2-message-schedule
- name: Message
  property_count: 2
  slug: openapi-v2-message
- name: MessageSummary
  property_count: 23
  slug: openapi-v2-message-summary
- name: PaginatedAPIKeysResponse
  property_count: 3
  slug: openapi-v2-paginated-api-keys-response
- name: PaginatedDomainsResponse
  property_count: 3
  slug: openapi-v2-paginated-domains-response
- name: PaginatedMessagesResponse
  property_count: 3
  slug: openapi-v2-paginated-messages-response
- name: PaginatedRoutesResponse
  property_count: 3
  slug: openapi-v2-paginated-routes-response
- name: PaginatedSMTPCredentialsResponse
  property_count: 3
  slug: openapi-v2-paginated-smtp-credentials-response
- name: PaginatedSuppressionsResponse
  property_count: 3
  slug: openapi-v2-paginated-suppressions-response
- name: PaginatedWebhooksResponse
  property_count: 3
  slug: openapi-v2-paginated-webhooks-response
- name: PaginationInfo
  property_count: 3
  slug: openapi-v2-pagination-info
- name: Recipient
  property_count: 3
  slug: openapi-v2-recipient
- name: Retention
  property_count: 2
  slug: openapi-v2-retention
- name: Route
  property_count: 16
  slug: openapi-v2-route
- name: SMTPCredential
  property_count: 9
  slug: openapi-v2-smtp-credential
- name: Suppression
  property_count: 8
  slug: openapi-v2-suppression
- name: Tracking
  property_count: 2
  slug: openapi-v2-tracking
- name: UpdateAccountRequest
  property_count: 9
  slug: openapi-v2-update-account-request
- name: UpdateAPIKeyRequest
  property_count: 2
  slug: openapi-v2-update-api-key-request
- name: UpdateDomainRequest
  property_count: 5
  slug: openapi-v2-update-domain-request
- name: UpdateRouteRequest
  property_count: 8
  slug: openapi-v2-update-route-request
- name: UpdateWebhookRequest
  property_count: 15
  slug: openapi-v2-update-webhook-request
- name: UserAccount
  property_count: 6
  slug: openapi-v2-user-account
- name: Webhook
  property_count: 23
  slug: openapi-v2-webhook
json_structures:
- name: Api Access Denied Response Structure
  property_count: 1
  slug: api-access-denied-response-structure
- name: Api Attachment Structure
  property_count: 5
  slug: api-attachment-structure
- name: Api Bad Request Response Structure
  property_count: 1
  slug: api-bad-request-response-structure
- name: Api Contact Structure
  property_count: 2
  slug: api-contact-structure
- name: Api Content Structure
  property_count: 6
  slug: api-content-structure
- name: Api Email Structure
  property_count: 3
  slug: api-email-structure
- name: Api Successful Response Structure
  property_count: 4
  slug: api-successful-response-structure
- name: Openapi V2 Account Members Response Structure
  property_count: 2
  slug: openapi-v2-account-members-response-structure
- name: Openapi V2 Account Structure
  property_count: 13
  slug: openapi-v2-account-structure
- name: Openapi V2 Add Member Request Structure
  property_count: 3
  slug: openapi-v2-add-member-request-structure
- name: Openapi V2 Address Structure
  property_count: 2
  slug: openapi-v2-address-structure
- name: Openapi V2 Api Key Scope Structure
  property_count: 6
  slug: openapi-v2-api-key-scope-structure
- name: Openapi V2 Api Key Structure
  property_count: 10
  slug: openapi-v2-api-key-structure
- name: Openapi V2 Attachment Structure
  property_count: 6
  slug: openapi-v2-attachment-structure
- name: Openapi V2 Bounce Statistics Response Structure
  property_count: 2
  slug: openapi-v2-bounce-statistics-response-structure
- name: Openapi V2 Bounce Statistics Structure
  property_count: 3
  slug: openapi-v2-bounce-statistics-structure
- name: Openapi V2 Bounce Structure
  property_count: 2
  slug: openapi-v2-bounce-structure
- name: Openapi V2 Create Api Key Request Structure
  property_count: 2
  slug: openapi-v2-create-api-key-request-structure
- name: Openapi V2 Create Conversation Message Request Structure
  property_count: 17
  slug: openapi-v2-create-conversation-message-request-structure
- name: Openapi V2 Create Domain Request Structure
  property_count: 7
  slug: openapi-v2-create-domain-request-structure
- name: Openapi V2 Create Message Request Structure
  property_count: 16
  slug: openapi-v2-create-message-request-structure
- name: Openapi V2 Create Message Response Structure
  property_count: 2
  slug: openapi-v2-create-message-response-structure
- name: Openapi V2 Create Route Request Structure
  property_count: 8
  slug: openapi-v2-create-route-request-structure
- name: Openapi V2 Create Single Message Response Structure
  property_count: 6
  slug: openapi-v2-create-single-message-response-structure
- name: Openapi V2 Create Smtp Credential Request Structure
  property_count: 4
  slug: openapi-v2-create-smtp-credential-request-structure
- name: Openapi V2 Create Suppression Request Structure
  property_count: 4
  slug: openapi-v2-create-suppression-request-structure
- name: Openapi V2 Create Suppression Response Structure
  property_count: 2
  slug: openapi-v2-create-suppression-response-structure
- name: Openapi V2 Create Webhook Request Structure
  property_count: 15
  slug: openapi-v2-create-webhook-request-structure
- name: Openapi V2 Deliverability Statistics Response Structure
  property_count: 2
  slug: openapi-v2-deliverability-statistics-response-structure
- name: Openapi V2 Deliverability Statistics Structure
  property_count: 10
  slug: openapi-v2-deliverability-statistics-structure
- name: Openapi V2 Delivery Event Structure
  property_count: 3
  slug: openapi-v2-delivery-event-structure
- name: Openapi V2 Delivery Time Statistics Response Structure
  property_count: 2
  slug: openapi-v2-delivery-time-statistics-response-structure
- name: Openapi V2 Delivery Time Statistics Structure
  property_count: 5
  slug: openapi-v2-delivery-time-statistics-structure
- name: Openapi V2 Delivery Time Structure
  property_count: 2
  slug: openapi-v2-delivery-time-structure
- name: Openapi V2 Dns Record Structure
  property_count: 5
  slug: openapi-v2-dns-record-structure
- name: Openapi V2 Domain Structure
  property_count: 15
  slug: openapi-v2-domain-structure
- name: Openapi V2 Message Attachment Structure
  property_count: 4
  slug: openapi-v2-message-attachment-structure
- name: Openapi V2 Message Content Parsed Structure
  property_count: 3
  slug: openapi-v2-message-content-parsed-structure
- name: Openapi V2 Message Content Part Structure
  property_count: 2
  slug: openapi-v2-message-content-part-structure
- name: Openapi V2 Message Schedule Structure
  property_count: 2
  slug: openapi-v2-message-schedule-structure
- name: Openapi V2 Message Structure
  property_count: 0
  slug: openapi-v2-message-structure
- name: Openapi V2 Message Summary Structure
  property_count: 23
  slug: openapi-v2-message-summary-structure
- name: Openapi V2 Paginated Api Keys Response Structure
  property_count: 3
  slug: openapi-v2-paginated-api-keys-response-structure
- name: Openapi V2 Paginated Domains Response Structure
  property_count: 3
  slug: openapi-v2-paginated-domains-response-structure
- name: Openapi V2 Paginated Messages Response Structure
  property_count: 3
  slug: openapi-v2-paginated-messages-response-structure
- name: Openapi V2 Paginated Routes Response Structure
  property_count: 3
  slug: openapi-v2-paginated-routes-response-structure
- name: Openapi V2 Paginated Smtp Credentials Response Structure
  property_count: 3
  slug: openapi-v2-paginated-smtp-credentials-response-structure
- name: Openapi V2 Paginated Suppressions Response Structure
  property_count: 3
  slug: openapi-v2-paginated-suppressions-response-structure
- name: Openapi V2 Paginated Webhooks Response Structure
  property_count: 3
  slug: openapi-v2-paginated-webhooks-response-structure
- name: Openapi V2 Pagination Info Structure
  property_count: 3
  slug: openapi-v2-pagination-info-structure
- name: Openapi V2 Recipient Structure
  property_count: 3
  slug: openapi-v2-recipient-structure
- name: Openapi V2 Retention Structure
  property_count: 2
  slug: openapi-v2-retention-structure
- name: Openapi V2 Route Structure
  property_count: 16
  slug: openapi-v2-route-structure
- name: Openapi V2 Smtp Credential Structure
  property_count: 9
  slug: openapi-v2-smtp-credential-structure
- name: Openapi V2 Suppression Structure
  property_count: 8
  slug: openapi-v2-suppression-structure
- name: Openapi V2 Tracking Structure
  property_count: 2
  slug: openapi-v2-tracking-structure
- name: Openapi V2 Update Account Request Structure
  property_count: 9
  slug: openapi-v2-update-account-request-structure
- name: Openapi V2 Update Api Key Request Structure
  property_count: 2
  slug: openapi-v2-update-api-key-request-structure
- name: Openapi V2 Update Domain Request Structure
  property_count: 5
  slug: openapi-v2-update-domain-request-structure
- name: Openapi V2 Update Route Request Structure
  property_count: 8
  slug: openapi-v2-update-route-request-structure
- name: Openapi V2 Update Webhook Request Structure
  property_count: 15
  slug: openapi-v2-update-webhook-request-structure
- name: Openapi V2 User Account Structure
  property_count: 6
  slug: openapi-v2-user-account-structure
- name: Openapi V2 Webhook Structure
  property_count: 23
  slug: openapi-v2-webhook-structure
jsonld:
- class_count: 9
  name: Ahasend Api Context
  property_count: 19
  slug: ahasend-api-context
- class_count: 60
  name: Ahasend Openapi V2 Context
  property_count: 129
  slug: ahasend-openapi-v2-context
layout: provider
modified: '2026-08-30'
name: AhaSend
nav: Providers
network: true
overview: 'AhaSend publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Accounts API, API Keys API, Domains API, and 14 more. Tagged areas include Email, Transactional Email, Developer Tools, SMTP, and Webhook.


  The AhaSend catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 2 JSON-LD contexts, and 2 Spectral governance rulesets.


  AhaSend''s developer surface includes pricing, authentication, engineering blog, support, signup flow, CLI, changelog, and 52 more developer resources.'
plans:
- name: AhaSend Plans Pricing
  plan_count: 3
  slug: ahasend-plans-pricing
- name: AhaSend Price Estimates
  plan_count: 0
  slug: ahasend-price-estimates
random_paper: 4
rate_limits:
- limit_count: 8
  name: AhaSend Rate Limits
  slug: ahasend-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AhaSend — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ahasend-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: AhaSend API Rules
  rule_count: 38
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 24
  slug: ahasend-spectral-rules
scopes:
- name: AhaSend Scopes
  scope_count: 51
  slug: ahasend-scopes
  summary_line: 51 scopes
score:
  band: exemplar
  composite: 91.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 81.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 91.61
  coverage:
    artifact_dirs: 48
    catalog_earned: 84.0
    catalog_earned_first_party: 24.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 45.5
    contract_quality: 78.0
    developer_ergonomics: 91.3
    discoverability: 75.0
    operational_transparency: 88.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 91.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 94.1
      total: 17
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
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/ahasend/ahasend-2026-06-20T170542.png
security:
- kind: authentication
  name: AhaSend Authentication
  slug: ahasend-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AhaSend Domain Security
  slug: ahasend-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: AhaSend Vulnerability Disclosure
  slug: ahasend-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: AhaSend Trust Center
  slug: ahasend-trust-center
  summary_line: GDPR, Certified Senders Alliance (CSA), ISO/IEC 27001, SOC 2
skill_count: 5
skills:
- name: ahasend-handle-bounces-and-suppressions
  slug: ahasend-handle-bounces-and-suppressions
  url: https://artifacts.apis.io/ahasend/skills/ahasend-handle-bounces-and-suppressions.md
- name: ahasend-onboard-sending-domain
  slug: ahasend-onboard-sending-domain
  url: https://artifacts.apis.io/ahasend/skills/ahasend-onboard-sending-domain.md
- name: ahasend-provision-sub-account
  slug: ahasend-provision-sub-account
  url: https://artifacts.apis.io/ahasend/skills/ahasend-provision-sub-account.md
- name: ahasend-send-transactional-email
  slug: ahasend-send-transactional-email
  url: https://artifacts.apis.io/ahasend/skills/ahasend-send-transactional-email.md
- name: ahasend-wire-webhook-events
  slug: ahasend-wire-webhook-events
  url: https://artifacts.apis.io/ahasend/skills/ahasend-wire-webhook-events.md
slug: ahasend
tags:
- Email
- Transactional Email
- Developer Tools
- SMTP
- Webhook
use_cases:
- description: Send secure one-time password and password reset links with guaranteed fast delivery.
  name: Password Reset Emails
- description: Deliver account verification emails for new user signups.
  name: Email Verification
- description: Transactional order and shipping confirmation emails for e-commerce.
  name: Order Confirmation Emails
- description: Programmatic email alerts and notifications from applications and infrastructure.
  name: System Alerts
- description: Route and process incoming emails in applications using email routing.
  name: Inbound Email Processing
website: https://ahasend.com/
---
