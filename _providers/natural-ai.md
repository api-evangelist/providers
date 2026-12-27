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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 6
  name: Natural AI Agentic Access
  operation_count: 76
  slug: natural-ai-agentic-access
  summary_line: 76 operations · 43 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Agent key management
  name: Natural AI Agent Keys API
  phrasing_intents:
  - id: agentKeys.list
    intent: List agent keys
    question: Which agent keys exist for my agent?
  - id: agentKeys.create
    intent: Create an agent key
    question: How do I create a new agent key for my agent?
  - id: agentKeys.revoke
    intent: Revoke an agent key
    question: Can I revoke an agent key without replacing it?
  - id: agentKeys.rotate
    intent: Rotate an agent key
    question: How do I rotate an agent key to get a replacement?
  phrasing_ops: 4
  slug: natural-ai-agent-keys-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Agent management
  name: Natural AI Agents API
  phrasing_intents:
  - id: agents.create
    intent: Create an agent
    question: How do I create a new agent?
  - id: agents.list
    intent: List agents
    question: Which agents have I created?
  - id: agents.get
    intent: Get an agent
    question: What are the details of one agent?
  - id: agents.update
    intent: Update an agent
    question: Can I rename an agent's handle?
  - id: agents.remove
    intent: Delete an agent
    question: How do I delete an agent and revoke its authorizations?
  phrasing_ops: 5
  slug: natural-ai-agents-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: API key management
  name: Natural AI API Keys API
  phrasing_intents:
  - id: apiKeys.list
    intent: List my API keys
    question: Which API keys have I created?
  - id: apiKeys.create
    intent: Create an API key
    question: How do I generate a new API key for my agent?
  - id: apiKeys.get
    intent: Get an API key
    question: What are the details of a specific API key?
  - id: apiKeys.revoke
    intent: Revoke an API key
    question: How do I revoke an API key I no longer trust?
  phrasing_ops: 4
  slug: natural-ai-api-keys-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Approval review
  name: Natural AI Approvals API
  phrasing_intents:
  - id: approvals.list
    intent: List pending payment approvals
    question: Which payments or transfers are waiting for my agent's approval?
  - id: approvals.get
    intent: Get one approval
    question: What is the status of a specific approval?
  - id: approvals.approve
    intent: Approve a payment or transfer
    question: How does my agent approve a payment that needs review?
  - id: approvals.deny
    intent: Deny a payment or transfer
    question: How does my agent decline a payment under review?
  phrasing_ops: 4
  slug: natural-ai-approvals-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Customer management
  name: Natural AI Customers API
  phrasing_intents:
  - id: customers.list
    intent: List customers who authorized an agent
    question: Which customers have authorized my agent to act for them?
  - id: customers.get
    intent: Get a customer who authorized an agent
    question: What details are stored for a customer who authorized my agent?
  - id: customers.listInvitations
    intent: List pending customer invitations
    question: Which customer invitations are still pending?
  - id: customers.createInvitations
    intent: Invite customers to connect with an agent
    question: How do I invite new customers to connect with my agent?
  - id: customers.revokeInvitation
    intent: Revoke a pending customer invitation
    question: Can I cancel a customer invitation that hasn't been accepted yet?
  - id: customers.revokeAgent
    intent: Remove an agent's access to a customer
    question: How do I stop an agent from acting on a customer's behalf?
  phrasing_ops: 6
  slug: natural-ai-customers-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Webhook event log
  name: Natural AI Events API
  phrasing_intents:
  - id: events.list
    intent: List events
    question: What events has a party created?
  - id: events.get
    intent: Get an event
    question: What happened in a particular event?
  phrasing_ops: 2
  slug: natural-ai-events-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Linked external bank accounts
  name: Natural AI External Accounts API
  phrasing_intents:
  - id: externalAccounts.createFromProcessorToken
    intent: Link a bank account with a Plaid token
    question: How do I connect a customer's bank account to my agent using a Plaid processor token?
  - id: externalAccounts.list
    intent: List linked external accounts
    question: Which bank accounts are linked to my agent?
  - id: externalAccounts.get
    intent: Get a linked external account
    question: What is the status of one linked bank account?
  - id: externalAccounts.remove
    intent: Remove a linked external account
    question: How do I unlink a bank account from my agent?
  phrasing_ops: 4
  slug: natural-ai-external-accounts-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Party invitation management
  name: Natural AI Invitations API
  phrasing_intents:
  - id: invitations.create
    intent: Invite people to a party
    question: How do I invite someone to join a party?
  - id: invitations.list
    intent: List party invitations
    question: Who has been invited to a party?
  - id: invitations.revoke
    intent: Revoke a pending party invitation
    question: Can I cancel an invitation that hasn't been accepted yet?
  phrasing_ops: 3
  slug: natural-ai-invitations-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Party and organization management
  name: Natural AI Parties API
  phrasing_intents:
  - id: parties.get
    intent: Get my party
    question: What is my current party?
  - id: parties.update
    intent: Update my party
    question: How do I update my own party?
  - id: parties.listMembers
    intent: List members of my party
    question: Who are the active members of my party?
  - id: parties.getCompliance
    intent: Check a party's compliance status
    question: Is a given party compliant?
  - id: parties.setHandle
    intent: Set or rename my party's handle
    question: How do I set a handle for my party?
  - id: parties.getLimits
    intent: Get my party's approval limits
    question: What approval limits does my party have?
  - id: parties.setLimits
    intent: Set my party's approval limits
    question: How do I set approval limits on my party?
  - id: parties.disableLimits
    intent: Remove all approval limits from my party
    question: How do I remove every approval limit from my party?
  phrasing_ops: 9
  slug: natural-ai-parties-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Payment management
  name: Natural AI Payments API
  phrasing_intents:
  - id: payments.create
    intent: Send a payment
    question: How do I send money to a recipient?
  - id: payments.list
    intent: List sent payments
    question: Which payments have I sent to a particular party?
  - id: payments.get
    intent: Get a sent payment
    question: What is the status of a payment I sent?
  - id: payments.cancel
    intent: Cancel a pending payment
    question: Can I cancel a payment before the recipient claims it?
  phrasing_ops: 4
  slug: natural-ai-payments-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Transaction activity and history
  name: Natural AI Transactions API
  phrasing_intents:
  - id: transactions.list
    intent: List transactions
    question: Which transactions have been processed for a customer?
  - id: transactions.get
    intent: Get a transaction
    question: What are the details of one transaction?
  phrasing_ops: 2
  slug: natural-ai-transactions-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Deposits and withdrawals
  name: Natural AI Transfers API
  phrasing_intents:
  - id: transfers.initiateDeposit
    intent: Move money from a bank into a wallet
    question: How do I move money from my linked bank into a wallet?
  - id: transfers.initiateWithdrawal
    intent: Withdraw funds from a wallet
    question: How do I move money from a wallet to a linked bank account?
  - id: transfers.initiateInternal
    intent: Move money between two wallets
    question: How do I move funds from one wallet to another?
  - id: transfers.list
    intent: List transfers
    question: What transfers have been made?
  - id: transfers.get
    intent: Get a transfer
    question: What is the status of a specific transfer?
  phrasing_ops: 5
  slug: natural-ai-transfers-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Wallet management
  name: Natural AI Wallets API
  phrasing_intents:
  - id: wallets.list
    intent: List wallets
    question: Which wallets does a party have?
  - id: wallets.create
    intent: Create a standard wallet
    question: How do I create a new wallet?
  - id: wallets.get
    intent: Get a wallet
    question: What are the details of one wallet?
  - id: wallets.update
    intent: Update a wallet's metadata
    question: Can I rename or relabel a wallet?
  - id: wallets.setDefault
    intent: Make a wallet the default
    question: How do I make a wallet the default for a party?
  - id: wallets.freeze
    intent: Freeze a wallet
    question: Can I freeze a wallet so no payments go in?
  - id: wallets.unfreeze
    intent: Unfreeze a frozen wallet
    question: Can I unlock a wallet I froze?
  - id: wallets.attachAgent
    intent: Grant an agent access to a wallet
    question: How do I let an agent send payments from a wallet?
  phrasing_ops: 11
  slug: natural-ai-wallets-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Webhook endpoint management
  name: Natural AI Webhooks API
  phrasing_intents:
  - id: webhooks.create
    intent: Create a webhook endpoint
    question: How do I register a new webhook endpoint for my agent?
  - id: webhooks.list
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: webhooks.get
    intent: Get a webhook endpoint
    question: What URL and signing secret does a specific webhook have?
  - id: webhooks.update
    intent: Update a webhook endpoint
    question: How do I change the URL of an existing webhook?
  - id: webhooks.remove
    intent: Delete a webhook endpoint
    question: How do I remove a webhook endpoint I no longer need?
  - id: webhooks.rotateSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret of a webhook?
  phrasing_ops: 6
  slug: natural-ai-webhooks-api
