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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Givebutter Agentic Access
  operation_count: 70
  slug: givebutter-agentic-access
  summary_line: 70 operations · 32 acting
api_count: 1
apis:
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Campaign Members API from Givebutter — 3 operation(s) for campaign members. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Campaign Members API
  phrasing_intents:
  - id: campaigns.members.index
    intent: List a campaign's members
    question: Who are the supporters signed up for a campaign?
  - id: campaigns.members.show
    intent: Get one campaign member
    question: How do I look up a single supporter on a campaign?
  - id: campaigns.members.destroy
    intent: Remove a campaign member
    question: How do I remove a supporter from a campaign?
  phrasing_ops: 3
  slug: givebutter-campaign-members-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Campaign Teams API from Givebutter — 3 operation(s) for campaign teams. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Campaign Teams API
  phrasing_intents:
  - id: campaigns.teams.index
    intent: List teams on a campaign
    question: Which teams are set up on a fundraising campaign?
  - id: campaigns.teams.show
    intent: Get a campaign team
    question: What are the details of one team on a campaign?
  - id: campaigns.teams.destroy
    intent: Delete a campaign team
    question: How do I remove a team from a campaign?
  phrasing_ops: 3
  slug: givebutter-campaign-teams-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Campaign Tickets API from Givebutter — 3 operation(s) for campaign tickets. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Campaign Tickets API
  phrasing_intents:
  - id: campaigns.items.tickets.index
    intent: List a campaign's ticket types
    question: What ticket types are available for a fundraiser campaign?
  - id: campaigns.items.tickets.store
    intent: Create a ticket type for a campaign
    question: How do I add a new ticket type to a fundraiser?
  - id: campaigns.items.tickets.show
    intent: Get one campaign ticket type
    question: What price and quantity does a specific ticket type have?
  phrasing_ops: 3
  slug: givebutter-campaign-tickets-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Campaigns API from Givebutter — 5 operation(s) for campaigns. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Campaigns API
  phrasing_intents:
  - id: campaigns.index
    intent: List fundraising campaigns
    question: Which campaigns do I have set up?
  - id: campaigns.store
    intent: Create a fundraising campaign
    question: How do I create a new fundraising campaign?
  - id: campaigns.show
    intent: Get a campaign
    question: What are the details of one campaign?
  - id: campaigns.update
    intent: Update a campaign
    question: How do I change a campaign's goal or end date?
  - id: campaigns.destroy
    intent: Delete a campaign
    question: How do I delete a campaign?
  phrasing_ops: 5
  slug: givebutter-campaigns-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Contact Activities API from Givebutter — 5 operation(s) for contact activities. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Contact Activities API
  phrasing_intents:
  - id: contacts.activities.index
    intent: List a contact's activities
    question: What has been logged on a contact's profile?
  - id: contacts.activities.store
    intent: Log an activity on a contact
    question: How do I log a phone call or email on a contact?
  - id: contacts.activities.show
    intent: Get a contact activity
    question: What note and type does one activity on a contact have?
  - id: contacts.activities.update
    intent: Update a contact activity
    question: Can I edit the note on an activity I already logged?
  - id: contacts.activities.destroy
    intent: Delete a contact activity
    question: How do I remove an activity from a contact's profile?
  phrasing_ops: 5
  slug: givebutter-contact-activities-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Contact Tags API from Givebutter — 3 operation(s) for contact tags. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Contact Tags API
  phrasing_intents:
  - id: contactTag.store
    intent: Add tags to a contact
    question: How do I tag a supporter so I can segment them later?
  - id: contactTag.destroy
    intent: Remove tags from a contact
    question: Can I take a tag off a supporter?
  - id: contactTag.sync
    intent: Replace a contact's tags
    question: How do I overwrite a supporter's tags with a new set?
  phrasing_ops: 3
  slug: givebutter-contact-tags-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Contacts API from Givebutter — 6 operation(s) for contacts. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Contacts API
  phrasing_intents:
  - id: contacts.index
    intent: List contacts
    question: How do I find all the donors in my database?
  - id: contacts.store
    intent: Create a contact
    question: How do I add a new donor to my database?
  - id: contacts.show
    intent: Get a contact
    question: How do I look up one donor's profile?
  - id: contacts.update
    intent: Update a contact
    question: How do I change an existing donor's phone number?
  - id: contacts.destroy
    intent: Delete a contact
    question: How do I permanently remove a donor from my database?
  - id: contact.restore
    intent: Restore a deleted contact
    question: How do I bring back a donor I deleted by mistake?
  phrasing_ops: 6
  slug: givebutter-contacts-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Funds API from Givebutter — 5 operation(s) for funds. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Funds API
  phrasing_intents:
  - id: funds.index
    intent: List all funds
    question: Which funds have I set up for fundraising?
  - id: funds.store
    intent: Create a fund
    question: How do I create a new fund for a charity campaign?
  - id: funds.show
    intent: Get a fund
    question: What are the details of one fund?
  - id: funds.update
    intent: Update a fund
    question: Can I rename an existing fund?
  - id: funds.destroy
    intent: Delete a fund
    question: How do I delete a fund I no longer need?
  phrasing_ops: 5
  slug: givebutter-funds-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Household Contacts API from Givebutter — 4 operation(s) for household contacts. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Household Contacts API
  phrasing_intents:
  - id: households.contacts.index
    intent: List contacts in a household
    question: Which contacts belong to a household?
  - id: households.contacts.store
    intent: Add a contact to a household
    question: How do I add an existing contact to a household?
  - id: households.contacts.show
    intent: Get a contact in a household
    question: What are the details of one contact in a household?
  - id: households.contacts.destroy
    intent: Remove a contact from a household
    question: How do I remove a contact from a household?
  phrasing_ops: 4
  slug: givebutter-household-contacts-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Households API from Givebutter — 5 operation(s) for households. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Households API
  phrasing_intents:
  - id: households.index
    intent: List households
    question: Which households have a head contact?
  - id: households.store
    intent: Create a household
    question: How do I group contacts into a household?
  - id: households.show
    intent: Get a household
    question: What is the head contact and envelope name of a household?
  - id: households.update
    intent: Update a household
    question: How do I change the head contact of a household?
  - id: households.destroy
    intent: Delete a household
    question: How do I delete a household?
  phrasing_ops: 5
  slug: givebutter-households-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Messages API from Givebutter — 2 operation(s) for messages. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Messages API
  phrasing_intents:
  - id: messages.index
    intent: List all messages
    question: What messages have been sent in my campaigns?
  - id: messages.show
    intent: Get a message
    question: How do I read one message by its ID?
  phrasing_ops: 2
  slug: givebutter-messages-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Payouts API from Givebutter — 2 operation(s) for payouts. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Payouts API
  phrasing_intents:
  - id: payouts.index
    intent: List payouts
    question: Which payouts have been sent to my bank?
  - id: payouts.show
    intent: Get a payout
    question: How do I look up one payout by its number?
  phrasing_ops: 2
  slug: givebutter-payouts-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Pledges API from Givebutter — 2 operation(s) for pledges. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Pledges API
  phrasing_intents:
  - id: pledges.index
    intent: List all pledges
    question: Which pledges have been made to my campaigns?
  - id: pledges.show
    intent: Get a pledge
    question: How do I look up one pledge by its ID?
  phrasing_ops: 2
  slug: givebutter-pledges-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Sso Accounts API from Givebutter — 1 operation(s) for sso accounts. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Sso Accounts API
  phrasing_intents:
  - id: sso.account
    intent: Get the SSO account
    question: How do I get the account details for my single sign-on setup?
  phrasing_ops: 1
  slug: givebutter-sso-accounts-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Sso Campaigns API from Givebutter — 1 operation(s) for sso campaigns. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Sso Campaigns API
  phrasing_intents:
  - id: sso.campaigns.show
    intent: Get a single SSO campaign
    question: How do I look up one SSO campaign by its ID?
  phrasing_ops: 1
  slug: givebutter-sso-campaigns-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Tickets API from Givebutter — 2 operation(s) for tickets. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Tickets API
  phrasing_intents:
  - id: tickets.index
    intent: List all tickets
    question: Which tickets have been issued for my event?
  - id: tickets.show
    intent: Get one ticket
    question: How do I look up a single ticket by its ID?
  phrasing_ops: 2
  slug: givebutter-tickets-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Transactions API from Givebutter — 4 operation(s) for transactions. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Transactions API
  phrasing_intents:
  - id: transactions.index
    intent: List donation transactions
    question: Which donations have come in to my campaigns this month?
  - id: transactions.store
    intent: Record a donation transaction
    question: How do I record a donation that came in through the mail?
  - id: transactions.show
    intent: Get one transaction
    question: What amount and date were on a specific donation?
  - id: transactions.update
    intent: Update a transaction
    question: Can I change the paid-in-date on a donation transaction?
  phrasing_ops: 4
  slug: givebutter-transactions-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Webhook Activities API from Givebutter — 2 operation(s) for webhook activities. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Webhook Activities API
  phrasing_intents:
  - id: webhooks.activities.index
    intent: List a webhook's delivery attempts
    question: Which attempts has a webhook made to deliver its payloads?
  - id: webhooks.activities.show
    intent: Get one webhook delivery attempt
    question: Did a specific webhook attempt to deliver a payload?
  phrasing_ops: 2
  slug: givebutter-webhook-activities-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Webhooks API from Givebutter — 5 operation(s) for webhooks. Split by tag from Givebutter's own published OpenAPI at https://givebutter.com/docs/api.json (harvested 2026-09-12).
  name: Givebutter Webhooks API
  phrasing_intents:
  - id: webhooks.index
    intent: List webhooks
    question: Which webhooks are set up on my account?
  - id: webhooks.store
    intent: Create a webhook
    question: How do I send donation events to my own endpoint?
  - id: webhooks.show
    intent: Get a webhook
    question: What URL and events does a specific webhook use?
  - id: webhooks.update
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: webhooks.destroy
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 5
  slug: givebutter-webhooks-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Campaign Discount Codes API from Givebutter — 2 operation(s) for campaign discount codes.
  name: Givebutter Campaign Discount Codes API
  phrasing_intents:
  - id: campaigns.discount-codes.index
    intent: List a campaign's discount codes
    question: What discount codes have I created for a campaign?
  - id: campaigns.discount-codes.store
    intent: Create a discount code
    question: How do I create a promo code for a campaign?
  - id: campaigns.discount-codes.show
    intent: Get a discount code
    question: What amount and expiry does a specific discount code have?
  - id: campaigns.discount-codes.update
    intent: Update a discount code
    question: Can I change the amount of an existing discount code?
  - id: campaigns.discount-codes.destroy
    intent: Delete a discount code
    question: How do I remove a discount code from a campaign?
  phrasing_ops: 5
  slug: givebutter-campaign-discount-codes-api
