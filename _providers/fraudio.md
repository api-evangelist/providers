---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Fraudio provides a real‑time fraud scoring API accessible at the central API host.
  name: Fraudio API
  slug: fraudio-api-2
- baseURL: https://api.fraudio.com
  baseurl_source: declared
  description: Fraudio API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Fraudio API
  slug: fraudio-api
artifact_total: 12
asyncapis:
- description: ''
  name: Fraudio Webhooks
  slug: fraudio-webhooks
common:
- group: design
  href: https://artifacts.apis.io/fraudio/asyncapi/fraudio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fraudio-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/fraudio/changelog/fraudio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fraudio-changelog.yml
- group: design
  href: https://artifacts.apis.io/fraudio/rules/fraudio-rules.yml
  title: ''
  type: Spectral
  url: rules/fraudio-rules.yml
- group: design
  href: https://artifacts.apis.io/fraudio/json-ld/fraudio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fraudio-context.jsonld
- group: design
  href: https://artifacts.apis.io/fraudio/vocabulary/fraudio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fraudio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fraudio/data-model/fraudio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fraudio-data-model.yml
- group: design
  href: https://artifacts.apis.io/fraudio/conformance/fraudio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fraudio-conformance.yml
- group: other
  href: https://artifacts.apis.io/fraudio/hosts/fraudio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fraudio-hosts.yml
- group: other
  href: https://artifacts.apis.io/fraudio/vendors/fraudio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fraudio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fraudio.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fraudio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fraudio.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fraudio.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.fraudio.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.fraudio.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fraudio.com/1.0/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fraudio.com/
- group: auth
  href: https://artifacts.apis.io/fraudio/security/fraudio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fraudio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fraudio.com
- group: company
  title: ''
  type: About
  url: https://www.fraudio.com/we-are-fraudio
- group: company
  title: ''
  type: Blog
  url: https://www.fraudio.com/blog
- group: operate
  title: ''
  type: ContactUs
  url: https://www.fraudio.com/contact-us
- group: auth
  title: ''
  type: AuthorisedPushPaymentFraud
  url: https://www.fraudio.com/authorised-push-payment-fraud-detection
- group: other
  title: ''
  type: MoneyMuleDetection
  url: https://www.fraudio.com/money-mule-detection
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fraudio
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/lifeatfraudio
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/lifeatfraudio
coverage:
  checked: '2026-12-09'
  detail: Docs are publicly accessible but provide no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.fraudio.com/1.0/api-endpoints/api-intro
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: Fraudio is an Amsterdam-based payments fraud detection and financial-crime scale-up founded in 2019 by João Moura (CEO), Nathan Trousdell (COO), and team, with additional offices in London, Lisbon, and Barcelona. Fraudio delivers AI- and machine-learning-driven fraud detection as a managed service to merchant acquirers, payment service providers, card issuers, and banks, with a product line that covers card payment fraud, merchant initiated fraud, anti-money laundering, authorised push payment (APP) fraud, and money mule detection. The company markets itself as "Generation 3" fraud detection, advancing past rule-based (Gen 1) and bespoke per-customer ML (Gen 2) approaches by training a single centralized "patent pending AI super brain" on the pooled transaction history of all of its customers, claiming network-effect performance gains versus single-tenant models. Fraudio integrates with customers through a plug-and-play real-time scoring API with sub-100ms response times, configurable
  risk-appetite thresholds, and no upfront integration or setup cost. Customers include Viva Wallet, Silverflow, Pismo, Bancontact, Fazz, PayTabs, IXOPAY, Bold.co, SaltPay, WiPay, ePayco, and LOQR. Fraudio is ISO 27001 certified, was selected for the Visa Innovation Program (2023), is co-financed by the EU Lisboa 2030 programme, has raised roughly $3.3M seed plus a Series A round (March 2025), and counts BigStar Ventures, BYND Venture Capital, Teya, Viva Wallet, Portugal Ventures, Iberis Capital, Shilling, and CTT among its investors. There is no public developer portal, no open API reference, no public OpenAPI spec, no SDK, and no GitHub organization — the fraud-scoring API is delivered as a gated B2B integration through a commercial sales process.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fraudio.png
json_schemas:
- name: PostV1TransactionsAccountBankTransfersRequest
  property_count: 1
  slug: fraudio-post-v1-transactions-account-bank-transfers-request
- name: PostV1TransactionsChargebacksRequest
  property_count: 1
  slug: fraudio-post-v1-transactions-chargebacks-request
- name: PostV1TransactionsDisputeEventsRequest
  property_count: 1
  slug: fraudio-post-v1-transactions-dispute-events-request
- name: PostV1TransactionsPaymentFraudScoreRequest
  property_count: 60
  slug: fraudio-post-v1-transactions-payment-fraud-score-request
- name: PostV1TransactionsPostAuthRequest
  property_count: 14
  slug: fraudio-post-v1-transactions-post-auth-request
- name: PostV1TransactionsScoreRequest
  property_count: 60
  slug: fraudio-post-v1-transactions-score-request
jsonld:
- class_count: 7
  name: Fraudio Context
  property_count: 79
  slug: fraudio-context
layout: provider
modified: '2026-05-25'
name: Fraudio
nav: Providers
network: true
overview: 'Fraudio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fraud Prevention, Payment Fraud, AML, Financial Crime, and Payments.


  The Fraudio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fraudio''s developer surface includes changelog, pricing, getting-started guide, documentation, engineering blog, and 22 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Fraudio API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: fraudio-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 19.5
      score: 12.2
      weight: 0.15
    base: 34.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.97
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 33.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fraudio/fraudio-2026-06-20T181510.png
security:
- kind: domain-security
  name: Fraudio Domain Security
  slug: fraudio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fraudio
tags:
- Fraud Prevention
- Payment Fraud
- AML
- Financial Crime
- Payments
- Acquirers
- Payment Service Providers
- Card Issuers
- Banking
- Machine Learning
- Artificial Intelligence
- Risk Scoring
- Netherlands
- Amsterdam
website: https://www.fraudio.com
---