- baseURL: https://api.natural.com
  baseurl_source: declared
  description: Payment request management
  name: Natural AI Payment Requests API
  phrasing_intents:
  - id: paymentRequests.create
    intent: Send a payment request
    question: How do I ask a customer for a payment?
  - id: paymentRequests.list
    intent: List outgoing payment requests
    question: Which payment requests have I sent out?
  - id: paymentRequests.listIncoming
    intent: List incoming payment requests
    question: What payment requests have been sent to me?
  - id: paymentRequests.get
    intent: Get a payment request
    question: What are the details of a specific payment request?
  - id: paymentRequests.fulfill
    intent: Pay a payment request
    question: How do I pay an invoice a customer sent me?
  - id: paymentRequests.decline
    intent: Decline an incoming payment request
    question: How do I refuse an invoice a customer sent me?
  - id: paymentRequests.cancel
    intent: Cancel an outgoing payment request
    question: How do I cancel a payment request I sent?
  phrasing_ops: 7
  slug: natural-ai-payment-requests-api
artifact_total: 57
asyncapis:
- description: ''
  name: Natural Ai Webhooks
  slug: natural-ai-webhooks
collections:
- collection_type: postman
  name: Natural Agent Keys API
  slug: postman-natural-ai-agent-keys-api
- collection_type: postman
  name: Natural Agent Keys Agents API
  slug: postman-natural-ai-agents-api
