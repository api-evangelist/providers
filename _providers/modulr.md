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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 138
  human_in_the_loop: 3
  name: Modulr Agentic Access
  operation_count: 212
  slug: modulr-agentic-access
  summary_line: 212 operations · 138 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Access Group
  name: Modulr Access Group API
  slug: modulr-access-group-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Accounts
  name: Modulr Accounts API
  slug: modulr-accounts-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Asynchronous card task operations
  name: Modulr Async API
  slug: modulr-async-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Beneficiaries
  name: Modulr Beneficiaries API
  slug: modulr-beneficiaries-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Cards Simulator API
  name: Modulr Card Simulator API
  slug: modulr-card-simulator-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Cards API
  name: Modulr Cards API
  slug: modulr-cards-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Cards Bulk Operations API from Modulr — 3 operation(s) for cards bulk operations.
  name: Modulr Cards Bulk Operations API
  slug: modulr-cards-bulk-operations-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Channel Manager Card API from Modulr — 9 operation(s) for channel manager card.
  name: Modulr Channel Manager Card API
  slug: modulr-channel-manager-card-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Channel Manager Webhook Notifications API from Modulr — 3 operation(s) for channel manager webhook notifications.
  name: Modulr Channel Manager Webhook Notifications API
  slug: modulr-channel-manager-webhook-notifications-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Account Name Checks
  name: Modulr Confirmation of Payee API
  slug: modulr-confirmation-of-payee-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Customers
  name: Modulr Customers API
  slug: modulr-customers-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Direct Debit Outbound Mandate Operations API from Modulr — 3 operation(s) for direct debit outbound mandate operations.
  name: Modulr Direct Debit Outbound Mandate Operations API
  slug: modulr-direct-debit-outbound-mandate-operations-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Direct Debit operations
  name: Modulr Direct Debits API
  slug: modulr-direct-debits-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Documents
  name: Modulr Document API
  slug: modulr-document-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Upload payment files
  name: Modulr File Upload API
  slug: modulr-file-upload-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Inbound payments
  name: Modulr Inbound Payments API
  slug: modulr-inbound-payments-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Integration Notification API from Modulr — 3 operation(s) for integration notification.
  name: Modulr Integration Notification API
  slug: modulr-integration-notification-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Notifications
  name: Modulr Notification API
  slug: modulr-notification-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Payment Initiations API from Modulr — 5 operation(s) for payment initiations.
  name: Modulr Payment Initiations API
  slug: modulr-payment-initiations-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Payments
  name: Modulr Payments API
  slug: modulr-payments-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Restricted access API calls
  name: Modulr Restricted API
  slug: modulr-restricted-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Rules
  name: Modulr Rules API
  slug: modulr-rules-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Share secure card details operations
  name: Modulr Share secure card details API
  slug: modulr-share-secure-card-details-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Transactions
  name: Modulr Transactions API
  slug: modulr-transactions-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Variable Recurring Payments API from Modulr — 5 operation(s) for variable recurring payments.
  name: Modulr Variable Recurring Payments API
  slug: modulr-variable-recurring-payments-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Verification of Payee API from Modulr — 1 operation(s) for verification of payee.
  name: Modulr Verification of Payee API
  slug: modulr-verification-of-payee-api
artifact_total: 42
asyncapis:
- description: ''
  name: Modulr Webhooks
  slug: modulr-webhooks
collections:
- collection_type: open
  name: Modulr API
  slug: open-modulr-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.modulrfinance.com/newsroom
- group: company
  title: ''
  type: BlogRSS
  url: https://www.modulrfinance.com/newsroom/rss.xml
- group: commercial
  href: https://artifacts.apis.io/modulr/plans/modulr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modulr-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/modulr/capabilities/modulr-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/modulr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/modulr/agentic-access/modulr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modulr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/modulr/security/modulr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modulr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/modulr/authentication/modulr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modulr-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.modulrfinance.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://modulr.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://modulr.readme.io/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://modulr.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://modulr.readme.io/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://modulr.readme.io/docs/authentication
- group: docs
  href: https://artifacts.apis.io/modulr/openapi/_original/modulr-api.json
  title: ''
  type: OpenAPI
  url: openapi/_original/modulr-api.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Modulr-finance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/modulr-finance
- group: operate
  title: ''
  type: StatusPage
  url: https://status.modulrfinance.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.modulrfinance.com/knowledge-hub
- group: operate
  title: ''
  type: ChangeLog
  url: https://modulr.readme.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.modulrfinance.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.modulrfinance.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modulrfinance.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/modulr/llms/modulr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modulr-llms.txt
