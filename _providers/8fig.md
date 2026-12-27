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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/8fig/security/8fig-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/8fig-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.8fig.co/
- group: company
  title: ''
  type: About
  url: https://www.8fig.co/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.8fig.co/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.8fig.co/general-questions
- group: start
  title: ''
  type: SignUp
  url: https://app.8fig.co/login
- group: start
  title: ''
  type: Login
  url: https://app.8fig.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.8fig.co/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.8fig.co/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/8fig/terms/8fig-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/8fig-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/8fig/privacy/8fig-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/8fig-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/8fig/eligibility/8fig-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/8fig-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/8fig/ai-preferences/8fig-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/8fig-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/8fig/data-license/8fig-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/8fig-data-license.yml
created: '2026-07-17'
description: 8fig is an eCommerce growth platform and direct lender that provides continuous, revenue-based funding and cash-flow planning technology to online sellers on Amazon, Shopify, and other marketplaces. Founded in 2020 and headquartered in Miami, Florida (with R&D in Tel Aviv), 8fig offers funding of up to $10 million through its Growth Plan product, using proprietary AI-driven cash-flow modeling to align capital disbursements to a seller's supply-chain costs. 8fig also exposes an integration/partnership program that lets platforms embed its funding tools, though it does not publish a public developer portal or API reference.
image: https://www.8fig.co/favicon.ico
layout: provider
modified: '2026-07-17'
name: 8fig
nav: Providers
network: true
overview: '8fig is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Fintech, Financing, and Lending.


  8fig''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/8fig/8fig-2026-07-25T181245.png
security:
- kind: domain-security
  name: 8fig Domain Security
  slug: 8fig-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 8fig
tags:
- Company
- E-Commerce
- Fintech
- Financing
- Lending
- Growth Capital
- Working Capital
- Embedded Finance
website: https://www.8fig.co/
---
