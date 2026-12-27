---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api-civ.djamo.com
  baseurl_source: declared
  description: REST API for businesses to collect payments, send single and mass transfers, check balance, manage sub-companies, and receive HMAC-signed webhooks.
  name: Djamo Business API
  slug: djamo-business-api
artifact_total: 9
asyncapis:
- description: Server-to-server webhook events emitted by the Djamo Business API for transaction lifecycle and charge status changes. Each delivery is signed with an HMAC-SHA256 signature (base64) in the `x-djamo-hm
  name: Djamo Business API Webhooks
  slug: djamo-webhooks-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/djamo/plans/djamo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/djamo-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/djamo/security/djamo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/djamo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.djamo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.djamo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.djamo.com/fr-ci/tarifs-business
- group: start
  title: ''
  type: SignUp
  url: https://go.djamo.com/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.djamo.com/fr-ci/conditions-generales-et-tarifaires
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.djamo.com/fr-ci/politique-de-confidentialite
- group: company
  title: ''
  type: Blog
  url: https://www.djamo.com/fr-ci/apprendre
- group: operate
  title: ''
  type: Support
  url: https://docs.djamo.com/contact.html
- group: other
  href: https://artifacts.apis.io/djamo/eligibility/djamo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/djamo-eligibility.yml
created: '2026-07-17'
description: Djamo is a mobile-first fintech serving Côte d'Ivoire and Sénégal, giving 1.5M+ users current and savings accounts with an IBAN, virtual and physical Visa cards, money transfers to Mobile Money and bank accounts, bill payments, short-term credit, and BRVM investment products. For businesses, Djamo exposes a REST Business API that lets companies collect payments ("Pay with Djamo"), send single and mass transfers to recipients by phone number, check their real-time balance, and manage marketplace sub-companies, secured with bearer tokens and HMAC-signed webhooks. Djamo is a Y Combinator alumnus backed by investors including Partech.
finops:
- has_sources: true
  method: derived
  name: Djamo Finops
  primary_unit: montant collecté
  service_category: ''
  slug: djamo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/djamo.png
layout: provider
modified: '2026-07-18'
name: Djamo
nav: Providers
network: true
overview: 'Djamo is listed with 1 API on the [APIs.io](https://apis.io/) network: Business API. Tagged areas include Company, Financial Services, Fintech, Payments, and Banking.


  The Djamo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Djamo''s developer surface includes pricing, signup flow, engineering blog, support, and 7 more developer resources.'
plans:
- name: Djamo Plans Pricing
  plan_count: 5
  slug: djamo-plans-pricing
- name: Djamo Price Estimates
  plan_count: 0
  slug: djamo-price-estimates
random_paper: 3
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    base: 47.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.92
  coverage:
    artifact_dirs: 22
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 4.5
    contract_quality: 47.9
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 46.9
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/djamo/djamo-2026-07-25T212138.png
security:
- kind: authentication
  name: Djamo Authentication
  slug: djamo-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Djamo Domain Security
  slug: djamo-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Collect a payment with Djamo
  slug: djamo-collect-payment
  url: https://artifacts.apis.io/djamo/skills/djamo-collect-payment.md
- name: Send money with Djamo
  slug: djamo-send-transfer
  url: https://artifacts.apis.io/djamo/skills/djamo-send-transfer.md
slug: djamo
tags:
- Company
- Financial Services
- Fintech
- Payments
- Banking
- Money Transfer
- Africa
- Côte d'Ivoire
- Sénégal
website: https://www.djamo.com/
---