- baseURL: https://api.givebutter.com/v1
  baseurl_source: declared
  description: The Recurring Plans API from Givebutter — 2 operation(s) for recurring plans.
  name: Givebutter Recurring Plans API
  phrasing_intents:
  - id: plans.index
    intent: List recurring plans
    question: Which recurring donation plans do I have set up?
  - id: plans.show
    intent: Get a recurring plan
    question: How do I look up one recurring plan by its ID?
  phrasing_ops: 2
  slug: givebutter-recurring-plans-api
artifact_total: 44
asyncapis:
- description: ''
  name: Givebutter Webhooks
  slug: givebutter-webhooks
collections:
- collection_type: open
  name: Givebutter Campaigns API
  slug: open-givebutter-campaigns-api
- collection_type: open
  name: Givebutter Campaigns Contacts API
  slug: open-givebutter-contacts-api
- collection_type: open
  name: Givebutter Campaigns Discount Codes API
  slug: open-givebutter-discount-codes-api
- collection_type: open
  name: Givebutter Campaigns Funds API
  slug: open-givebutter-funds-api
- collection_type: open
  name: Givebutter Campaigns Payouts API
  slug: open-givebutter-payouts-api
- collection_type: open
  name: Givebutter Campaigns Plans API
  slug: open-givebutter-plans-api
