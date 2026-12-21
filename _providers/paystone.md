---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Paystone Agentic Access
  operation_count: 38
  slug: paystone-agentic-access
  summary_line: 38 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: The Balance Portal API from Paystone — 1 operation(s) for balance portal.
  name: Paystone Balance Portal API
  slug: paystone-balance-portal-api
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: The Client Management API from Paystone — 3 operation(s) for client management.
  name: Paystone Client Management API
  slug: paystone-client-management-api
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: Resource 'Contact' operations.
  name: Paystone Contact API
  slug: paystone-contact-api
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: The Gift Account Type API from Paystone — 2 operation(s) for gift account type.
  name: Paystone Gift Account Type API
  slug: paystone-gift-account-type-api
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: Resource 'Item' operations.
  name: Paystone Item API
  slug: paystone-item-api
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: The Loyalty Account Type API from Paystone — 2 operation(s) for loyalty account type.
  name: Paystone Loyalty Account Type API
  slug: paystone-loyalty-account-type-api
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: The Loyalty Transaction API from Paystone — 2 operation(s) for loyalty transaction.
  name: Paystone Loyalty Transaction API
  slug: paystone-loyalty-transaction-api
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: The Member Portal API from Paystone — 1 operation(s) for member portal.
  name: Paystone Member Portal API
  slug: paystone-member-portal-api
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: The Merchant Management API from Paystone — 5 operation(s) for merchant management.
  name: Paystone Merchant Management API
  slug: paystone-merchant-management-api
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: The Prepaid Transaction API from Paystone — 2 operation(s) for prepaid transaction.
  name: Paystone Prepaid Transaction API
  slug: paystone-prepaid-transaction-api
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: The Promo Account Type API from Paystone — 2 operation(s) for promo account type.
  name: Paystone Promo Account Type API
  slug: paystone-promo-account-type-api
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: Resource 'Reward' operations.
  name: Paystone Reward API
  slug: paystone-reward-api
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: The User Management API from Paystone — 2 operation(s) for user management.
  name: Paystone User Management API
  slug: paystone-user-management-api
- baseURL: https://api.paystone.com
  baseurl_source: declared
  description: The Webhook Management API from Paystone — 2 operation(s) for webhook management.
  name: Paystone Webhook Management API
  slug: paystone-webhook-management-api
artifact_total: 25
asyncapis:
- description: ''
  name: Paystone Datacandy Webhooks
  slug: paystone-datacandy-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/paystone/plans/paystone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paystone-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.paystone.com/resources/tag/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.paystone.com/resources/rss.xml
- group: other
  href: https://artifacts.apis.io/paystone/capabilities/paystone-capability-edges.yml
  title: Paystone Business Capability Map
  type: CapabilityMap
  url: capabilities/paystone-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/paystone/authentication/paystone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paystone-authentication.yml
- group: agent
  href: https://artifacts.apis.io/paystone/agentic-access/paystone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paystone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paystone/security/paystone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paystone-domain-security.yml
- group: design
  href: https://artifacts.apis.io/paystone/conventions/paystone-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paystone-conventions.yml
- group: design
  href: https://artifacts.apis.io/paystone/errors/paystone-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paystone-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paystone/lifecycle/paystone-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paystone-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paystone/conformance/paystone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paystone-conformance.yml
- group: design
  href: https://artifacts.apis.io/paystone/data-model/paystone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paystone-data-model.yml
- group: agent
  href: https://artifacts.apis.io/paystone/mcp/paystone-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/paystone-mcp.yml
- group: design
  href: https://artifacts.apis.io/paystone/asyncapi/paystone-datacandy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paystone-datacandy-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/paystone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/paystone/llms/paystone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paystone-llms.txt
- group: other
  href: https://artifacts.apis.io/paystone/overlays/paystone-datacandy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paystone-datacandy-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.paystone.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.paystone.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.paystone.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.paystone.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paystone.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.paystone.com/resources
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.paystone.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paystone.com
- group: start
  title: ''
  type: Login
  url: https://hub.paystone.com/login
- group: start
  title: ''
  type: SignUp
  url: https://start.paystone.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paystone.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paystone.com/legal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Paystone
- group: commercial
  href: https://artifacts.apis.io/paystone/terms/paystone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paystone-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paystone/privacy/paystone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paystone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paystone/eligibility/paystone-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paystone-eligibility.yml
created: '2026-07-24'
description: 'Paystone is a Canadian payment processing and customer-engagement company headquartered in London, Ontario, positioning itself as one of the country''s largest bank-independent payment processors. It sells card-present terminals, online checkout and hosted payment pages, virtual terminals, invoicing, and recurring billing to Canadian small and mid-sized businesses, and layers loyalty, gift-card, and reputation-marketing products on top of the payment rails. Paystone owns DataCandy, a long-standing Canadian gift-card and loyalty platform, and it is DataCandy that carries Paystone''s public, self-serve, documented API surface: a live API Platform (Hydra/JSON-LD) REST API at api.paystone.com covering merchants, clients, contacts, gift/loyalty/ prepaid/promo account types, transactions, member and balance portals, and webhooks, authenticated with JWT bearer tokens and documented through an interactive Swagger UI. Paystone''s core card-acquiring and payment-gateway processing is
  delivered as a merchant product rather than a publicly self-serve developer API, so the honest developer story here is the DataCandy gift-and-loyalty platform API, not a public payments/acquiring API.'
finops:
- has_sources: true
  method: derived
  name: Paystone Finops
  primary_unit: transaction
  service_category: ''
  slug: paystone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Paystone
nav: Providers
network: true
overview: 'Paystone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Balance Portal API, Client Management API, Contact API, and 11 more. Tagged areas include Payments, Canada, Payment Processing, Acquiring, and Gift Cards.


  The Paystone catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Paystone''s developer surface includes engineering blog, authentication, documentation, API reference, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Paystone Plans Pricing
  plan_count: 6
  slug: paystone-plans-pricing
- name: Paystone Price Estimates
  plan_count: 0
  slug: paystone-price-estimates
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Paystone API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 3
  slug: paystone-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.27
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 60.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - north-america
    - united-kingdom-ireland
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paystone/paystone-2026-08-07T191657.png
security:
- kind: authentication
  name: Paystone Authentication
  slug: paystone-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Paystone Domain Security
  slug: paystone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Onboard a DataCandy client and its first merchant
  slug: paystone-onboard-client-and-merchant
- name: Reconcile loyalty and prepaid transactions
  slug: paystone-reconcile-loyalty-transactions
- name: Subscribe to DataCandy webhooks
  slug: paystone-subscribe-to-webhooks
slug: paystone
tags:
- Payments
- Canada
- Payment Processing
- Acquiring
- Gift Cards
- Loyalty
- Subscription
- Billing
- Merchant Services
website: https://www.paystone.com/
---
