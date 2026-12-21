---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Tremendous Agentic Access
  operation_count: 22
  slug: tremendous-agentic-access
  summary_line: 22 operations · 8 acting
api_count: 1
apis:
- baseURL: https://testflight.tremendous.com/api/v2
  baseurl_source: declared
  description: Manage reward presentation and product catalogs
  name: Tremendous Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List reward campaigns
    question: Which reward campaigns does our organization have set up?
  - id: getCampaign
    intent: Get a reward campaign
    question: What are the details of one specific campaign?
  phrasing_ops: 2
  slug: tremendous-campaigns-api
- baseURL: https://testflight.tremendous.com/api/v2
  baseurl_source: declared
  description: Manage funding sources for sending rewards
  name: Tremendous Funding Sources API
  phrasing_intents:
  - id: listFundingSources
    intent: List funding sources
    question: Which funding sources can I pay out to?
  phrasing_ops: 1
  slug: tremendous-funding-sources-api
- baseURL: https://testflight.tremendous.com/api/v2
  baseurl_source: declared
  description: View and manage invoices
  name: Tremendous Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have been sent to my recipients?
  - id: getInvoice
    intent: Get an invoice
    question: What are the details of one invoice?
  phrasing_ops: 2
  slug: tremendous-invoices-api
- baseURL: https://testflight.tremendous.com/api/v2
  baseurl_source: declared
  description: Manage organization members
  name: Tremendous Members API
  phrasing_intents:
  - id: listMembers
    intent: List members of the organization
    question: Who are the members of my organization?
  - id: createMember
    intent: Invite a new member to the organization
    question: How do I invite a new person to our organization?
  phrasing_ops: 2
  slug: tremendous-members-api
- baseURL: https://testflight.tremendous.com/api/v2
  baseurl_source: declared
  description: Create and manage reward orders
  name: Tremendous Orders API
  phrasing_intents:
  - id: listOrders
    intent: List reward orders
    question: Which reward orders have been sent in my organization?
  - id: createOrder
    intent: Send a reward order
    question: How do I send a gift card or payout to someone?
  - id: getOrder
    intent: Get a reward order
    question: What are the details of one reward order?
  - id: approveOrder
    intent: Approve a pending order
    question: How do I approve an order that is waiting for manual approval?
  phrasing_ops: 4
  slug: tremendous-orders-api
- baseURL: https://testflight.tremendous.com/api/v2
  baseurl_source: declared
  description: Manage organizations (team accounts)
  name: Tremendous Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List my sub-accounts
    question: Which sub-accounts can I access?
  - id: createOrganization
    intent: Create a sub-account
    question: How do I create a new sub-account?
  - id: getOrganization
    intent: Get an organization's details
    question: What are the details of one organization?
  phrasing_ops: 3
  slug: tremendous-organizations-api
- baseURL: https://testflight.tremendous.com/api/v2
  baseurl_source: declared
  description: Browse available payout products and gift cards
  name: Tremendous Products API
  phrasing_intents:
  - id: listProducts
    intent: List payout products
    question: What gift cards and prepaid cards can I send to a recipient?
  phrasing_ops: 1
  slug: tremendous-products-api
- baseURL: https://testflight.tremendous.com/api/v2
  baseurl_source: declared
  description: Manage individual rewards within orders
  name: Tremendous Rewards API
  phrasing_intents:
  - id: getReward
    intent: Get a reward
    question: What are the details of a reward I sent?
  - id: resendReward
    intent: Resend a reward's delivery
    question: Can I resend the email or text that delivered a reward?
  phrasing_ops: 2
  slug: tremendous-rewards-api
- baseURL: https://testflight.tremendous.com/api/v2
  baseurl_source: declared
  description: Configure webhook notifications
  name: Tremendous Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List organization webhooks
    question: Which webhook endpoints are configured for my organization?
  - id: createWebhook
    intent: Configure a webhook endpoint
    question: How do I send Tremendous events to my own endpoint?
  - id: getWebhook
    intent: Get a webhook configuration
    question: What URL and private key does a specific webhook use?
  - id: deleteWebhook
    intent: Remove a webhook
    question: How do I stop events being sent to an endpoint?
  - id: simulateWebhook
    intent: Test a webhook endpoint
    question: How do I check that my endpoint receives webhook events?
  phrasing_ops: 5
  slug: tremendous-webhooks-api
artifact_total: 35
collections:
- collection_type: open
  name: Tremendous API
  slug: open-tremendous-api
- collection_type: open
  name: Tremendous Campaigns API
  slug: open-tremendous-campaigns-api
- collection_type: open
  name: Tremendous Campaigns Funding Sources API
  slug: open-tremendous-funding-sources-api
- collection_type: open
  name: Tremendous Campaigns Invoices API
  slug: open-tremendous-invoices-api
- collection_type: open
  name: Tremendous Campaigns Members API
  slug: open-tremendous-members-api
- collection_type: open
  name: Tremendous Campaigns Orders API
  slug: open-tremendous-orders-api
- collection_type: open
  name: Tremendous Campaigns Organizations API
  slug: open-tremendous-organizations-api