- group: agent
  href: https://artifacts.apis.io/modulr/mcp/modulr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modulr-mcp.yml
- group: build
  href: https://artifacts.apis.io/modulr/mcp/modulr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/modulr-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/modulr/packages/modulr-packages.yml
  title: ''
  type: Packages
  url: packages/modulr-packages.yml
- group: build
  href: https://artifacts.apis.io/modulr/packages/modulr-packages.yml
  title: ''
  type: SDKs
  url: packages/modulr-packages.yml
- group: design
  href: https://artifacts.apis.io/modulr/conventions/modulr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modulr-conventions.yml
- group: design
  href: https://artifacts.apis.io/modulr/conventions/modulr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/modulr-conventions.yml
- group: design
  href: https://artifacts.apis.io/modulr/errors/modulr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modulr-problem-types.yml
- group: build
  href: https://artifacts.apis.io/modulr/errors/modulr-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/modulr-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/modulr/lifecycle/modulr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modulr-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/modulr/sandbox/modulr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/modulr-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/modulr/changelog/modulr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/modulr-changelog.yml
- group: design
  href: https://artifacts.apis.io/modulr/conformance/modulr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modulr-conformance.yml
- group: design
  href: https://artifacts.apis.io/modulr/asyncapi/modulr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/modulr-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/modulr/rate-limits/modulr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modulr-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/modulr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/modulr/overlays/modulr-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modulr-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/modulr/data-model/modulr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modulr-data-model.yml
- group: other
  href: https://artifacts.apis.io/modulr/privacy/modulr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modulr-privacy-policy.yml
created: '2026-07-24'
description: 'Modulr is a United Kingdom-based embedded payments and Banking-as-a-Service platform that lets businesses and software platforms open programmable eMoney accounts and move money automatically via a single API. As a licensed e-money institution and direct participant in the UK Faster Payments and Bacs schemes (with SEPA reach in the EU through its Dutch entity), Modulr provides the underlying accounts, payment rails, card issuing, and Open Banking connectivity that fintechs, payroll providers, lenders, marketplaces, and travel and accounting platforms embed into their own products. Its REST API covers account creation, inbound and outbound payments (including bulk, batch, future-dated and SWIFT international), virtual and physical card issuing, Bacs Direct Debit collection, KYC/KYB customer onboarding, Confirmation of Payee and Verification of Payee, Payment Initiation Services and Variable Recurring Payments under Open Banking, plus a rich webhook notification layer. Modulr
  is API-native: it publishes a genuine public developer portal on ReadMe with reference docs and a downloadable OpenAPI 3.1 definition, and offers a self-serve sandbox.'
finops:
- has_sources: true
  method: derived
  name: Modulr Finops
  primary_unit: payment
  service_category: ''
  slug: modulr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at modulr.readme.io over HTTP; 6 tools listed.
  name: Modulr MCP Server
  slug: modulr
modified: '2026-10-06'
name: Modulr
nav: Providers
network: true
overview: 'Modulr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Access Group API, Accounts API, Async API, and 23 more. Tagged areas include Payments, United Kingdom, Banking as a Service, Embedded Finance, and Payment Processing.


  The Modulr catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Modulr''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, changelog, pricing, and 34 more developer resources.'
plans:
- name: Modulr Plans Pricing
  plan_count: 12
  slug: modulr-plans-pricing
- name: Modulr Price Estimates
  plan_count: 0
  slug: modulr-price-estimates
random_paper: 9
rate_limits:
- limit_count: 2
  name: Modulr Rate Limits
  slug: modulr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Modulr API Rules
  rule_count: 65
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 13
  slug: modulr-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 19.5
      score: 24.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.06
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 60.2
    developer_ergonomics: 73.2
    discoverability: 75.0
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/modulr/modulr-2026-08-07T184038.png
security:
- kind: authentication
  name: Modulr Authentication
  slug: modulr-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Modulr Domain Security
  slug: modulr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Collect via Bacs Direct Debit
  slug: modulr-direct-debit-collection
- name: Issue and manage a card
  slug: modulr-issue-card
- name: Onboard a customer and make a payment
  slug: modulr-onboard-and-pay
- name: Verify a payee (CoP / VoP)
  slug: modulr-verify-payee
- name: Set up and execute a Variable Recurring Payment
  slug: modulr-vrp-payment
slug: modulr
tags:
- Payments
- United Kingdom
- Banking as a Service
- Embedded Finance
- Payment Processing
- Account-to-Account
- Open Banking
- Faster Payments
- Card Issuing
- Direct Debit
- Confirmation of Payee
- Variable Recurring Payments
website: https://www.modulrfinance.com/
---
