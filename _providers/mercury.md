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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Mercury Agentic Access
  operation_count: 19
  slug: mercury-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 1
apis:
- description: Read access to all Mercury accounts (checking, savings, treasury) opened under the authenticated organization. Returns account ID, name, type, status, current and available balances, account number, r
  name: Mercury Accounts API
  slug: accounts
- description: Lists and retrieves transactions for a given Mercury account. Supports filtering by date range, status (pending, sent, cancelled, failed), and amount, plus pagination. Returns counterparty information
  name: Mercury Transactions API
  slug: transactions
- description: Retrieves monthly account statements for a Mercury account. Each statement returns the start and end dates and a downloadable PDF URL.
  name: Mercury Statements API
  slug: statements
- description: Manages payment recipients (counterparties for outbound ACH and wire payments). Supports creating, retrieving, listing, updating, archiving, and approving recipients. Read-and-write access to this end
  name: Mercury Recipients API
  slug: recipients
- description: Sends outbound ACH and domestic wire payments from a Mercury account to a recipient. Includes operations for requesting a send-money payment, retrieving its status, and cancelling pending payments. Re
  name: Mercury Payments API
  slug: payments
- description: Read access to corporate card metadata - status, last four digits, the linked account, the card holder, and spending limits.
  name: Mercury Cards API
  slug: cards
- description: Surfaces treasury account details for organizations enrolled in Mercury Treasury, including yield, allocation across underlying money-market and Treasury bill portfolios, and current balance.
  name: Mercury Treasury API
  slug: treasury
- baseURL: https://api.mercury.com/api/v1
  baseurl_source: declared
  description: Subscribes a partner application to event notifications such as transaction created/updated, payment status change, and account balance threshold events. Mercury signs each delivery so receivers can v
  name: Mercury Webhooks API
  slug: webhooks
- baseURL: https://api.mercury.com/api/v1
  baseurl_source: declared
  description: The Accounts API from Mercury — 2 operation(s) for accounts.
  name: Mercury Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List Mercury accounts
    question: Which Mercury accounts does my business have?
  - id: getAccountsById
    intent: Get one Mercury account
    question: What are the details of a specific Mercury account?
  phrasing_ops: 2
  slug: mercury-accounts-api
- baseURL: https://api.mercury.com/api/v1
  baseurl_source: declared
  description: The Cards API from Mercury — 1 operation(s) for cards.
  name: Mercury Cards API
  phrasing_intents:
  - id: getAccountsByIdCards
    intent: List cards on an account
    question: Which cards are issued on a Mercury account?
  phrasing_ops: 1
  slug: mercury-cards-api
- baseURL: https://api.mercury.com/api/v1
  baseurl_source: declared
  description: The Payments API from Mercury — 2 operation(s) for payments.
  name: Mercury Payments API
  phrasing_intents:
  - id: postAccountByIdRecipients
    intent: Send money to a recipient
    question: How do I send money from my Mercury account to a recipient?
  - id: deleteAccountByIdTransactionsByTransactionId
    intent: Cancel a pending payment
    question: Can I cancel a payment that hasn't gone through yet?
  phrasing_ops: 2
  slug: mercury-payments-api
- baseURL: https://api.mercury.com/api/v1
  baseurl_source: declared
  description: The Recipients API from Mercury — 2 operation(s) for recipients.
  name: Mercury Recipients API
  phrasing_intents:
  - id: getRecipients
    intent: List recipients
    question: Who are my saved recipients?
  - id: postRecipients
    intent: Create a recipient
    question: How do I add a new recipient for ACH payments?
  - id: getRecipientsById
    intent: Get a recipient
    question: What bank details are saved for a specific recipient?
  - id: patchRecipientsById
    intent: Update a recipient
    question: How do I fix a vendor's bank account number on a recipient?
  phrasing_ops: 4
  slug: mercury-recipients-api
