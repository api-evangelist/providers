---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Astrada Agentic Access
  operation_count: 50
  slug: astrada-agentic-access
  summary_line: 50 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Manage connected bank accounts. Bank accounts are created automatically when a bank link enrollment is completed.
  name: Astrada Bank Accounts API
  slug: astrada-bank-accounts-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Manage bank enrollment links. A bank link represents an invitation for a user to connect their bank account via Plaid.
  name: Astrada Bank Links API
  slug: astrada-bank-links-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Manage bank subscriptions (Plaid connections). A subscription represents an active connection to a financial institution.
  name: Astrada Bank Subscriptions API
  slug: astrada-bank-subscriptions-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Access bank transactions synced from connected accounts. Transactions are ingested via Plaid and can be matched against card transactions.
  name: Astrada Bank Transactions API
  slug: astrada-bank-transactions-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: BIN Lookup
  name: Astrada Bin Lookup API
  slug: astrada-bin-lookup-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Card resource
  name: Astrada Card API
  slug: astrada-card-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Card Subscription resource
  name: Astrada Card Subscription API
  slug: astrada-card-subscription-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Card Verification
  name: Astrada Card Verification API
  slug: astrada-card-verification-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Enrollment methods resource
  name: Astrada Enrollment Methods API
  slug: astrada-enrollment-methods-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Network bulk feed resource
  name: Astrada Network Bulk Feeds API
  slug: astrada-network-bulk-feeds-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Subaccount resource
  name: Astrada Subaccounts API
  slug: astrada-subaccounts-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Access transaction matches between bank and card transactions, including confidence scores and match reasoning.
  name: Astrada Transaction Matches API
  slug: astrada-transaction-matches-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Transaction messages resource
  name: Astrada Transaction Messages API
  slug: astrada-transaction-messages-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Transaction resource
  name: Astrada Transactions API
  slug: astrada-transactions-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Manage webhooks
  name: Astrada Webhooks API
  slug: astrada-webhooks-api
artifact_total: 57
asyncapis:
- description: Webhook event surface for the Astrada API, generated from the documented Event Types and webhook delivery mechanics. Astrada delivers events via HTTP POST to registered HTTPS endpoints with at-least-o
  name: Astrada Webhook Events
  slug: astrada-events-asyncapi
- description: ''
  name: Astrada Webhooks
  slug: astrada-webhooks
collections:
- collection_type: postman
  name: Astrada bank-accounts API
  slug: postman-astrada-bank-accounts-api
- collection_type: postman
  name: Astrada bank-accounts bank-links API
  slug: postman-astrada-bank-links-api
- collection_type: postman
  name: Astrada bank-accounts bank-subscriptions API
  slug: postman-astrada-bank-subscriptions-api
- collection_type: postman
  name: Astrada bank-accounts bank-transactions API
  slug: postman-astrada-bank-transactions-api
- collection_type: postman
  name: Astrada bank-accounts bin-lookup API
  slug: postman-astrada-bin-lookup-api
- collection_type: postman
  name: Astrada bank-accounts card API
  slug: postman-astrada-card-api
- collection_type: postman
  name: Astrada bank-accounts card-subscription API
  slug: postman-astrada-card-subscription-api
- collection_type: postman
  name: Astrada bank-accounts card-verification API
  slug: postman-astrada-card-verification-api
- collection_type: postman
  name: Astrada bank-accounts enrollment-methods API
  slug: postman-astrada-enrollment-methods-api
- collection_type: postman
  name: Astrada bank-accounts network-bulk-feeds API
  slug: postman-astrada-network-bulk-feeds-api
- collection_type: postman
  name: Astrada bank-accounts subaccounts API
  slug: postman-astrada-subaccounts-api
- collection_type: postman
  name: Astrada bank-accounts transaction-matches API
  slug: postman-astrada-transaction-matches-api
- collection_type: postman
  name: Astrada bank-accounts transaction-messages API
  slug: postman-astrada-transaction-messages-api
- collection_type: postman
  name: Astrada bank-accounts transactions API
  slug: postman-astrada-transactions-api
- collection_type: postman
  name: Astrada bank-accounts webhooks API
  slug: postman-astrada-webhooks-api
- collection_type: open
  name: Astrada bank-accounts API
  slug: open-astrada-bank-accounts-api
- collection_type: open
  name: Astrada bank-accounts bank-links API
  slug: open-astrada-bank-links-api
- collection_type: open
  name: Astrada bank-accounts bank-subscriptions API
  slug: open-astrada-bank-subscriptions-api
- collection_type: open
  name: Astrada bank-accounts bank-transactions API
  slug: open-astrada-bank-transactions-api
- collection_type: open
  name: Astrada bank-accounts bin-lookup API
  slug: open-astrada-bin-lookup-api
- collection_type: open
  name: Astrada bank-accounts card API
  slug: open-astrada-card-api
- collection_type: open
  name: Astrada bank-accounts card-subscription API
  slug: open-astrada-card-subscription-api
- collection_type: open
  name: Astrada bank-accounts card-verification API
  slug: open-astrada-card-verification-api
- collection_type: open
  name: Astrada bank-accounts enrollment-methods API
  slug: open-astrada-enrollment-methods-api
- collection_type: open
  name: Astrada bank-accounts network-bulk-feeds API
  slug: open-astrada-network-bulk-feeds-api
- collection_type: open
  name: Astrada bank-accounts subaccounts API
  slug: open-astrada-subaccounts-api
- collection_type: open
  name: Astrada bank-accounts transaction-matches API
  slug: open-astrada-transaction-matches-api
- collection_type: open
  name: Astrada bank-accounts transaction-messages API
  slug: open-astrada-transaction-messages-api
- collection_type: open
  name: Astrada bank-accounts transactions API
  slug: open-astrada-transactions-api