- collection_type: open
  name: Tremendous Campaigns Products API
  slug: open-tremendous-products-api
- collection_type: open
  name: Tremendous Campaigns Rewards API
  slug: open-tremendous-rewards-api
- collection_type: open
  name: Tremendous Campaigns Webhooks API
  slug: open-tremendous-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/tremendous/plans/tremendous-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tremendous-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tremendous/rate-limits/tremendous-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tremendous-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tremendous/finops/tremendous-finops.yml
  title: ''
  type: FinOps
  url: finops/tremendous-finops.yml
- group: other
  href: https://artifacts.apis.io/tremendous/capabilities/tremendous-capability-edges.yml
  title: Tremendous Business Capability Map
  type: CapabilityMap
  url: capabilities/tremendous-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/tremendous-rewards/api-docs/issues
- group: agent
  href: https://artifacts.apis.io/tremendous/agentic-access/tremendous-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tremendous-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tremendous/security/tremendous-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tremendous-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tremendous/security/tremendous-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tremendous-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tremendous/authentication/tremendous-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tremendous-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tremendous/scopes/tremendous-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tremendous-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tremendous-rewards
- group: company
  title: ''
  type: Website
  url: https://www.tremendous.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tremendous.com/
- group: start
  title: ''
  type: Signup
  url: https://app.tremendous.com/auth/sign_up
- group: start
  title: ''
  type: Sandbox
  url: https://testflight.tremendous.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tremendous-rewards
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tremendous-rewards/tremendous-node
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.tremendous.com/changelog
- group: docs
  href: https://artifacts.apis.io/tremendous/json-schema/tremendous-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tremendous-order-schema.json
- group: docs
  href: https://artifacts.apis.io/tremendous/json-schema/tremendous-product-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tremendous-product-schema.json
- group: design
  href: https://artifacts.apis.io/tremendous/json-structure/tremendous-order-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/tremendous-order-structure.json
- group: design
  href: https://artifacts.apis.io/tremendous/json-ld/tremendous-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tremendous-context.jsonld
- group: design
  href: https://artifacts.apis.io/tremendous/rules/tremendous-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tremendous-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tremendous/vocabulary/tremendous-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tremendous-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.tremendous.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.tremendous.com/blog
created: '2025-02-08'
description: Tremendous allows businesses to send rewards, incentives, and payouts worldwide using their simple API and dashboard. Access 2000+ payout methods including US and global bank transfers, Amazon.com gift cards, Visa and Mastercard prepaid cards, PayPal, Venmo, and charity donations. Supports multi-product rewards (recipient choice) and single-product rewards.
examples:
- key_count: 2
  name: Tremendous Create Order Example
  slug: tremendous-create-order-example
finops:
- has_sources: true
  method: derived
  name: Tremendous Finops
  primary_unit: funding
  service_category: ''
  slug: tremendous-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tremendous.png
json_schemas:
- name: Tremendous Order
  property_count: 6
  slug: tremendous-order
- name: Tremendous Product
  property_count: 7
  slug: tremendous-product
json_structures:
- name: Tremendous Order Structure
  property_count: 0
  slug: tremendous-order-structure
jsonld:
- class_count: 21
  name: Tremendous Context
  property_count: 16
  slug: tremendous-context
layout: provider
modified: '2026-05-19'
name: Tremendous
nav: Providers
network: true
overview: 'Tremendous publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Campaigns API, Funding Sources API, Invoices API, and 6 more. Tagged areas include Employee Incentives, Global Payouts, Incentives, Market Research, and Payouts.


  The Tremendous catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tremendous'' developer surface includes authentication, documentation, signup flow, sandbox, changelog, engineering blog, and 20 more developer resources.'
plans:
- name: Tremendous Plans Pricing
  plan_count: 6
  slug: tremendous-plans-pricing
- name: Tremendous Price Estimates
  plan_count: 0
  slug: tremendous-price-estimates
random_paper: 14
rate_limits:
- limit_count: 5
  name: Tremendous Rate Limits
  slug: tremendous-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tremendous — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tremendous-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Tremendous API Rules
  rule_count: 20
  severity_counts:
    error: 3
    hint: 0
    info: 4
    warn: 13
  slug: tremendous-spectral-rules
scopes:
- name: Tremendous Scopes
  scope_count: 3
  slug: tremendous-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.15
  coverage:
    artifact_dirs: 28
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.8
  facets:
    access_clarity: 42.6
    contract_governance: 27.3
    contract_quality: 66.4
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tremendous/tremendous-2026-06-20T195654.png
security:
- kind: authentication
  name: Tremendous Authentication
  slug: tremendous-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Tremendous Domain Security
  slug: tremendous-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Tremendous Vulnerability Disclosure
  slug: tremendous-vulnerability-disclosure
  summary_line: no policy recorded
slug: tremendous
tags:
- Employee Incentives
- Global Payouts
- Incentives
- Market Research
- Payouts
- Rewards
- Loyalty & Incentives
website: https://www.tremendous.com/
---
