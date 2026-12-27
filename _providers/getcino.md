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
  href: https://artifacts.apis.io/getcino/security/getcino-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcino-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getcino.com/
- group: company
  title: ''
  type: Blog
  url: https://www.getcino.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.getcino.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getcino.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getcino.com/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://app-getcino-com.smart.link/lnqpxurgo
- group: commercial
  href: https://artifacts.apis.io/getcino/terms/getcino-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getcino-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getcino/privacy/getcino-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getcino-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getcino/eligibility/getcino-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getcino-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/getcino/data-license/getcino-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getcino-data-license.yml
created: '2026-07-17'
description: Cino (getcino.com) is a European consumer fintech that offers the first shared virtual card that splits and pays a group bill at the same time. Members connect their existing debit or credit cards, create a group with configurable split ratios, and each person is charged only their proportional share at the moment of payment with no pre-funding required. The shared card works online and in person for one-off or recurring expenses, integrates with Apple Pay and Google Pay, supports per-transaction and monthly spending limits, and positions itself as a replacement for bill-splitting tools like Splitwise, Tricount, PayPal, and Tikkie. Cino is available across 29 European countries and is a portfolio company of Balderton Capital. This is a consumer mobile app with no public developer API, SDK, or documentation surface at the time of enrichment.
image: https://cdn.prod.website-files.com/617af73c3023c65339a92fa0/672230b74a76482f597aeb10_OGP.jpg
layout: provider
modified: '2026-07-19'
name: Cino
nav: Providers
network: true
overview: 'Cino is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Bill Splitting, and Virtual Cards.


  Cino''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 25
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
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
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
screenshot: https://apis.io/screenshots/getcino/getcino-2026-07-25T215726.png
security:
- kind: domain-security
  name: Cino Domain Security
  slug: getcino-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: getcino
tags:
- Company
- Fintech
- Payments
- Bill Splitting
- Virtual Cards
- Personal Finance
- Consumer Finance
- Europe
website: https://www.getcino.com/
---
