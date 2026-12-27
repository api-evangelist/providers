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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.jify.co/feed/
- group: auth
  href: https://artifacts.apis.io/jify/security/jify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jify.co/
- group: operate
  title: ''
  type: Support
  url: https://www.jify.co/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.jify.co/faqs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jify.co/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jify.co/privacy-policy/
- group: design
  href: https://artifacts.apis.io/jify/conformance/jify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jify-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.jify.co/
created: '2026-07-17'
description: 'Jify is an India-based financial wellness platform (part of the Moneyview group) that partners with employers to give employees earned wage access: its On-Demand Salary lets workers draw already-earned pay before payday. Beyond earned wage access it offers salary advances, a rewards and discount marketplace, micro-savings, digital gold investing, credit-score tracking, smart tax tools, and a money manager for budgeting and expense tracking, delivered through Android and iOS apps. Jify is a consumer / B2B2C fintech app and does not currently publish a public developer API; this profile tracks its identity, domain-security posture, and published compliance claims (ISO 27001, CISA-certified, independently tested by Appknox).'
image: https://www.jify.co/wp-content/uploads/2025/01/Colour-Logo-MV.svg
layout: provider
modified: '2026-10-06'
name: Jify
nav: Providers
network: true
overview: 'Jify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, Earned Wage Access, and Financial Wellness.


  Jify''s developer surface includes support and 8 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 19.5
      score: 16.3
      weight: 0.15
    base: 12.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.14
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jify/jify-2026-07-25T223150.png
security:
- kind: domain-security
  name: Jify Domain Security
  slug: jify-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jify
tags:
- Company
- Payments
- Fintech
- Earned Wage Access
- Financial Wellness
- Salary Advance
- Personal Finance
- Employee Benefits
- India
website: https://www.jify.co/
---
