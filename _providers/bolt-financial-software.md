---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Bolt Financial Software Agentic Access
  operation_count: 31
  slug: bolt-financial-software-agentic-access
  summary_line: 31 operations · 22 acting
api_count: 1
apis:
- baseURL: https://api.bolt.com
  baseurl_source: declared
  description: Use the Account endpoint to view and manage customer accounts. Perform actions such as creating an account, updating an address, or adding a payment method. This endpoint is for merchants using the Ac
  name: Bolt Financial Software Account API
  slug: bolt-financial-software-account-api
- baseURL: https://api.bolt.com
  baseurl_source: declared
  description: Use this resource to retrieve and set Merchant Callback URLs. Bolt uses these URLs to exchange information with your commerce server. See our related guide [About the Merchant Callback API](https://he
  name: Bolt Financial Software Configuration API
  slug: bolt-financial-software-configuration-api
- baseURL: https://api.bolt.com
  baseurl_source: declared
  description: Use this endpoint to retrieve an OAuth token. Use the token to allow your ecommerce server to make calls to the Account endpoint and create a one-click checkout experience for shoppers. See related gu
  name: Bolt Financial Software OAuth API
  slug: bolt-financial-software-oauth-api
- baseURL: https://api.bolt.com
  baseurl_source: declared
  description: Use the Orders API to interact with the customer's cart throughout the checkout process. Pre-checkout, perform actions such as validating inventory, verifying discounts, and calculating taxes. Post-ch
  name: Bolt Financial Software Orders API
  slug: bolt-financial-software-orders-api
- baseURL: https://api.bolt.com
  baseurl_source: declared
  description: '[Statements](/merchants/references/financials/statements/) are available in the Merchant Dashboard for merchants who use Bolt Payments as their processor. Merchants using other processors do not recei'
  name: Bolt Financial Software Statements API
  slug: bolt-financial-software-statements-api
- baseURL: https://api.bolt.com
  baseurl_source: declared
  description: The testing endpoint allows you to test various functionality within Bolt. Create a test credit card to process a test payment in your store. You can also simulate tracking an order’s shipment and pro
  name: Bolt Financial Software Testing API
  slug: bolt-financial-software-testing-api
- baseURL: https://api.bolt.com
  baseurl_source: declared
  description: Use the Transactions endpoint to authorize payments when the shopper checks out and handle post authorization actions such as captures and refunds. You can use a shopper's existing saved payment infor
  name: Bolt Financial Software Transactions API
  slug: bolt-financial-software-transactions-api
- baseURL: https://api.bolt.com
  baseurl_source: declared
  description: Set up webhooks to notify your backend of events within Bolt. These webhooks can communicate with your OMS or other systems to keep them up to date with Bolt. See our related guide on [Webhooks](https
  name: Bolt Financial Software Webhooks API
  slug: bolt-financial-software-webhooks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Bolt Financial Software Webhooks
  slug: bolt-financial-software-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/bolt-financial-software/agentic-access/bolt-financial-software-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bolt-financial-software-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial-software/rules/bolt-financial-software-rules.yml
  title: ''
  type: Spectral
  url: rules/bolt-financial-software-rules.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial-software/json-ld/bolt-financial-software-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bolt-financial-software-context.jsonld
- group: design
  href: https://artifacts.apis.io/bolt-financial-software/vocabulary/bolt-financial-software-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bolt-financial-software-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bolt-financial-software/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial-software/asyncapi/bolt-financial-software-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bolt-financial-software-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial-software/data-model/bolt-financial-software-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bolt-financial-software-data-model.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial-software/conventions/bolt-financial-software-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bolt-financial-software-conventions.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial-software/conventions/bolt-financial-software-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bolt-financial-software-conventions.yml
- group: start
  href: https://artifacts.apis.io/bolt-financial-software/sandbox/bolt-financial-software-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bolt-financial-software-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/bolt-financial-software/authentication/bolt-financial-software-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bolt-financial-software-authentication.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial-software/errors/bolt-financial-software-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bolt-financial-software-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial-software/conformance/bolt-financial-software-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bolt-financial-software-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bolt-financial-software/llms/bolt-financial-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bolt-financial-software-llms.txt
- group: other
  href: https://artifacts.apis.io/bolt-financial-software/hosts/bolt-financial-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bolt-financial-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/bolt-financial-software/vendors/bolt-financial-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bolt-financial-software-vendors.yml
- group: build
  href: https://artifacts.apis.io/bolt-financial-software/packages/bolt-financial-software-packages.yml
  title: ''
  type: SDKs
  url: packages/bolt-financial-software-packages.yml
- group: build
  href: https://artifacts.apis.io/bolt-financial-software/packages/bolt-financial-software-packages.yml
  title: ''
  type: Packages
  url: packages/bolt-financial-software-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.boltapp.com/releases/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BoltApp
- group: auth
  href: https://artifacts.apis.io/bolt-financial-software/scopes/bolt-financial-software-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bolt-financial-software-scopes.yml
- group: auth
  href: https://artifacts.apis.io/bolt-financial-software/security/bolt-financial-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bolt-financial-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boltapp.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.boltapp.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://help.boltapp.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://help.boltapp.com/api-bolt/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.boltapp.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.boltapp.com/
- group: operate
  title: ''
  type: Support
  url: https://help.boltapp.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boltapp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boltapp.com/terms
created: '2026-12-12'
description: Bolt Financial Software provides a modern payments platform that enables merchants to accept payments, manage checkout experiences, and protect against fraud. The company offers a suite of APIs for checkout, payments, subscriptions, fraud detection, and digital‑goods handling, supporting web, mobile, and in‑app integrations. Bolt emphasizes one‑click checkout, modular SDKs, and a developer‑friendly portal with extensive documentation, sandbox environments, and support resources. It serves enterprises, startups, and high‑risk merchants worldwide, aiming to simplify payment flows while delivering security and compliance.
image: https://res.cloudinary.com/dugcmkito/image/upload/v1761570426/meta_image_home_1x_455b9a42a3.webp
json_schemas:
- name: credit_card_account
  property_count: 15
  slug: bolt-financial-software-credit-card-account
- name: merchant_credit_card_authorization_recharge
  property_count: 11
  slug: bolt-financial-software-merchant-credit-card-authorization-recharge
- name: merchant_credit_card_authorization
  property_count: 12
  slug: bolt-financial-software-merchant-credit-card-authorization
- name: order_create
  property_count: 6
  slug: bolt-financial-software-order-create
- name: transaction_details_view
  property_count: 46
  slug: bolt-financial-software-transaction-details-view
- name: transaction_view
  property_count: 30
  slug: bolt-financial-software-transaction-view
jsonld:
- class_count: 120
  name: Bolt Financial Software Context
  property_count: 323
  slug: bolt-financial-software-context
layout: provider
modified: '2026-12-12'
name: Bolt Financial Software
nav: Providers
network: true
overview: 'Bolt Financial Software publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Configuration API, OAuth API, and 5 more. Tagged areas include Company, Payments, Checkout, and Fraud Prevention.


  The Bolt Financial Software catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bolt Financial Software''s developer surface includes sandbox, authentication, changelog, documentation, API reference, pricing, support, and 24 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Bolt Financial Software API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 9
  slug: bolt-financial-software-rules
scopes:
- name: Bolt Financial Software Scopes
  scope_count: 3
  slug: bolt-financial-software-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.19
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 57.6
    discoverability: 64.3
    operational_transparency: 40.5
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bolt Financial Software Authentication
  slug: bolt-financial-software-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Bolt Financial Software Domain Security
  slug: bolt-financial-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-account
  slug: bolt-financial-software-get-account
  url: https://artifacts.apis.io/bolt-financial-software/skills/bolt-financial-software-get-account.md
slug: bolt-financial-software
tags:
- Company
- Payments
- Checkout
- Fraud Prevention
website: https://boltapp.com
---
