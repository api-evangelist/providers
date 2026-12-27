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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Citcon''s UPI is a REST/JSON payments API for accepting 100+ global payment methods. It uses Bearer access-token authentication and exposes charge, charge-confirm, capture, refund, cancel, transaction '
  name: Citcon Universal Payment Interface (UPI) API
  slug: citcon-universal-payment-interface-upi-api
artifact_total: 5
asyncapis:
- description: ''
  name: Citcon Upi Webhooks
  slug: citcon-upi-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/citcon/security/citcon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citcon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citcon.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.citcon.com/dev/overview
- group: docs
  title: ''
  type: Documentation
  url: https://www.citcon.com/dev/universal-payment-interface-upi---api
- group: docs
  title: ''
  type: APIReference
  url: https://www.citcon.com/dev/universal-payment-interface-upi---api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.citcon.com/dev/overview
- group: company
  title: ''
  type: Blog
  url: https://www.citcon.com/resources/blogs-press-releases
- group: operate
  title: ''
  type: Support
  url: https://www.citcon.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.citcon.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.citcon.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.citcon.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/citcon
- group: operate
  title: ''
  type: StatusPage
  url: https://status.citconpay.com
- group: auth
  title: ''
  type: Compliance
  url: https://www.citcon.com/resources/compliance
- group: auth
  href: https://artifacts.apis.io/citcon/authentication/citcon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citcon-authentication.yml
- group: design
  href: https://artifacts.apis.io/citcon/conventions/citcon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/citcon-conventions.yml
- group: design
  href: https://artifacts.apis.io/citcon/conventions/citcon-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/citcon-conventions.yml
- group: design
  href: https://artifacts.apis.io/citcon/errors/citcon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/citcon-problem-types.yml
- group: start
  href: https://artifacts.apis.io/citcon/sandbox/citcon-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/citcon-sandbox.yml
- group: design
  href: https://artifacts.apis.io/citcon/lifecycle/citcon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/citcon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/citcon/conformance/citcon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citcon-conformance.yml
- group: build
  href: https://artifacts.apis.io/citcon/packages/citcon-packages.yml
  title: ''
  type: Packages
  url: packages/citcon-packages.yml
- group: build
  href: https://artifacts.apis.io/citcon/packages/citcon-packages.yml
  title: ''
  type: SDKs
  url: packages/citcon-packages.yml
- group: agent
  href: https://artifacts.apis.io/citcon/mcp/citcon-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/citcon-mcp.yml
- group: design
  href: https://artifacts.apis.io/citcon/asyncapi/citcon-upi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/citcon-upi-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/citcon/llms/citcon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citcon-llms.txt
- group: agent
  href: https://artifacts.apis.io/citcon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/citcon/compliance/citcon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/citcon-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/citcon/terms/citcon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citcon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citcon/privacy/citcon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citcon-privacy-policy.yml
created: '2026-07-17'
description: Citcon is a global payment processing platform, founded in 2015 and headquartered in San Jose, California, that unifies 100+ local and global payment methods behind a single Universal Payment Interface (UPI) API. Merchants use Citcon to accept digital wallets (Alipay, WeChat Pay, PayPal, Venmo, CashApp, China UnionPay, Kakao Pay, NaverPay, Line Pay, PayPay and more), cards, and Buy Now Pay Later, plus global payouts, pay-by-link, surcharging, dual pricing, and in-store/POS acceptance across 50+ countries and 10+ settlement currencies. The UPI API is a REST/JSON payments API using Bearer access-token authentication with charge, capture, refund, cancel, vault (tokenization), inquiry, and consult operations, IPN webhooks, and a sandbox environment. Citcon is backed by Norwest Venture Partners and Sierra Ventures.
image: https://cdn.prod.website-files.com/6828b564a444ee6676dd6111/6828b564a444ee6676dd611d_citcon-logo.svg
layout: provider
modified: '2026-07-18'
name: Citcon
nav: Providers
network: true
overview: 'Citcon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Cross-Border Payments, Digital Wallet, and Payment Gateway.


  The Citcon catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Citcon''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 23 more developer resources.'
random_paper: 0
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 19.5
      score: 28.1
      weight: 0.15
    base: 46.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 47.6
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/citcon/citcon-2026-07-25T205439.png
security:
- kind: authentication
  name: Citcon Authentication
  slug: citcon-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Citcon Domain Security
  slug: citcon-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: Charge and capture a payment with Citcon UPI
  slug: citcon-charge-and-capture
  url: https://artifacts.apis.io/citcon/skills/citcon-charge-and-capture.md
slug: citcon
tags:
- Company
- Payments
- Cross-Border Payments
- Digital Wallet
- Payment Gateway
- Buy Now Pay Later
- Global Payouts
- Fintech
website: https://citcon.com
---
