---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 17.7
  scored_at: '2026-12-26'
api_count: 15
apis:
- description: The Capital One Account Lookup API is a DevExchange product that lets approved partners resolve and retrieve consumer account information such as balances, transaction history, and account status. Int
  name: Capital One Account Lookup API
  slug: account-lookup-api
- description: 'The Capital One Authorizations API lets approved partners programmatically validate and authorize financial transactions against Capital One''s platform in real time. It supports payment authorization '
  name: Capital One Authorizations API
  slug: authorizations-api
- description: The Capital One Credit Offers API provides approved partners programmatic access to Capital One credit card offers, including rewards programs, interest rates, fees, and eligibility criteria. Partners
  name: Capital One Credit Offers API
  slug: credit-offers-api
- description: The Capital One Customer Transactions product exposes consumer-permissioned transaction data so approved partners can retrieve and reconcile a customer's Capital One transaction activity. It underpins
  name: Capital One Customer Transactions
  slug: customer-transactions
- description: The Capital One Data Protection and Client Authentication Public Key Sharing API lets integrating clients securely exchange public keys with Capital One to establish encrypted, authenticated communica
  name: Capital One Data Protection and Client Authentication Public Key Sharing API
  slug: data-protection-and-client-authentication-public-key-sharing-api
- description: The Capital One Digital Auto Financing Credit Application API lets approved partners such as dealers and auto-marketplaces submit and process auto loan applications through Capital One's digital finan
  name: Capital One Digital Auto Financing Credit Application API
  slug: digital-auto-financing-credit-application-api
- description: The Capital One Enhanced Decisioning Data API gives approved partners access to data signals that support credit, risk, and fraud decisioning workflows. Partners use it to enrich underwriting and elig
  name: Capital One Enhanced Decisioning Data API
  slug: enhanced-decisioning-data-api
- description: The Capital One In-Store Credit Card Payments API lets merchants process Capital One credit card payments directly within their in-store point-of-sale flows. It supports accepting card payments, issui
  name: Capital One In-Store Credit Card Payments API
  slug: in-store-credit-card-payments-api
- description: The Capital One POS Credit Card Application API lets merchants embed a Capital One credit card application directly into their point-of-sale checkout experience, so customers can apply and be decision
  name: Capital One POS Credit Card Application API
  slug: pos-credit-card-application-api
- description: The Capital One Partner Account Summary API provides approved partners consumer-permissioned access to account summary information such as balances, transaction history, and pending transactions in re
  name: Capital One Partner Account Summary API
  slug: partner-account-summary-api
- description: The Capital One Pre-Application Orchestrator API coordinates the pre-application steps for financial products such as loans and credit cards, including gathering and validating customer information, c
  name: Capital One Pre-Application Orchestrator API
  slug: pre-application-orchestrator-api
- description: The Capital One Real-Time Proactive Prescreen API lets approved partners assess consumer creditworthiness in real time to support targeted, pre-screened credit offers. Partners use it to decide whethe
  name: Capital One Real-Time Proactive Prescreen API
  slug: real-time-proactive-prescreen-api
- description: The Capital One Retrieve Consumer Bank Products API lets approved partners access information about a consumer's Capital One banking products such as credit cards, checking accounts, and savings accou
  name: Capital One Retrieve Consumer Bank Products API
  slug: retrieve-consumer-bank-products-api
- description: The Capital One Shop with Rewards API lets partners integrate Capital One credit card reward points and benefits into online shopping experiences, so cardholders can unlock deals and redeem accumulate
  name: Capital One Shop with Rewards API
  slug: shop-with-rewards-api
- baseURL: https://api-it.cloud.capitalone.com
  baseurl_source: declared
  description: Capital One API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Capital One API
  slug: capital-one-api
artifact_total: 24
common:
- group: design
  href: https://artifacts.apis.io/capital-one/rules/capital-one-rules.yml
  title: ''
  type: Spectral
  url: rules/capital-one-rules.yml
- group: design
  href: https://artifacts.apis.io/capital-one/json-ld/capital-one-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/capital-one-context.jsonld
- group: design
  href: https://artifacts.apis.io/capital-one/vocabulary/capital-one-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/capital-one-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/capital-one/data-model/capital-one-data-model.yml
  title: ''
  type: DataModel
  url: data-model/capital-one-data-model.yml
- group: start
  href: https://artifacts.apis.io/capital-one/sandbox/capital-one-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/capital-one-sandbox.yml
- group: other
  href: https://artifacts.apis.io/capital-one/hosts/capital-one-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capital-one-hosts.yml
- group: build
  href: https://artifacts.apis.io/capital-one/integrations/capital-one-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/capital-one-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/capital-one/vendors/capital-one-vendors.yml
  title: ''
  type: Vendors
  url: vendors/capital-one-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.capitalone.com/about/newsroom
- group: start
  title: ''
  type: Login
  url: https://verified.capitalone.com/auth/signin
- group: company
  title: ''
  type: Website
  url: https://www.capitalone.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.capitalone.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.capitalone.com/documentation/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.capitalone.com/documentation/getting-started
- group: auth
  title: ''
  type: OAuth20
  url: https://developer.capitalone.com/documentation/o-auth
- group: start
  title: ''
  type: Sandbox
  url: https://developer.capitalone.com/documentation/sandbox
- group: operate
  title: ''
  type: FAQ
  url: https://developer.capitalone.com/help/faq
