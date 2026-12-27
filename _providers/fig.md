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
  type: Website
  url: https://figloans.com/
- group: company
  title: ''
  type: Blog
  url: https://www.figloans.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.figloans.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.figloans.com/rates
- group: start
  title: ''
  type: SignUp
  url: https://www.figloans.com/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.figloans.com/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.figloans.com/privacy
- group: auth
  href: https://artifacts.apis.io/fig/security/fig-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fig-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fig/terms/fig-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fig-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fig/privacy/fig-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fig-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fig/eligibility/fig-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fig-eligibility.yml
created: '2026-07-17'
description: Fig (Fig Loans) is a socially conscious, CDFI-certified fintech lender founded in 2015 and based in Texas that offers small-dollar installment loans as a responsible alternative to payday loans, along with credit-builder loans that help underserved borrowers establish and improve their credit. Loans typically range from a few hundred dollars over four-to-six-month terms, and Fig reports repayment to the three major consumer credit bureaus so on-time payments build credit history. Fig operates across a growing set of U.S. states including Texas, Missouri, Ohio, Utah, Florida, Illinois, and California, and partners with CDFIs and nonprofits on community-lending programs. Backed by General Catalyst and Techstars, Fig is profiled in the API Evangelist network as a company; it is a consumer-facing lender and does not publish a public developer API.
image: https://www.figloans.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Fig
nav: Providers
network: true
overview: 'Fig is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lending, Fintech, Personal Loans, and Credit Builder.


  Fig''s developer surface includes engineering blog, support, pricing, signup flow, and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.67
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fig/fig-2026-07-25T214435.png
security:
- kind: domain-security
  name: Fig Domain Security
  slug: fig-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fig
tags:
- Company
- Lending
- Fintech
- Personal Loans
- Credit Builder
- Consumer Finance
- Financial Services
- CDFI
website: https://figloans.com/
---