- collection_type: postman
  name: Natural Agent Keys API Keys API
  slug: postman-natural-ai-api-keys-api
- collection_type: postman
  name: Natural Agent Keys Approvals API
  slug: postman-natural-ai-approvals-api
- collection_type: postman
  name: Natural Agent Keys Customers API
  slug: postman-natural-ai-customers-api
- collection_type: postman
  name: Natural Agent Keys Events API
  slug: postman-natural-ai-events-api
- collection_type: postman
  name: Natural Agent Keys External Accounts API
  slug: postman-natural-ai-external-accounts-api
- collection_type: postman
  name: Natural Agent Keys Invitations API
  slug: postman-natural-ai-invitations-api
- collection_type: postman
  name: Natural Agent Keys Parties API
  slug: postman-natural-ai-parties-api
- collection_type: postman
  name: Natural Agent Keys PaymentRequests API
  slug: postman-natural-ai-paymentrequests-api
- collection_type: postman
  name: Natural Agent Keys Payments API
  slug: postman-natural-ai-payments-api
- collection_type: postman
  name: Natural Agent Keys Transactions API
  slug: postman-natural-ai-transactions-api
- collection_type: postman
  name: Natural Agent Keys Transfers API
  slug: postman-natural-ai-transfers-api
- collection_type: postman
  name: Natural Agent Keys Wallets API
  slug: postman-natural-ai-wallets-api
- collection_type: postman
  name: Natural Agent Keys Webhooks API
  slug: postman-natural-ai-webhooks-api
- collection_type: open
  name: Natural Agent Keys API
  slug: open-natural-ai-agent-keys-api
- collection_type: open
  name: Natural Agent Keys Agents API
  slug: open-natural-ai-agents-api
- collection_type: open
  name: Natural Agent Keys API Keys API
  slug: open-natural-ai-api-keys-api
- collection_type: open
  name: Natural Agent Keys Approvals API
  slug: open-natural-ai-approvals-api
- collection_type: open
  name: Natural Agent Keys Customers API
  slug: open-natural-ai-customers-api
- collection_type: open
  name: Natural Agent Keys Events API
  slug: open-natural-ai-events-api
- collection_type: open
  name: Natural Agent Keys External Accounts API
  slug: open-natural-ai-external-accounts-api
- collection_type: open
  name: Natural Agent Keys Invitations API
  slug: open-natural-ai-invitations-api
- collection_type: open
  name: Natural Agent Keys Parties API
  slug: open-natural-ai-parties-api
- collection_type: open
  name: Natural Agent Keys PaymentRequests API
  slug: open-natural-ai-paymentrequests-api
- collection_type: open
  name: Natural Agent Keys Payments API
  slug: open-natural-ai-payments-api
- collection_type: open
  name: Natural Agent Keys Transactions API
  slug: open-natural-ai-transactions-api
- collection_type: open
  name: Natural Agent Keys Transfers API
  slug: open-natural-ai-transfers-api
- collection_type: open
  name: Natural Agent Keys Wallets API
  slug: open-natural-ai-wallets-api
- collection_type: open
  name: Natural Agent Keys Webhooks API
  slug: open-natural-ai-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/natural-ai/plans/natural-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/natural-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/natural-ai/capabilities/natural-ai-capability-edges.yml
  title: Natural AI Business Capability Map
  type: CapabilityMap
  url: capabilities/natural-ai-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/natural-ai/overview
- group: company
  title: ''
  type: Website
  url: https://www.natural.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.natural.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.natural.com/guides/overview/start-here
- group: docs
  title: ''
  type: APIReference
  url: https://docs.natural.com/api-reference/about
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.natural.com/guides/overview/start-here
- group: start
  title: ''
  type: SignUp
  url: https://natural.com/signup
- group: start
  title: ''
  type: Login
  url: https://natural.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/naturalpay