- collection_type: open
  name: Givebutter Campaigns Tickets API
  slug: open-givebutter-tickets-api
- collection_type: open
  name: Givebutter Campaigns Transactions API
  slug: open-givebutter-transactions-api
- collection_type: open
  name: Givebutter Campaigns Webhooks API
  slug: open-givebutter-webhooks-api
- collection_type: open
  name: Givebutter API
  slug: open-givebutter
common:
- group: commercial
  href: https://artifacts.apis.io/givebutter/finops/givebutter-finops.yml
  title: ''
  type: FinOps
  url: finops/givebutter-finops.yml
- group: other
  href: https://artifacts.apis.io/givebutter/capabilities/givebutter-capability-edges.yml
  title: Givebutter Business Capability Map
  type: CapabilityMap
  url: capabilities/givebutter-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.givebutter.com/mcp
- group: company
  title: ''
  type: Website
  url: https://givebutter.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.givebutter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.givebutter.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.givebutter.com/api-reference/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.givebutter.com/widgets/getting-started
- group: auth
  href: https://artifacts.apis.io/givebutter/authentication/givebutter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/givebutter-authentication.yml
- group: auth
  href: https://artifacts.apis.io/givebutter/scopes/givebutter-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/givebutter-scopes.yml
- group: design
  href: https://artifacts.apis.io/givebutter/conventions/givebutter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/givebutter-conventions.yml
- group: design
  href: https://artifacts.apis.io/givebutter/errors/givebutter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/givebutter-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/givebutter/rate-limits/givebutter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/givebutter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/givebutter/plans/givebutter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/givebutter-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://givebutter.com/pricing
- group: design
  href: https://artifacts.apis.io/givebutter/lifecycle/givebutter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/givebutter-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.givebutter.com/
- group: design
  href: https://artifacts.apis.io/givebutter/data-model/givebutter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/givebutter-data-model.yml
- group: design
  href: https://artifacts.apis.io/givebutter/conformance/givebutter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/givebutter-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.givebutter.com/
