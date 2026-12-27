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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/beam/security/beam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trybeam.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trybeam.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.trybeam.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trybeam.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trybeam.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.trybeam.com/resources
- group: operate
  title: ''
  type: HelpCenter
  url: https://faq.trybeam.com/
- group: commercial
  href: https://artifacts.apis.io/beam/terms/beam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beam/privacy/beam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beam/eligibility/beam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beam-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beam/ai-preferences/beam-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beam-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beam/data-license/beam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beam-data-license.yml
created: '2026-07-17'
description: Beam is a construction financial management platform for residential and commercial contractors, headquartered in San Francisco. Its cloud software unifies estimating and proposals, progress invoicing with online payment collection, job costing and real-time profitability, expense management via the Beam Card, bill-pay automation, lien-waiver and compliance tracking, project management (daily logs, scheduling, change orders), and a cash-management account that earns cash back. Beam integrates with QuickBooks Online, CompanyCam, RenoFi and XactRemodel, and relies on vetted partners including Stripe, Footprint and CapitalOS for payments and KYC/KYB. Beam does not currently publish a public developer API, documentation surface, or SDKs; this profile captures its identity and security posture.
image: https://cdn.prod.website-files.com/64ae8206e4312cd55025a802/6664e4d0b1faf5a471102480_og_image.png
layout: provider
modified: '2026-07-18'
name: Beam
nav: Providers
network: true
overview: 'Beam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Construction, Fintech, and Invoicing.


  Beam''s developer surface includes pricing, signup flow, engineering blog, and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beam/beam-2026-07-25T202532.png
security:
- kind: domain-security
  name: Beam Domain Security
  slug: beam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beam
tags:
- Company
- Payments
- Construction
- Fintech
- Invoicing
- Job Costing
- Expense Management
- Contractors
- Cash Management
- Software-as-a-Service
website: https://www.trybeam.com/
---
