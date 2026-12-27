---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    error_semantics: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The eWAY Rapid API is a versioned HTTP payments API (v47) for processing card transactions. It exposes transaction creation (Direct Connection), AccessCode-based flows (Transparent Redirect / Responsi
  name: eWAY Rapid API
  slug: eway-rapid-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/eway/plans/eway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eway-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/eway/security/eway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eway.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://eway.io/api-v3/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eway.com.au/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://eway.io/api-v3/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eWAYPayment
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eway.com.au/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eway.com.au/plans-pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.eway.com.au/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.eway.com.au/support/
- group: start
  title: ''
  type: SignUp
  url: https://www.eway.com.au/sign-up/
- group: start
  title: ''
  type: Login
  url: https://au.myeway.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eway.com.au/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eway.com.au/legals/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.eway.com.au/security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.eway.com.au/advanced-cybersecurity/pci-dss/
- group: build
  href: https://artifacts.apis.io/eway/packages/eway-packages.yml
  title: ''
  type: Packages
  url: packages/eway-packages.yml
- group: build
  href: https://artifacts.apis.io/eway/packages/eway-packages.yml
  title: ''
  type: SDKs
  url: packages/eway-packages.yml
- group: auth
  href: https://artifacts.apis.io/eway/authentication/eway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eway-authentication.yml
- group: design
  href: https://artifacts.apis.io/eway/conventions/eway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eway-conventions.yml
- group: design
  href: https://artifacts.apis.io/eway/lifecycle/eway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eway-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/eway/changelog/eway-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eway-changelog.yml
- group: start
  href: https://artifacts.apis.io/eway/sandbox/eway-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/eway-sandbox.yml
- group: design
  href: https://artifacts.apis.io/eway/errors/eway-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/eway-error-codes.yml
- group: build
  href: https://artifacts.apis.io/eway/errors/eway-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/eway-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/eway/conformance/eway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eway-conformance.yml
- group: design
  href: https://artifacts.apis.io/eway/components/eway-components.yml
  title: ''
  type: Components
  url: components/eway-components.yml
- group: design
  href: https://artifacts.apis.io/eway/data-model/eway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eway-data-model.yml
- group: agent
  href: https://artifacts.apis.io/eway/well-known/eway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eway-well-known.yml
- group: agent
  href: https://artifacts.apis.io/eway/llms/eway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eway-llms.txt
- group: other
  href: https://artifacts.apis.io/eway/privacy/eway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eway-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eway/compliance/eway-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eway-compliance.yml
created: '2026-07-24'
description: eWAY (Eway) is an Australian online payment gateway founded in Sydney in 1998 and now part of Global Payments Oceania, providing card-not-present payment acceptance for e-commerce merchants across Australia, New Zealand, and Asia. Its flagship developer surface is the Rapid API, a versioned HTTP payments API (currently version 47) that processes purchases, pre-authorisations, MOTO and recurring transactions, and tokenised (stored-card) payments, offered through seven integration methods ranging from server-to-server Direct Connection to PCI-scope-reducing Transparent Redirect, Secure Fields, and the Responsive Shared Page. Merchants authenticate with an API key and password over HTTP Basic auth, and eWAY publishes open-source MIT-licensed SDKs for PHP, Java, .NET, Node.js, Ruby, Android, and iOS plus a free sandbox. The Rapid API is genuinely API-first and well documented, but eWAY does not publish a downloadable OpenAPI/Swagger definition, and no public OAuth, webhooks catalog,
  or AsyncAPI event stream is documented.
finops:
- has_sources: true
  method: derived
  name: eWAY Finops
  primary_unit: program
  service_category: ''
  slug: eway-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: eWAY
nav: Providers
network: true
overview: 'eWAY is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Australia, Payment Gateway, Payment Processing, and Card Payments.


  eWAY''s developer surface includes documentation, API reference, pricing, engineering blog, support, signup flow, authentication, and 26 more developer resources.'
plans:
- name: eWAY Plans Pricing
  plan_count: 3
  slug: eway-plans-pricing
- name: eWAY Price Estimates
  plan_count: 0
  slug: eway-price-estimates
random_paper: 38
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 19.5
      score: 39.3
      weight: 0.15
    base: 43.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.27
  coverage:
    artifact_dirs: 26
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 46.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eway/eway-2026-07-25T213830.png
security:
- kind: authentication
  name: eWAY Authentication
  slug: eway-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: eWAY Domain Security
  slug: eway-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: eway
tags:
- Payments
- Australia
- Payment Gateway
- Payment Processing
- Card Payments
- Tokenization
- E-Commerce
- Recurring Payments
- Subscription
website: https://www.eway.com.au/
---
