---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Global Payments Agentic Access
  operation_count: 6
  slug: global-payments-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- description: The Global Payments Integrated API provides ISVs and software partners with payment integration capabilities including credit card processing, ACH payments, and reporting. The platform supports semi-i
  name: Global Payments Integrated API
  slug: integrated-api
- baseURL: https://apis.globalpay.com
  baseurl_source: declared
  description: Manage chargebacks and disputes.
  name: Global Payments Disputes API
  phrasing_intents:
  - id: listDisputes
    intent: List chargebacks and disputes
    question: Which chargebacks or disputes are open on my account?
  phrasing_ops: 1
  slug: global-payments-disputes-api
- baseURL: https://apis.globalpay.com
  baseurl_source: declared
  description: Manage stored payment methods and tokenization.
  name: Global Payments Payment Methods API
  phrasing_intents:
  - id: listPaymentMethods
    intent: List a customer's stored payment methods
    question: Which cards and payment methods are saved for my customer?
  - id: createPaymentMethod
    intent: Store a new payment method
    question: How do I tokenize and store a card for a customer?
  phrasing_ops: 2
  slug: global-payments-payment-methods-api
- baseURL: https://apis.globalpay.com
  baseurl_source: declared
  description: Access settlement and funding information.
  name: Global Payments Settlements API
  phrasing_intents:
  - id: listSettlements
    intent: List settlement and funding records
    question: Which settlements have been processed in a date range?
  phrasing_ops: 1
  slug: global-payments-settlements-api
- baseURL: https://apis.globalpay.com
  baseurl_source: declared
  description: Process and manage payment transactions.
  name: Global Payments Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List payment transactions
    question: Which transactions went through in a date range?
  - id: createTransaction
    intent: Process a payment transaction
    question: How do I charge a customer's card?
  phrasing_ops: 2
  slug: global-payments-transactions-api
artifact_total: 18
collections:
- collection_type: open
  name: Global Payments Unified Payments Disputes API
  slug: open-global-payments-disputes-api
- collection_type: open
  name: Global Payments Unified Payments Disputes Payment Methods API
  slug: open-global-payments-payment-methods-api
- collection_type: open
  name: Global Payments Unified Payments Disputes Settlements API
  slug: open-global-payments-settlements-api
- collection_type: open
  name: Global Payments Unified Payments Disputes Transactions API
  slug: open-global-payments-transactions-api
- collection_type: open
  name: Global Payments Unified Payments API
  slug: open-global-payments-unified-payments-api
common:
- group: commercial
  href: https://artifacts.apis.io/global-payments/plans/global-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/global-payments-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/global-payments/rate-limits/global-payments-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/global-payments-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/global-payments/finops/global-payments-finops.yml
  title: ''
  type: FinOps
  url: finops/global-payments-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.globalpayments.com/insights
- group: other
  href: https://artifacts.apis.io/global-payments/capabilities/global-payments-capability-edges.yml
  title: Global Payments Business Capability Map
  type: CapabilityMap
  url: capabilities/global-payments-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/global-payments/agentic-access/global-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/global-payments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/global-payments/security/global-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/global-payments-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/global-payments/authentication/global-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/global-payments-authentication.yml
- group: auth
  href: https://artifacts.apis.io/global-payments/scopes/global-payments-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/global-payments-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/globalpayments
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/global-payments
- group: start
  title: ''
  type: Portal
  url: https://developer.globalpayments.com/
- group: company
  title: ''
  type: Website
  url: https://www.globalpayments.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.globalpayments.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/globalpayments/agent-skills
created: '2026-03-21'
description: Global Payments is a leading worldwide provider of payment technology and software solutions delivering innovative services to customers globally. The company operates developer portals at developer.globalpayments.com and developer.globalpaymentsintegrated.com, offering a unified cloud-powered REST API for payment facilitation, card issuing, and multi-currency processing, along with integrated payment solutions for ISVs and software partners.
finops:
- has_sources: true
  method: generated
  name: Global Payments Finops
  primary_unit: ''
  service_category: Payments
  slug: global-payments-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/global-payments.png
layout: provider
modified: '2026-10-06'
name: Global Payments
nav: Providers
network: true
overview: 'Global Payments publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Disputes API, Payment Methods API, Settlements API, and 2 more. Tagged areas include E-Commerce, Payment Processing, Payment Technology, Payments, and Point-of-Sale.


  The Global Payments catalog on APIs.io includes 1 Spectral governance ruleset.


  Global Payments'' developer surface includes engineering blog, authentication, developer portal, and 12 more developer resources.'
plans:
- name: Global Payments Plans Pricing
  plan_count: 2
  slug: global-payments-plans-pricing
press:
- date: ''
  title: Global Payments Inc. (@GlobalPaymentsInc)
  url: https://www.facebook.com/GlobalPaymentsInc/
- date: ''
  title: AI's vital role in payments and commerce
  url: https://www.globalpayments.com/insights/ai-in-payments-and-commerce
- date: ''
  title: BofA's New GenAI Assistant Transforms Global Payments ...
  url: https://www.prnewswire.com/news-releases/bofas-new-genai-assistant-transforms-global-payments-solutions-302570314.html
- date: ''
  title: Global Payments Unveils AI-First Genius Handheld Built for ...
  url: https://www.businesswire.com/news/home/20260512297137/en/Global-Payments-Unveils-AI-First-Genius-Handheld-Built-for-the-Future-of-Commerce
- date: ''
  title: Global Payments Joins Forces with AWS to Deliver ...
  url: https://investors.globalpayments.com/news-events/press-releases/detail/49/global-payments-joins-forces-with-aws-to-deliver-the-future
random_paper: 31
rate_limits:
- limit_count: 2
  name: Global Payments Rate Limits
  slug: global-payments-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Global Payments API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: global-payments-rules
scopes:
- name: Global Payments Scopes
  scope_count: 4
  slug: global-payments-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 19.5
      score: 15.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.27
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 34.2
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/global-payments/global-payments-2026-06-20T181917.png
security:
- kind: authentication
  name: Global Payments Authentication
  slug: global-payments-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Global Payments Domain Security
  slug: global-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: global-payments
tags:
- E-Commerce
- Payment Processing
- Payment Technology
- Payments
- Point-of-Sale
- Fortune 1000
website: https://www.globalpayments.com/
---