- group: operate
  title: ''
  type: Support
  url: https://developer.capitalone.com/help/tickets
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/capitalone
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/capital-one
- group: company
  title: ''
  type: Blog
  url: https://www.capitalone.com/tech/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.capitalone.com/legal/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.capitalone.com/privacy/
- group: auth
  href: https://artifacts.apis.io/capital-one/security/capital-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capital-one-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/capital-one/well-known/capital-one-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/capital-one-security.txt
- group: agent
  href: https://artifacts.apis.io/capital-one/well-known/capital-one-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/capital-one-well-known.yml
- group: auth
  href: https://artifacts.apis.io/capital-one/security/capital-one-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/capital-one-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.capitalone.com/digital/responsible-disclosure/
- group: auth
  href: https://artifacts.apis.io/capital-one/authentication/capital-one-authentication.yml
  title: ''
  type: Authentication
  url: authentication/capital-one-authentication.yml
- group: design
  href: https://artifacts.apis.io/capital-one/conformance/capital-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/capital-one-conformance.yml
- group: design
  href: https://artifacts.apis.io/capital-one/conventions/capital-one-conventions.yml
  title: ''
  type: Conventions
  url: conventions/capital-one-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/capital-one/plans/capital-one-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/capital-one-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/capital-one/rate-limits/capital-one-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/capital-one-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/capital-one/finops/capital-one-finops.yml
  title: ''
  type: FinOps
  url: finops/capital-one-finops.yml
- group: commercial
  href: https://artifacts.apis.io/capital-one/terms/capital-one-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/capital-one-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/capital-one/privacy/capital-one-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capital-one-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/capital-one/data-license/capital-one-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/capital-one-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/capitalone/VulnHunter
coverage:
  checked: '2026-12-08'
  detail: Capital One provides only HTML documentation on its DevExchange portal with no downloadable OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://developer.capitalone.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-11-15'
description: Capital One is a US money-center bank and financial services company offering credit cards, checking and savings accounts, loans, and auto financing. Through the Capital One DevExchange developer program the bank publishes a catalog of partner-facing production APIs for account lookup, transaction authorizations, credit offers, customer transactions, credit card applications, auto financing, proactive prescreen, partner account summary, shop with rewards, and public key sharing for client authentication. Access is secured with OAuth 2.0 and a public sandbox supports pre-production integration, with production access gated behind partner approval. Developer documentation is HTML-only (the portal is a single-page app); Capital One does not publish downloadable OpenAPI specifications. As an FDX member, Capital One also supports consumer-permissioned open-finance data access through aggregators in the US voluntary open-banking context.
finops:
- has_sources: true
  method: generated
  name: Capital One Finops
  primary_unit: ''
  service_category: Banking API
  slug: capital-one-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/capital-one.png
json_schemas:
- name: GetCreditCardsECommerceFraudPreventionAdditionalTransactionD
  property_count: 6
  slug: capital-one-get-credit-cards-ecommerce-fraud-prevention-additional-transaction-d
jsonld:
- class_count: 1
  name: Capital One Context
  property_count: 6
  slug: capital-one-context
layout: provider
modified: '2026-07-23'
name: Capital One
nav: Providers
network: true
overview: 'Capital One is listed with 15 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Auto Finance, Authorization, Banking, Credit Cards, and Credit Offers.


  The Capital One catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Capital One''s developer surface includes sandbox, documentation, getting-started guide, FAQ, support, engineering blog, authentication, and 31 more developer resources.'
plans:
- name: Capital One Plans Pricing
  plan_count: 1
  slug: capital-one-plans-pricing
press:
- date: ''
  title: Capital One and Clarity Money Announce Data Sharing ...
  url: https://investor.capitalone.com/news-releases/news-release-details/capital-one-and-clarity-money-announce-data-sharing-agreement
- date: ''
  title: Capital One
  url: https://www.facebook.com/capitalone/posts/were-proud-to-announce-that-capital-one-has-joined-the-partnership-on-ai-a-leadi/951935256295459/
- date: ''
  title: Capital One Center
  url: https://usc-capitalone.webflow.io/
- date: ''
  title: Q4 2025 Earnings Release Presentation
  url: https://investor.capitalone.com/static-files/0f5f3bba-b1f9-42c7-8c20-de9c73876ac6
- date: ''
  title: Capital One reaps post-acquisition rewards
  url: https://www.bankingdive.com/news/capital-one-discover-integration-q3-earnings-auto-opportunity-profit-revenue-net-interest-income/803523/
random_paper: 21
rate_limits:
- limit_count: 1
  name: Capital One Rate Limits
  slug: capital-one-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Capital One API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: capital-one-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 20.4
      score: 38.0
      weight: 0.15
    base: 32.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.56
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.2
    catalog_earned_first_party: 0.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 22.3
    developer_ergonomics: 20.2
    discoverability: 80.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fdx
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 38.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/capital-one/capital-one-2026-06-20T173936.png
security:
- kind: authentication
  name: Capital One Authentication
  slug: capital-one-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Capital One Domain Security
  slug: capital-one-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Capital One Vulnerability Disclosure
  slug: capital-one-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: capital-one
tags:
- Auto Finance
- Authorization
- Banking
- Credit Cards
- Credit Offers
- Dev Exchange
- Financial Services
- FDX
- Open Banking
- OAuth
- Payments
- Rewards
- United States
- Fortune 500
- Consumer Banking
- Authentication
website: https://www.capitalone.com/
---