- baseURL: https://api.mercury.com/api/v1
  baseurl_source: declared
  description: The Statements API from Mercury — 1 operation(s) for statements.
  name: Mercury Statements API
  phrasing_intents:
  - id: getAccountsByIdStatements
    intent: List an account's monthly statements
    question: What monthly statements are available for one of my accounts?
  phrasing_ops: 1
  slug: mercury-statements-api
- baseURL: https://api.mercury.com/api/v1
  baseurl_source: declared
  description: The Transactions API from Mercury — 2 operation(s) for transactions.
  name: Mercury Transactions API
  phrasing_intents:
  - id: getAccountsByIdTransactions
    intent: List transactions on an account
    question: What transactions have posted to my Mercury account?
  - id: getAccountsByIdTransactionsByTransactionId
    intent: Get one transaction on an account
    question: What are the details of a single transaction on an account?
  - id: patchAccountsByIdTransactionsByTransactionId
    intent: Edit a transaction's note or category
    question: Can I change the note or category on a transaction?
  phrasing_ops: 3
  slug: mercury-transactions-api
- baseURL: https://api.mercury.com/api/v1
  baseurl_source: declared
  description: The Treasury API from Mercury — 1 operation(s) for treasury.
  name: Mercury Treasury API
  phrasing_intents:
  - id: getTreasury
    intent: Get the treasury account
    question: What are the details of my Mercury treasury account?
  phrasing_ops: 1
  slug: mercury-treasury-api
- baseURL: https://api.mercury.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from Mercury — 2 operation(s) for webhooks.
  name: Mercury Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are registered on my account?
  - id: postWebhooks
    intent: Create a webhook
    question: How do I get notified when a payment is received?
  - id: getWebhooksById
    intent: Get a webhook
    question: What URL and events does a specific webhook listen for?
  - id: patchWebhooksById
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhooksById
    intent: Delete a webhook
    question: How do I stop a webhook from sending notifications?
  phrasing_ops: 5
  slug: mercury-webhooks-api
artifact_total: 38
asyncapis:
- description: AsyncAPI description of Mercury Banking's outbound webhook surface. Mercury delivers event notifications by issuing HTTP POST requests with a JSON body to a subscriber HTTPS endpoint that is registere
  name: Mercury Webhooks
  slug: mercury-webhooks-asyncapi
- description: ''
  name: Mercury Webhooks
  slug: mercury-webhooks
collections:
- collection_type: open
  name: Mercury Accounts API
  slug: open-mercury-accounts-api
- collection_type: open
  name: Mercury Accounts Cards API
  slug: open-mercury-cards-api
- collection_type: open
  name: Mercury Accounts Payments API
  slug: open-mercury-payments-api
- collection_type: open
  name: Mercury Accounts Recipients API
  slug: open-mercury-recipients-api
- collection_type: open
  name: Mercury Accounts Statements API
  slug: open-mercury-statements-api
- collection_type: open
  name: Mercury Accounts Transactions API
  slug: open-mercury-transactions-api
- collection_type: open
  name: Mercury Accounts Treasury API
  slug: open-mercury-treasury-api
- collection_type: open
  name: Mercury Accounts Webhooks API
  slug: open-mercury-webhooks-api
- collection_type: open
  name: Mercury API
  slug: open-mercury
common:
- group: operate
  href: https://artifacts.apis.io/mercury/changelog/mercury-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mercury-changelog.yml
- group: start
  title: ''
  type: SignUp
  url: https://sandbox.mercury.com/signup
- group: design
  href: https://artifacts.apis.io/mercury/rules/mercury-rules.yml
  title: ''
  type: Spectral
  url: rules/mercury-rules.yml
- group: design
  href: https://artifacts.apis.io/mercury/rules/mercury-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mercury-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mercury/vocabulary/mercury-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mercury-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mercury/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mercury/asyncapi/mercury-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mercury-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mercury/asyncapi/mercury-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/mercury-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/mercury/conformance/mercury-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mercury-conformance.yml
