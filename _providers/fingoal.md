---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://findmoney.fingoal.com/v3
  baseurl_source: declared
  description: The Insights API's transaction enrichment endpoints enable developers to clean and enhance their transaction data. This process includes standardizing merchant names, categorizing transactions, and ad
  name: FinGoal Enrichment API
  phrasing_intents:
  - id: syncCleanupTransactions
    intent: Preview enriched transactions in real time
    question: Can I test transaction enrichment on a few sample transactions right away?
  - id: asyncCleanupTransactions
    intent: Enrich a large backlog of transactions
    question: How do I enrich a large number of historical transactions in one request?
  - id: streamingCleanupTransactions
    intent: Enrich daily transaction batches
    question: Can I enrich daily user transactions as they arrive without segmenting by user?
  - id: baseCleanupTransactions
    intent: Enrich transactions with the base endpoint
    question: Can I enrich transactions with the base endpoint that include business and investment accounts?
  - id: getEnrichment
    intent: Retrieve enriched transactions by batch ID
    question: How do I fetch the enriched results once an async cleanup batch is done?
  phrasing_ops: 5
  slug: fingoal-enrichment-api
- baseURL: https://findmoney.fingoal.com/v3
  baseurl_source: declared
  description: markdown/tagging.md
  name: FinGoal User Tagging API
  phrasing_intents:
  - id: getOneUser
    intent: Get a user's tags
    question: How do I see the user and transaction tags for a user?
  - id: getOneUserSync
    intent: Trigger a manual tag update for a user
    question: Can I force a fresh tag update for a user right away?
  - id: getUserTagUpdates
    intent: Retrieve user tag status updates
    question: Where do I fetch the tag updates a webhook sent me?
  phrasing_ops: 3
  slug: fingoal-user-tagging-api
- baseURL: https://findmoney.fingoal.com/v3
  baseurl_source: declared
  description: Manage webhook callback URLs for your client. Supports default and tenant-specific configurations per webhook type.
  name: FinGoal Webhook Configurations API
  phrasing_intents:
  - id: listWebhookConfigurations
    intent: List webhook configurations
    question: Which webhook callback URLs are configured for my client?
  - id: upsertWebhookConfiguration
    intent: Create or update a webhook configuration
    question: How do I set up a webhook callback URL for a tenant?
  - id: deleteWebhookConfiguration
    intent: Delete a webhook configuration
    question: How do I remove a webhook callback URL?
  - id: testWebhook
    intent: Send a test payload to a webhook
    question: Can I send a sample payload to my webhook endpoint to check it works?
  phrasing_ops: 4
  slug: fingoal-webhook-configurations-api
- baseURL: https://findmoney.fingoal.com/v3
  baseurl_source: declared
  description: 'There are three kinds of people who interact with Link Money: - **Users** are the people who use the Link Money application. They are the people who log in, view their accounts, and make transactions.'
  name: FinGoal Client Management API
  phrasing_intents:
  - id: getClient
    intent: View my client configuration
    question: What does my client configuration currently look like?
  - id: getWebhooks
    intent: List my client's webhooks
    question: Which webhooks are currently configured for my client?
  - id: createWebhook
    intent: Enable a new webhook
    question: How do I start receiving webhook events for a new URI?
  - id: getWebhook
    intent: Retrieve a webhook configuration
    question: What URI and types does a specific webhook use?
  - id: updateWebhook
    intent: Update a webhook's URI or types
    question: Can I point an existing webhook at a different URI?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing by removing its configuration?
  - id: fireTestWebhook
    intent: Send a test event to a webhook
    question: How do I check that a webhook URI is receiving events?
  phrasing_ops: 7
  slug: fingoal-client-management-api
- baseURL: https://findmoney.fingoal.com/v3
  baseurl_source: declared
  description: The Link Money API permits end users to link and get data from their bank accounts. But of course, that requires a front-end interface. That's where the Fastlink comes in. The Fastlink is an example o
  name: FinGoal Fastlink API
  phrasing_intents:
  - id: getFastlinkFourDetails
    intent: Get FastLink 4 details for a user
    question: How do I get the FastLink 4 session details for a user without exposing credentials?
  phrasing_ops: 1
  slug: fingoal-fastlink-api
- baseURL: https://findmoney.fingoal.com/v3
  baseurl_source: declared
  description: 'Webhook payload schemas for all webhook types. Configure which webhooks you receive using the Webhook Configurations endpoints. **Available Webhook Types:** - `ENRICHMENT_DATA`: Data-rich Transaction '
  name: FinGoal Webhooks API
  slug: fingoal-webhooks-api
- baseURL: https://findmoney.fingoal.com/v3
  baseurl_source: declared
  description: The Oauth API from FinGoal — 1 operation(s) for oauth.
  name: FinGoal OAUTH API
  phrasing_intents:
  - id: oauthToken
    intent: Get an access token with client credentials
    question: How do I get an access token for a tenant's financial data?
  phrasing_ops: 1
  slug: fingoal-oauth-api
artifact_total: 25
asyncapis:
- description: ''
  name: Fingoal Link Money Webhooks
  slug: fingoal-link-money-webhooks
- description: ''
  name: Fingoal Webhooks
  slug: fingoal-webhooks
collections:
- collection_type: open
  name: Insights Enrichment API
  slug: open-fingoal-enrichment-api
- collection_type: open
  name: Insights Enrichment User Tagging API
  slug: open-fingoal-user-tagging-api
- collection_type: open
  name: Insights Enrichment Webhook Configurations API
  slug: open-fingoal-webhook-configurations-api