- collection_type: open
  name: Astrada bank-accounts webhooks API
  slug: open-astrada-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/astrada/capabilities/astrada-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/astrada-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/astrada/overlays/astrada-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/astrada-openapi-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/astrada/overview
- group: commercial
  href: https://artifacts.apis.io/astrada/terms/astrada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astrada-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astrada/privacy/astrada-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astrada-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astrada/compliance/astrada-compliance.yml
  title: ''
  type: Attestations
  url: compliance/astrada-compliance.yml
- group: other
  href: https://artifacts.apis.io/astrada/eligibility/astrada-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astrada-eligibility.yml
- group: company
  title: ''
  type: Website
  url: https://astrada.co/
- group: start
  title: ''
  type: Portal
  url: https://docs.astrada.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.astrada.co/docs/home
- group: docs
  title: ''
  type: APIReference
  url: https://docs.astrada.co/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.astrada.co/docs/getting-started-1
- group: company
  title: ''
  type: Blog
  url: https://astrada.co/blog
- group: operate
  title: ''
  type: Support
  url: https://astrada.co/company/contact
- group: start
  title: ''
  type: SignUp
  url: https://astrada.co/company/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.astrada.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://astrada.co/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://astrada.co/legal
- group: auth
  title: ''
  type: Security
  url: https://astrada.co/security
- group: auth
  title: ''
  type: Compliance
  url: https://astrada.co/security
- group: auth
  href: https://artifacts.apis.io/astrada/authentication/astrada-authentication.yml
  title: ''
  type: Authentication
  url: authentication/astrada-authentication.yml
- group: auth
  href: https://artifacts.apis.io/astrada/scopes/astrada-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/astrada-scopes.yml
- group: design
  href: https://artifacts.apis.io/astrada/conventions/astrada-conventions.yml
  title: ''
  type: Conventions
  url: conventions/astrada-conventions.yml
- group: design
  href: https://artifacts.apis.io/astrada/errors/astrada-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/astrada-problem-types.yml
- group: build
  href: https://artifacts.apis.io/astrada/errors/astrada-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/astrada-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/astrada/lifecycle/astrada-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/astrada-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/astrada/changelog/astrada-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/astrada-changelog.yml
- group: start
  href: https://artifacts.apis.io/astrada/sandbox/astrada-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/astrada-sandbox.yml
- group: design
  href: https://artifacts.apis.io/astrada/components/astrada-components.yml
  title: ''
  type: Components
  url: components/astrada-components.yml
- group: design
  href: https://artifacts.apis.io/astrada/data-model/astrada-data-model.yml
  title: ''
  type: DataModel
  url: data-model/astrada-data-model.yml
- group: design
  href: https://artifacts.apis.io/astrada/conformance/astrada-conformance.yml
  title: ''
  type: Conformance
  url: conformance/astrada-conformance.yml
- group: docs
  href: https://artifacts.apis.io/astrada/asyncapi/astrada-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/astrada-events-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/astrada/asyncapi/astrada-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/astrada-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/astrada/mcp/astrada-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/astrada-mcp.yml
- group: agent
  href: https://artifacts.apis.io/astrada/llms/astrada-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astrada-llms.txt
- group: agent
  href: https://artifacts.apis.io/astrada/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/astrada/agentic-access/astrada-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/astrada-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/astrada/security/astrada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astrada-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/astrada/security/astrada-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/astrada-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/astrada/security/astrada-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/astrada-trust-center.yml
created: '2026-07-17'
description: Astrada is the data layer for autonomous finance, providing real-time, structured card transaction data pulled directly from the card networks rather than relying on delayed bank feeds. Its Transaction Data API lets expense management, travel, and accounting/ERP platforms enroll corporate cards (with 3DS cardholder verification), receive real-time transaction messages and enriched transactions, link bank accounts, and auto-reconcile card-to-bank activity. Founded in 2024 by Salman Syed (ex-Mastercard, Marqeta, Fidel API), Astrada is PCI DSS v4 Level 1 certified, a Mastercard Start Path and Visa Ventures portfolio company, and is backed by QED Investors.
image: https://files.readme.io/45785f4-brandmark-blue.svg
layout: provider
modified: '2026-07-18'
name: Astrada
nav: Providers
network: true
overview: 'Astrada publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Bank Accounts API, Bank Links API, Bank Subscriptions API, and 12 more. Tagged areas include Company, Fintech, Payments, Card Data, and Transaction Data.


  The Astrada catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Astrada''s developer surface includes developer portal, documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 33 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Astrada API Rules
  rule_count: 64
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 13
  slug: astrada-rules
scopes:
- name: Astrada Scopes
  scope_count: 34
  slug: astrada-scopes
  summary_line: 34 scopes · implicit
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.31
      facet: regulatory
      mean: 19.5
      score: 48.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.68
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 58.2
    developer_ergonomics: 67.3
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 48.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/astrada/astrada-2026-07-25T201455.png
security:
- kind: authentication
  name: Astrada Authentication
  slug: astrada-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Astrada Domain Security
  slug: astrada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Astrada Vulnerability Disclosure
  slug: astrada-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Astrada Trust Center
  slug: astrada-trust-center
  summary_line: PCI DSS v4 Level 1 Service Provider, GDPR, CCPA
skill_count: 3
skills:
- name: Enroll a card and monitor its transactions
  slug: astrada-enroll-and-monitor-card
- name: Link a bank account and reconcile card transactions
  slug: astrada-link-bank-and-reconcile
- name: Register and verify Astrada webhooks
  slug: astrada-manage-webhooks
slug: astrada
tags:
- Company
- Fintech
- Payments
- Card Data
- Transaction Data
- Reconciliation
- Expense Management
- Data Infrastructure
website: https://astrada.co/
---
