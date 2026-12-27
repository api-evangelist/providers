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
  href: https://artifacts.apis.io/sumeria/security/sumeria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sumeria-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sumeria.eu/
- group: company
  title: ''
  type: Blog
  url: https://sumeria.eu/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.sumeria.eu/
- group: commercial
  title: ''
  type: Pricing
  url: https://sumeria.eu/documents/tcs/fr/12032026/2-sumeria/2-3-sumeria-annexe-tarifs-et-limites-fr-240426.pdf
- group: start
  title: ''
  type: SignUp
  url: https://app.sumeria.eu/register
- group: start
  title: ''
  type: Login
  url: https://app.sumeria.eu/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.sumeria.eu/l/fr/article/rietq40bob-conditions-generales-de-sumeria-pour-les-nouveaux-clients
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sumeria.eu/fondamentaux/conditions-generales/politique-de-protection-des-donnees-personnelles-lydia-solutions/
- group: other
  href: https://artifacts.apis.io/sumeria/privacy/sumeria-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sumeria-privacy-policy.yml
created: '2026-07-17'
description: Sumeria is a French fintech and mobile-first banking service created by Lydia Solutions in 2024 as a consumer spinoff of the Lydia payment app. It offers free online banking accounts with automatic expense categorization, thematic sub-accounts for budgeting and savings, virtual and physical debit cards with no foreign-exchange fees, an interest-bearing balance, and an AI assistant named Sia for account management and financial guidance. Sumeria is a business-to-consumer banking product; it publishes no public developer API, developer portal, or API documentation at this time, so this API Evangelist profile captures its company identity and domain-security posture rather than an API surface.
image: https://sumeria.eu/wp-content/uploads/2025/11/website_img.png
layout: provider
modified: '2026-07-21'
name: Sumeria
nav: Providers
network: true
overview: 'Sumeria is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Banking, Fintech, and Neobank.


  Sumeria''s developer surface includes engineering blog, pricing, signup flow, and 7 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.41
  coverage:
    artifact_dirs: 7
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
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sumeria/sumeria-2026-09-02T161117.png
security:
- kind: domain-security
  name: Sumeria Domain Security
  slug: sumeria-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sumeria
tags:
- Company
- Payments
- Banking
- Fintech
- Neobank
- Mobile Banking
- Consumer Finance
- France
website: https://sumeria.eu/
---