common:
- group: commercial
  href: https://artifacts.apis.io/fingoal/plans/fingoal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fingoal-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/fingoal/overlays/fingoal-link-money-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fingoal-link-money-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fingoal/overlays/fingoal-insights-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fingoal-insights-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fingoal.com/developer-documentation
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fingoal.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fingoal.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fingoal.dev/
- group: build
  title: ''
  type: Postman
  url: https://fingoal.dev/FinGoal%20Enrichment.postman_collection.json
- group: start
  title: ''
  type: SignUp
  url: https://fingoal.com/request-developer-account
- group: company
  title: ''
  type: Blog
  url: https://fingoal.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fingoal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fingoal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fingoal.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://fingoal.com/fingoal-privacy-security
- group: auth
  href: https://artifacts.apis.io/fingoal/security/fingoal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fingoal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fingoal/authentication/fingoal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fingoal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fingoal/scopes/fingoal-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fingoal-scopes.yml
- group: design
  href: https://artifacts.apis.io/fingoal/conventions/fingoal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fingoal-conventions.yml
- group: design
  href: https://artifacts.apis.io/fingoal/lifecycle/fingoal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fingoal-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fingoal/conformance/fingoal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fingoal-conformance.yml
- group: start
  href: https://artifacts.apis.io/fingoal/sandbox/fingoal-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fingoal-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fingoal/asyncapi/fingoal-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fingoal-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fingoal/errors/fingoal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fingoal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fingoal/data-model/fingoal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fingoal-data-model.yml
- group: agent
  href: https://artifacts.apis.io/fingoal/mcp/fingoal-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fingoal-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fingoal/llms/fingoal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fingoal-llms.txt
- group: agent
  href: https://artifacts.apis.io/fingoal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/fingoal/security/fingoal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fingoal-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/fingoal/rate-limits/fingoal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fingoal-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fingoal/components/fingoal-components.yml
  title: ''
  type: Components
  url: components/fingoal-components.yml
- group: operate
  title: ''
  type: Support
  url: https://fingoal.com/contact
- group: company
  title: ''
  type: Website
  url: https://fingoal.com/
- group: commercial
  href: https://artifacts.apis.io/fingoal/terms/fingoal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fingoal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fingoal/privacy/fingoal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fingoal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fingoal/eligibility/fingoal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fingoal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fingoal/ai-preferences/fingoal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fingoal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fingoal/data-license/fingoal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fingoal-data-license.yml
created: '2026-07-17'
description: 'FinGoal provides financial data insights for banks, credit unions, and fintechs. Its Insights API enriches raw bank and card transaction data with clean merchant names, categorization, and behavioral "Persona Tags" that power personalized recommendations, targeted offers, and better banking features. The API is batch-oriented: developers submit transactions, receive a batch_request_id, and collect enriched results by polling or via ENRICHMENT_DATA and USER_TAGS_DATA webhooks. FinGoal also offers Link Money for account aggregation and verification across 17,000+ financial institutions. Authentication uses a JWT minted from client_id/client_secret; developer credentials are issued on request. FinGoal is SOC 2 Type II and GDPR compliant.'
finops:
- has_sources: true
  method: derived
  name: FinGoal Finops
  primary_unit: ''
  service_category: ''
  slug: fingoal-finops
  template: true
image: https://cdn.prod.website-files.com/61d89a2cbc85dcbc83bb0f7c/637402586ca49d150ef97dc2_Website%20Open%20Graph%20%20Thumbnail.png
layout: provider
modified: '2026-08-14'
name: FinGoal
nav: Providers
network: true
overview: 'FinGoal publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Enrichment API, User Tagging API, Webhook Configurations API, and 4 more. Tagged areas include Financial Services, Fintech, Transaction Enrichment, Data Enrichment, and Personal Financial Management.


  The FinGoal catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  FinGoal''s developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, authentication, sandbox, and 30 more developer resources.'
plans:
- name: FinGoal Plans Pricing
  plan_count: 0
  slug: fingoal-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 4
  name: FinGoal Rate Limits
  slug: fingoal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: FinGoal API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 5
  slug: fingoal-rules
scopes:
- name: FinGoal Scopes
  scope_count: 3
  slug: fingoal-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 20.4
      score: 27.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.35
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 63.8
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 55.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 42.9
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/fingoal/fingoal-2026-07-25T214520.png
security:
- kind: authentication
  name: FinGoal Authentication
  slug: fingoal-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: FinGoal Domain Security
  slug: fingoal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FinGoal Trust Center
  slug: fingoal-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 5
skills:
- name: Enrich a batch of transactions with FinGoal
  slug: fingoal-enrich-transactions
  url: https://artifacts.apis.io/fingoal/skills/fingoal-enrich-transactions.md
- name: Link a bank account with FinGoal Link Money
  slug: fingoal-link-money-account-linking
  url: https://artifacts.apis.io/fingoal/skills/fingoal-link-money-account-linking.md
- name: Manage FinGoal Link Money webhooks
  slug: fingoal-link-money-webhooks
  url: https://artifacts.apis.io/fingoal/skills/fingoal-link-money-webhooks.md
- name: Manage FinGoal Insights API webhooks
  slug: fingoal-manage-webhooks
  url: https://artifacts.apis.io/fingoal/skills/fingoal-manage-webhooks.md
- name: Retrieve and refresh FinGoal user Persona Tags
  slug: fingoal-user-tags
  url: https://artifacts.apis.io/fingoal/skills/fingoal-user-tags.md
slug: fingoal
tags:
- Financial Services
- Fintech
- Transaction Enrichment
- Data Enrichment
- Personal Financial Management
- Banking
- Categorization
- Webhook
website: https://fingoal.com/
---
