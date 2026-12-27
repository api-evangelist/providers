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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.kriya.co/payments/
  baseurl_source: declared
  description: The Buyers API from Kriya — 6 operation(s) for buyers.
  name: Kriya Buyers API
  slug: kriya-buyers-api
- baseURL: https://api.kriya.co/payments/
  baseurl_source: declared
  description: The Onboarding API API from Kriya — 2 operation(s) for onboarding api.
  name: Kriya Onboarding API
  slug: kriya-onboarding-api-api
- baseURL: https://api.kriya.co/payments/
  baseurl_source: declared
  description: The OnboardingJourney API from Kriya — 1 operation(s) for onboardingjourney.
  name: Kriya OnboardingJourney API
  slug: kriya-onboardingjourney-api
- baseURL: https://api.kriya.co/payments/
  baseurl_source: declared
  description: The Orders API from Kriya — 7 operation(s) for orders.
  name: Kriya Orders API
  slug: kriya-orders-api
- baseURL: https://api.kriya.co/payments/
  baseurl_source: declared
  description: The Payments API from Kriya — 3 operation(s) for payments.
  name: Kriya Payments API
  slug: kriya-payments-api
- baseURL: https://api.kriya.co/payments/
  baseurl_source: declared
  description: The Scenario API from Kriya — 1 operation(s) for scenario.
  name: Kriya Scenario API
  slug: kriya-scenario-api
artifact_total: 20
asyncapis:
- description: ''
  name: Kriya Payments Webhooks
  slug: kriya-payments-webhooks
collections:
- collection_type: open
  name: Kriya Onboarding Buyers API
  slug: open-kriya-buyers-api
- collection_type: open
  name: Kriya Onboarding Buyers Onboarding API API
  slug: open-kriya-onboarding-api-api
- collection_type: open
  name: Kriya Onboarding Buyers OnboardingJourney API
  slug: open-kriya-onboardingjourney-api
- collection_type: open
  name: Kriya Onboarding Buyers Orders API
  slug: open-kriya-orders-api
- collection_type: open
  name: Kriya Onboarding Buyers Payments API
  slug: open-kriya-payments-api
- collection_type: open
  name: Kriya Onboarding Buyers Scenario API
  slug: open-kriya-scenario-api
common:
- group: other
  href: https://artifacts.apis.io/kriya/overlays/kriya-onboarding-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kriya-onboarding-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.kriya.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kriya.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kriya.co/payments
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kriya.co/payments#section/API-Endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kriya.co/payments#section/Integration-Scenarios
- group: operate
  title: ''
  type: Support
  url: https://www.kriya.co/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.kriya.co/blog
- group: start
  title: ''
  type: Login
  url: https://merchant.kriya.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kriya.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kriya.co/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.kriya.co/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/kriya/authentication/kriya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kriya-authentication.yml
- group: design
  href: https://artifacts.apis.io/kriya/conventions/kriya-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kriya-conventions.yml
- group: design
  href: https://artifacts.apis.io/kriya/errors/kriya-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kriya-problem-types.yml
- group: build
  href: https://artifacts.apis.io/kriya/errors/kriya-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/kriya-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/kriya/lifecycle/kriya-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kriya-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kriya/conformance/kriya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kriya-conformance.yml
- group: design
  href: https://artifacts.apis.io/kriya/asyncapi/kriya-payments-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kriya-payments-webhooks.yml
- group: start
  href: https://artifacts.apis.io/kriya/sandbox/kriya-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kriya-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kriya/data-model/kriya-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kriya-data-model.yml
- group: design
  href: https://artifacts.apis.io/kriya/components/kriya-components.yml
  title: ''
  type: Components
  url: components/kriya-components.yml
- group: agent
  href: https://artifacts.apis.io/kriya/mcp/kriya-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kriya-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kriya/llms/kriya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kriya-llms.txt
- group: agent
  href: https://artifacts.apis.io/kriya/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/kriya/security/kriya-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kriya-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kriya/security/kriya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kriya-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kriya/terms/kriya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kriya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kriya/privacy/kriya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kriya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kriya/eligibility/kriya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kriya-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kriya/data-license/kriya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kriya-data-license.yml
created: '2026-07-17'
description: Kriya (Kriya Finance Limited, London) is a UK B2B embedded-finance and working-capital provider that lets merchants offer trade credit to their business buyers. Its products span Embedded PayLater (B2B buy-now-pay-later terms at checkout), Invoice Finance, working capital loans, buyer authentication, offline payments and a Kriya-on-Stripe integration. Kriya publishes two partner-facing REST APIs — the Payments API for buyer registration, risk decisioning, order lifecycle and payment deductions, and the Onboarding API for automating company and KYC checks — alongside a hosted Payments Journey and Onboarding Journey web flow, HMAC-signed webhooks, a dedicated test environment with scenario simulators, and e-commerce plugins for BigCommerce, Magento, nopCommerce, PrestaShop and Salesforce. Kriya was acquired by Allica Bank in October 2025.
image: https://cdn.kriya.co/images/KriyaPaymentsAPI-API-Integration-Sequence-Flow.png
layout: provider
modified: '2026-09-16'
name: Kriya
nav: Providers
network: true
overview: 'Kriya publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Buyers API, Onboarding API, OnboardingJourney API, and 3 more. Tagged areas include Company, Fintech, Payments, Embedded Finance, and Buy Now Pay Later.


  The Kriya catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kriya''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 24 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Kriya API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 7
    warn: 8
  slug: kriya-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 37.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.21
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 49.8
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 41.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/kriya/kriya-2026-07-25T224301.png
security:
- kind: authentication
  name: Kriya Authentication
  slug: kriya-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Kriya Domain Security
  slug: kriya-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kriya Vulnerability Disclosure
  slug: kriya-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: Take payment through the Kriya hosted Payments Journey
  slug: kriya-hosted-payments-journey
  url: https://artifacts.apis.io/kriya/skills/kriya-hosted-payments-journey.md
- name: Onboard a Kriya buyer and place a B2B PayLater order
  slug: kriya-onboard-buyer-and-place-order
  url: https://artifacts.apis.io/kriya/skills/kriya-onboard-buyer-and-place-order.md
- name: Run Kriya onboarding and KYC checks on a buyer company
  slug: kriya-run-onboarding-checks
  url: https://artifacts.apis.io/kriya/skills/kriya-run-onboarding-checks.md
slug: kriya
tags:
- Company
- Fintech
- Payments
- Embedded Finance
- Buy Now Pay Later
- B2B Payments
- Invoice Finance
- Lending
- Working Capital
- Onboarding
- KYC
- United Kingdom
website: https://www.kriya.co
---
