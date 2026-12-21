---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Slope Agentic Access
  operation_count: 40
  slug: slope-agentic-access
  summary_line: 40 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.slopepay.com
  baseurl_source: declared
  description: The Auth API from Slope — 2 operation(s) for auth.
  name: Slope Auth API
  slug: slope-auth-api
- baseURL: https://api.slopepay.com
  baseurl_source: declared
  description: The Customers API from Slope — 6 operation(s) for customers.
  name: Slope Customers API
  slug: slope-customers-api
- baseURL: https://api.slopepay.com
  baseurl_source: declared
  description: The Files API from Slope — 1 operation(s) for files.
  name: Slope Files API
  slug: slope-files-api
- baseURL: https://api.slopepay.com
  baseurl_source: declared
  description: The Orders API from Slope — 11 operation(s) for orders.
  name: Slope Orders API
  slug: slope-orders-api
- baseURL: https://api.slopepay.com
  baseurl_source: declared
  description: The Payout Accounts API from Slope — 2 operation(s) for payout accounts.
  name: Slope Payout Accounts API
  slug: slope-payout-accounts-api
- baseURL: https://api.slopepay.com
  baseurl_source: declared
  description: The Persons API from Slope — 1 operation(s) for persons.
  name: Slope Persons API
  slug: slope-persons-api
- baseURL: https://api.slopepay.com
  baseurl_source: declared
  description: The Prescreens API from Slope — 2 operation(s) for prescreens.
  name: Slope Prescreens API
  slug: slope-prescreens-api
- baseURL: https://api.slopepay.com
  baseurl_source: declared
  description: The Simulation API from Slope — 7 operation(s) for simulation.
  name: Slope Simulation API
  slug: slope-simulation-api
- baseURL: https://api.slopepay.com
  baseurl_source: declared
  description: The Transactions API from Slope — 1 operation(s) for transactions.
  name: Slope Transactions API
  slug: slope-transactions-api
- baseURL: https://api.slopepay.com
  baseurl_source: declared
  description: The User Links API from Slope — 2 operation(s) for user links.
  name: Slope User Links API
  slug: slope-user-links-api
arazzos:
- description: Create an order, wait for the customer to open it, then finalize for payout.
  name: Create a Slope order and finalize it
  slug: slope-create-order-and-finalize
- description: Create a refund adjustment against an order and read it back.
  name: Refund a finalized Slope order
  slug: slope-refund-order
- description: Get a repayment estimate then fully repay an order (requires Slope-Link-Token).
  name: Estimate and repay a Slope order
  slug: slope-repay-order
- description: Create a sandbox test customer, set eligibility, create an order, and approve it.
  name: Simulate an approved order in the sandbox
  slug: slope-sandbox-approve-order
artifact_total: 35
asyncapis:
- description: Generated event surface for Slope webhooks. Payload schemas documented at https://developers.slopepay.com/docs/schema. Signed via the Slope-Signature header (HMAC-SHA256).
  name: Slope Webhook Events
  slug: slope-events-asyncapi
- description: ''
  name: Slope Webhooks
  slug: slope-webhooks
collections:
- collection_type: open
  name: Slope v4 Auth API
  slug: open-slope-auth-api
- collection_type: open
  name: Slope v4 Auth Customers API
  slug: open-slope-customers-api
- collection_type: open
  name: Slope v4 Auth Files API
  slug: open-slope-files-api
- collection_type: open
  name: Slope v4 Auth Orders API
  slug: open-slope-orders-api
- collection_type: open
  name: Slope v4 Auth Payout Accounts API
  slug: open-slope-payout-accounts-api
- collection_type: open
  name: Slope v4 Auth Persons API
  slug: open-slope-persons-api
- collection_type: open
  name: Slope v4 Auth Prescreens API
  slug: open-slope-prescreens-api
- collection_type: open
  name: Slope v4 Auth Simulation API
  slug: open-slope-simulation-api
- collection_type: open
  name: Slope v4 Auth Transactions API
  slug: open-slope-transactions-api
- collection_type: open
  name: Slope v4 Auth User Links API
  slug: open-slope-user-links-api
common:
- group: other
  href: https://artifacts.apis.io/slope/capabilities/slope-capability-edges.yml
  title: Slope Business Capability Map
  type: CapabilityMap
  url: capabilities/slope-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.slopepay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.slopepay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.slopepay.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.slopepay.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.slopepay.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.slopepay.com/contact#support
- group: company
  title: ''
  type: Blog
  url: https://www.slopepay.com/blog
- group: start
  title: ''
  type: Login
  url: https://dashboard.slopepay.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.slopepay.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.slopepay.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.slopepay.com
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.slopepay.com/docs/rfc-v4-api
- group: agent
  href: https://artifacts.apis.io/slope/llms/slope-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slope-llms.txt