- group: auth
  href: https://artifacts.apis.io/givebutter/security/givebutter-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/givebutter-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/givebutter/security/givebutter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/givebutter-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/givebutter/agentic-access/givebutter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/givebutter-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/givebutter/mcp/givebutter-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/givebutter-mcp.yml
- group: other
  href: https://artifacts.apis.io/givebutter/a2a/givebutter-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/givebutter-a2a.yml
- group: agent
  href: https://artifacts.apis.io/givebutter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/givebutter/well-known/givebutter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/givebutter-well-known.yml
- group: agent
  href: https://artifacts.apis.io/givebutter/llms/givebutter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/givebutter-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.givebutter.com/llms.txt
- group: build
  href: https://artifacts.apis.io/givebutter/packages/givebutter-packages.yml
  title: ''
  type: Packages
  url: packages/givebutter-packages.yml
- group: build
  href: https://artifacts.apis.io/givebutter/packages/givebutter-packages.yml
  title: ''
  type: SDKs
  url: packages/givebutter-packages.yml
- group: design
  href: https://artifacts.apis.io/givebutter/components/givebutter-components.yml
  title: ''
  type: Components
  url: components/givebutter-components.yml
- group: design
  href: https://artifacts.apis.io/givebutter/asyncapi/givebutter-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/givebutter-webhooks.yml
- group: other
  href: https://artifacts.apis.io/givebutter/overlays/givebutter-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/givebutter-openapi-overlay.yaml
- group: operate
  title: ''
  type: Support
  url: https://givebutter.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.givebutter.com/en/
- group: company
  title: ''
  type: Blog
  url: https://givebutter.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://givebutter.com/signup
- group: start
  title: ''
  type: Login
  url: https://givebutter.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://givebutter.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://givebutter.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/givebutter
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/givebutter
- group: build
  title: ''
  type: Integrations
  url: https://givebutter.com/integrations
- group: operate
  title: ''
  type: Contact
  url: mailto:support@givebutter.com
- group: commercial
  href: https://artifacts.apis.io/givebutter/terms/givebutter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/givebutter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/givebutter/privacy/givebutter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/givebutter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/givebutter/eligibility/givebutter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/givebutter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/givebutter/ai-preferences/givebutter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/givebutter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/givebutter/data-license/givebutter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/givebutter-data-license.yml
created: '2025-01-07'
description: Givebutter is a fundraising and donor-management platform for nonprofits, offering donation forms, fundraising pages, events, auctions and a donor CRM at no subscription cost. It publishes a public REST API at api.givebutter.com/v1 described by its own OpenAPI 3.1 (70 operations across campaigns, contacts, households, transactions, funds, payouts, recurring plans, pledges, messages and webhooks), an embeddable widgets library of custom elements, a hosted MCP server at mcp.givebutter.com protected by OAuth 2.1, an A2A agent card and a provider-authored agent skill.
finops:
- has_sources: true
  method: derived
  name: Givebutter Finops
  primary_unit: account
  service_category: ''
  slug: givebutter-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/givebutter.png
layout: provider
mcp_servers:
- description: ''
  name: Givebutter MCP Server
  slug: mcp
modified: '2026-09-12'
name: Givebutter
nav: Providers
network: true
overview: 'Givebutter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Campaign Members API, Campaign Teams API, Campaign Tickets API, and 18 more. Tagged areas include Donations, Fundraising, Non-Profit, CRM, and Payments.


  The Givebutter catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Givebutter''s developer surface includes documentation, API reference, getting-started guide, authentication, pricing, support, engineering blog, and 43 more developer resources.'
plans:
- name: Givebutter Plans Pricing
  plan_count: 10
  slug: givebutter-plans-pricing
- name: Givebutter Price Estimates
  plan_count: 0
  slug: givebutter-price-estimates
random_paper: 9
rate_limits:
- limit_count: 1
  name: Givebutter Rate Limits
  slug: givebutter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Givebutter API Rules
  rule_count: 49
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 8
  slug: givebutter-rules
scopes:
- name: Givebutter Scopes
  scope_count: 6
  slug: givebutter-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.72
  coverage:
    artifact_dirs: 42
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 58.5
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 63.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/givebutter/givebutter-2026-06-20T181853.png
security:
- kind: authentication
  name: Givebutter Authentication
  slug: givebutter-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Givebutter Domain Security
  slug: givebutter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Givebutter Trust Center
  slug: givebutter-trust-center
  summary_line: PCI DSS
skill_count: 1
skills:
- name: Givebutter
  slug: givebutter-givebutter
  url: https://artifacts.apis.io/givebutter/skills/givebutter-givebutter.md
slug: givebutter
tags:
- Donations
- Fundraising
- Non-Profit
- CRM
- Payments
- Webhook
- Event
- A2A
website: https://givebutter.com/
---
