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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://rabbet.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rabbet.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://help.rabbet.com/en/
- group: operate
  title: ''
  type: Support
  url: https://help.rabbet.com/en/
- group: company
  title: ''
  type: Blog
  url: https://rabbet.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://rabbet.com/developers/pricing
- group: start
  title: ''
  type: Login
  url: https://lift.rabbet.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rabbet.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rabbet.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://rabbet.com/lenders/api-integration
- group: operate
  title: ''
  type: StatusPage
  url: https://rabbet.statuspage.io/
- group: design
  href: https://artifacts.apis.io/rabbet/lifecycle/rabbet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rabbet-lifecycle.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.rabbet.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.rabbet.com/
- group: auth
  href: https://artifacts.apis.io/rabbet/security/rabbet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rabbet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rabbet/terms/rabbet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rabbet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rabbet/privacy/rabbet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rabbet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rabbet/eligibility/rabbet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rabbet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rabbet/ai-preferences/rabbet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rabbet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rabbet/data-license/rabbet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rabbet-data-license.yml
created: '2026-07-17'
description: 'Rabbet (Renovate Simply, Inc.) is an Austin-based construction finance software company backed by QED Investors. It provides two products: a platform for real estate developers to manage construction budgets, draw packaging, and project documents, and a platform for construction lenders to standardize borrower submissions and manage construction loans with compliance controls. Rabbet operates a Public API (tracked on its status page) exposed through custom-scoped enterprise integrations that sync loan, funding, and project data with core banking systems (Fiserv, Finastra, FIS, Jack Henry), loan origination systems (nCino, MeridianLink, Encompass), and BI/data-warehouse tools (Power BI, Tableau, Looker, Amazon). API access is arranged through a scoping engagement rather than a self-service developer portal.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rabbet.png
layout: provider
modified: '2026-07-20'
name: Rabbet
nav: Providers
network: true
overview: 'Rabbet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Construction Finance, Construction Lending, and Real Estate.


  Rabbet''s developer surface includes documentation, support, engineering blog, pricing, and 16 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 19.5
      score: 14.1
      weight: 0.15
    base: 22.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rabbet/rabbet-2026-09-02T152738.png
security:
- kind: domain-security
  name: Rabbet Domain Security
  slug: rabbet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Rabbet Trust Center
  slug: rabbet-trust-center
  summary_line: SOC 2
slug: rabbet
tags:
- Company
- Fintech
- Construction Finance
- Construction Lending
- Real Estate
- Draw Management
- Loan Origination
- Payments
website: https://rabbet.com
---