- group: agent
  href: https://artifacts.apis.io/slope/mcp/slope-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/slope-mcp.yml
- group: other
  href: https://artifacts.apis.io/slope/overlays/slope-v4-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/slope-v4-overlay.yaml
- group: design
  href: https://artifacts.apis.io/slope/conformance/slope-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slope-conformance.yml
- group: design
  href: https://artifacts.apis.io/slope/errors/slope-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/slope-error-codes.yml
- group: design
  href: https://artifacts.apis.io/slope/lifecycle/slope-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/slope-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/slope/sandbox/slope-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/slope-sandbox.yml
- group: design
  href: https://artifacts.apis.io/slope/conventions/slope-conventions.yml
  title: ''
  type: Conventions
  url: conventions/slope-conventions.yml
- group: design
  href: https://artifacts.apis.io/slope/conventions/slope-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/slope-conventions.yml
- group: operate
  href: https://artifacts.apis.io/slope/rate-limits/slope-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/slope-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/slope/changelog/slope-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/slope-changelog.yml
- group: design
  href: https://artifacts.apis.io/slope/components/slope-components.yml
  title: ''
  type: Components
  url: components/slope-components.yml
- group: design
  href: https://artifacts.apis.io/slope/data-model/slope-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slope-data-model.yml
- group: design
  href: https://artifacts.apis.io/slope/asyncapi/slope-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/slope-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/slope/asyncapi/slope-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/slope-events-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/slope/authentication/slope-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slope-authentication.yml
- group: auth
  href: https://artifacts.apis.io/slope/security/slope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slope-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/slope/agentic-access/slope-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slope-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/slope/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/slope/arazzo/slope-create-order-and-finalize.yml
  title: Create a Slope order and finalize it
  type: Arazzo
  url: arazzo/slope-create-order-and-finalize.yml
- group: design
  href: https://artifacts.apis.io/slope/arazzo/slope-refund-order.yml
  title: Refund a finalized Slope order
  type: Arazzo
  url: arazzo/slope-refund-order.yml
- group: design
  href: https://artifacts.apis.io/slope/arazzo/slope-repay-order.yml
  title: Estimate and repay a Slope order
  type: Arazzo
  url: arazzo/slope-repay-order.yml
- group: design
  href: https://artifacts.apis.io/slope/arazzo/slope-sandbox-approve-order.yml
  title: Simulate an approved order in the sandbox
  type: Arazzo
  url: arazzo/slope-sandbox-approve-order.yml
- group: commercial
  href: https://artifacts.apis.io/slope/terms/slope-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/slope-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/slope/privacy/slope-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/slope-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/slope/eligibility/slope-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/slope-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/slope/ai-preferences/slope-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/slope-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/slope/data-license/slope-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/slope-data-license.yml
created: '2026-07-17'
description: Slope is a fintech company providing credit infrastructure for business lending - an embedded buy-now-pay-later (BNPL) and working-capital solution that lets merchants offer flexible net-terms financing to their business (B2B) buyers at checkout with no added risk. Its platform combines an embedded line-of-credit product, the SlopeScore business cash-flow score for underwriting, and a developer API (v4) for creating customers and orders, driving checkout via the Slope.js widget or a hosted redirect, finalizing orders for payout, issuing refunds/adjustments, handling repayments, and subscribing to webhook events. Slope is backed by GGV Capital and has announced a relationship with Amazon.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/slope.png
layout: provider
modified: '2026-07-21'
name: Slope
nav: Providers
network: true
overview: 'Slope publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Auth API, Customers API, Files API, and 7 more. Tagged areas include Company, Fintech, Payments, Embedded Finance, and Buy Now Pay Later.


  The Slope catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Slope''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, sandbox, changelog, and 34 more developer resources.'
random_paper: 27
rate_limits:
- limit_count: 0
  name: Slope Rate Limits
  slug: slope-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Slope API Rules
  rule_count: 64
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 9
  slug: slope-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.87
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.5
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 58.7
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 39.3
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/slope/slope-2026-08-17T081924.png
security:
- kind: authentication
  name: Slope Authentication
  slug: slope-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Slope Domain Security
  slug: slope-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Create a Slope order and drive checkout
  slug: slope-create-order-and-checkout
- name: Refund or partially cancel a Slope order
  slug: slope-refund-order
- name: Estimate and repay a Slope order
  slug: slope-repay-order
- name: Simulate an approved order end-to-end in the Slope sandbox
  slug: slope-sandbox-test-order-flow
slug: slope
tags:
- Company
- Fintech
- Payments
- Embedded Finance
- Buy Now Pay Later
- Lending
- Credit
- B2B
- Checkout
website: https://www.slopepay.com/
---