- group: other
  href: https://artifacts.apis.io/mercury/overlays/mercury-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mercury-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mercury/llms/mercury-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mercury-llms.txt
- group: agent
  href: https://artifacts.apis.io/mercury/mcp/mercury-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mercury-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mercury/well-known/mercury-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mercury-well-known.yml
- group: other
  href: https://artifacts.apis.io/mercury/hosts/mercury-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mercury-hosts.yml
- group: build
  href: https://artifacts.apis.io/mercury/integrations/mercury-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mercury-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mercury/vendors/mercury-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mercury-vendors.yml
- group: build
  href: https://artifacts.apis.io/mercury/packages/mercury-packages.yml
  title: ''
  type: SDKs
  url: packages/mercury-packages.yml
- group: build
  href: https://artifacts.apis.io/mercury/packages/mercury-packages.yml
  title: ''
  type: Packages
  url: packages/mercury-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mercury.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://support.mercury.com/hc/en-us/sections/28736349558420-Getting-Started
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mercury.com
- group: auth
  title: ''
  type: Security
  url: https://mercury.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mercury.com/legal/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mercury.com/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://mercury.com/pricing
- group: other
  href: https://artifacts.apis.io/mercury/capabilities/mercury-capability-edges.yml
  title: Mercury Business Capability Map
  type: CapabilityMap
  url: capabilities/mercury-capability-edges.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mercury.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mercury.com/docs/getting-started
- group: agent
  href: https://artifacts.apis.io/mercury/agentic-access/mercury-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mercury-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mercury/security/mercury-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercury-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mercury/authentication/mercury-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mercury-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MercuryTechnologies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mercuryhq
- group: company
  title: ''
  type: Website
  url: https://mercury.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mercury.com/
- group: commercial
  href: https://artifacts.apis.io/mercury/plans/mercury-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mercury-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mercury/rate-limits/mercury-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mercury-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mercury/finops/mercury-finops.yml
  title: ''
  type: FinOps
  url: finops/mercury-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.mercury.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://mercury.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mercurytechnologies/mercury-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mercurytechnologies/claude
created: '2026-05-08'
description: Mercury is a banking platform built for startups and tech companies, offering checking, savings, treasury, and corporate-card services. The Mercury REST API exposes accounts, transactions, statements, recipients, ACH and wire payments, treasury yield, and webhooks.
finops:
- has_sources: true
  method: generated
  name: Mercury Finops
  primary_unit: ''
  service_category: Banking
  slug: mercury-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mercury.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.mercury.com over HTTP; 5 tools listed.
  name: Mercury MCP Server
  slug: mercury
modified: '2026-05-30'
name: Mercury
nav: Providers
network: true
overview: 'Mercury publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Webhooks API, Accounts API, Cards API, and 13 more. Tagged areas include Banking, Fintech, Startups, Treasury, and Payments.


  The Mercury catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 2 Spectral governance rulesets.


  Mercury''s developer surface includes changelog, signup flow, support, API reference, pricing, getting-started guide, authentication, and 35 more developer resources.'
plans:
- name: Mercury Plans Pricing
  plan_count: 4
  slug: mercury-plans-pricing
- name: Mercury Price Estimates
  plan_count: 0
  slug: mercury-price-estimates
random_paper: 15
rate_limits:
- limit_count: 4
  name: Mercury Rate Limits
  slug: mercury-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Mercury — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: mercury-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Mercury API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: mercury-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 20.4
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.3
  coverage:
    artifact_dirs: 31
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 58.5
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 57.1
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mercury/mercury-2026-06-20T185218.png
security:
- kind: authentication
  name: Mercury Authentication
  slug: mercury-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mercury Domain Security
  slug: mercury-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: mercury-webhook-create-and-manage
  slug: mercury-webhook-create-and-manage
  url: https://artifacts.apis.io/mercury/skills/mercury-webhook-create-and-manage.md
slug: mercury
tags:
- Banking
- Fintech
- Startups
- Treasury
- Payments
website: https://mercury.com/
---