- group: docs
  href: https://artifacts.apis.io/natural-ai/openapi/_original/natural-ai-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/natural-ai-openapi-original.json
- group: other
  href: https://artifacts.apis.io/natural-ai/overlays/natural-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/natural-ai-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/natural-ai/authentication/natural-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/natural-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/natural-ai/scopes/natural-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/natural-ai-scopes.yml
- group: build
  href: https://artifacts.apis.io/natural-ai/packages/natural-ai-packages.yml
  title: ''
  type: Packages
  url: packages/natural-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/natural-ai/packages/natural-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/natural-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/natural-ai/cli/natural-ai-cli.yml
  title: ''
  type: CLI
  url: cli/natural-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/natural-ai/mcp/natural-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/natural-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/natural-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/natural-ai/llms/natural-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/natural-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/natural-ai/well-known/natural-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/natural-ai-well-known.yml
- group: design
  href: https://artifacts.apis.io/natural-ai/errors/natural-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/natural-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/natural-ai/conventions/natural-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/natural-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/natural-ai/conventions/natural-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/natural-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/natural-ai/rate-limits/natural-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/natural-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/natural-ai/lifecycle/natural-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/natural-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/natural-ai/conformance/natural-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/natural-ai-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.natural.com/guides/overview/security
- group: design
  href: https://artifacts.apis.io/natural-ai/data-model/natural-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/natural-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/natural-ai/asyncapi/natural-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/natural-ai-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/natural-ai/security/natural-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/natural-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/natural-ai/agentic-access/natural-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/natural-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/natural-ai/changelog/natural-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/natural-ai-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.natural.com
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.natural.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://natural.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.natural.com/nsa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.natural.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.natural.com/blog
- group: commercial
  href: https://artifacts.apis.io/natural-ai/terms/natural-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/natural-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/natural-ai/privacy/natural-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/natural-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/natural-ai/eligibility/natural-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/natural-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/natural-ai/ai-preferences/natural-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/natural-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/natural-ai/data-license/natural-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/natural-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.natural.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.natural.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://natural.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://natural.com/.well-known/skills/index.json
created: '2026-07-17'
description: 'Natural (natural.com) is the agentic payments platform: one API for AI agents, apps, and businesses to send, receive, and manage money. Agents get FDIC-insured wallets, credit lines, and the ability to pay or request funds by email, phone, @handle, party, or agent ID, plus card issuing, merchant acceptance, and PCI-compliant voice payments. The REST API (api.natural.com, Bearer auth, JSON:API envelope) is complemented by first-party Python and TypeScript SDKs, a `natural` CLI, and a hosted Model Context Protocol server at mcp.natural.com exposing 24 intent-shaped tools with OAuth 2.1 + PKCE. Natural was surfaced as a portfolio company of Forerunner Ventures and enriched into the API Evangelist network.'
finops:
- has_sources: true
  method: derived
  name: Natural AI Finops
  primary_unit: transaction
  service_category: ''
  slug: natural-ai-finops
  template: false
image: https://www.natural.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.natural.com over HTTP; 24 tools listed.
  name: Natural AI MCP Server
  slug: natural
modified: '2026-07-20'
name: Natural AI
nav: Providers
network: true
overview: 'Natural AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agent Keys API, Agents API, API Keys API, and 12 more. Tagged areas include Company, Artificial Intelligence, Payments, Agents, and Fintech.


  The Natural AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Natural AI''s developer surface includes documentation, API reference, getting-started guide, signup flow, authentication, CLI, changelog, and 42 more developer resources.'
plans:
- name: Natural AI Plans Pricing
  plan_count: 12
  slug: natural-ai-plans-pricing
- name: Natural AI Price Estimates
  plan_count: 0
  slug: natural-ai-price-estimates
random_paper: 6
rate_limits:
- limit_count: 0
  name: Natural AI Rate Limits
  slug: natural-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Natural AI API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 2
  slug: natural-ai-rules
scopes:
- name: Natural AI Scopes
  scope_count: 0
  slug: natural-ai-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 68.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.51
      facet: regulatory
      mean: 19.5
      score: 36.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.85
  coverage:
    artifact_dirs: 42
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 63.7
    developer_ergonomics: 75.6
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 68.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/natural-ai/natural-ai-2026-08-07T184702.png
security:
- kind: authentication
  name: Natural AI Authentication
  slug: natural-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Natural AI Domain Security
  slug: natural-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: natural
  slug: natural-ai-skill
  url: https://artifacts.apis.io/natural-ai/skills/natural-ai-skill.md
slug: natural-ai
tags:
- Company
- Artificial Intelligence
- Payments
- Agents
- Fintech
- Money Movement
- Wallets
- Agentic Payments
- MCP
website: https://www.natural.com
---
