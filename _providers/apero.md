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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Apero's fully-featured REST API connecting healthcare and finance workflows for medical practices, with webhooks and CSV import. Developer documentation is gated behind an Apero account login.
  name: Apero Health API
  slug: apero-health-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/apero/security/apero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apero-domain-security.yml
- group: design
  href: https://artifacts.apis.io/apero/lifecycle/apero-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apero-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://aperostatus.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aperohealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aperohealth.com/
- group: design
  title: ''
  type: Webhooks
  url: https://docs.aperohealth.com/webhooks
- group: start
  title: ''
  type: SignUp
  url: https://app.aperohealth.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.aperohealth.com/login
- group: operate
  title: ''
  type: Support
  url: https://aperohealth.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aperohealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aperohealth.com/privacy
- group: company
  title: ''
  type: Website
  url: https://aperohealth.com/
- group: commercial
  href: https://artifacts.apis.io/apero/terms/apero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apero/privacy/apero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apero/eligibility/apero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apero-eligibility.yml
created: '2026-07-17'
description: Apero Health is a San Francisco-based, Y Combinator-backed healthcare technology company that provides an integrated practice-management and revenue-cycle-management (RCM) platform for medical practices. Its cloud software unifies scheduling, clinical visit notes, insurance eligibility verification and claims billing, patient billing and payments, e-prescriptions, and financial reporting, and claims to reduce billing time by up to 80% while helping practices scale operations. Apero exposes a fully-featured REST API, webhooks, and CSV import that connect healthcare and finance workflows, and integrates with payers (Aetna, Cigna, UnitedHealthcare, Blue Cross Blue Shield) and platforms including Stripe, QuickBooks Online, Google, and Snowflake.
image: https://cdn.prod.website-files.com/642de057e0489a5a784c3b68/642de057e0489a03594c3d2b_Frame%2039.svg
layout: provider
modified: '2026-07-17'
name: Apero
nav: Providers
network: true
overview: 'Apero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Saas, Healthcare, Health Tech, and Revenue Cycle Management.


  Apero''s developer surface includes documentation, signup flow, support, and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 15.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 3.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apero/apero-2026-07-25T200557.png
security:
- kind: domain-security
  name: Apero Domain Security
  slug: apero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apero
tags:
- Company
- Enterprise Saas
- Healthcare
- Health Tech
- Revenue Cycle Management
- Medical Billing
- Practice Management
- Insurance
- Payments
- Webhook
website: https://aperohealth.com/
---
