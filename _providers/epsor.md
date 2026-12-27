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
  href: https://artifacts.apis.io/epsor/security/epsor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epsor-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/epsor/llms/epsor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epsor-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.epsor.fr/
- group: company
  title: ''
  type: About
  url: https://www.epsor.fr/a-propos
- group: company
  title: ''
  type: Blog
  url: https://www.epsor.fr/blog
- group: operate
  title: ''
  type: Support
  url: https://epsor.stonly.com/kb/fr/comprendre-lepargne-salariale-et-retraite-24137
- group: start
  title: ''
  type: Login
  url: https://www.epsor.fr/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.epsor.fr/cgu---app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epsor.fr/politique-de-confidentialite
- group: commercial
  href: https://artifacts.apis.io/epsor/terms/epsor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/epsor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/epsor/privacy/epsor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/epsor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/epsor/eligibility/epsor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/epsor-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/epsor/data-license/epsor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/epsor-data-license.yml
created: '2026-07-17'
description: 'Epsor is a French fintech, founded in 2017, that manages employee savings and retirement plans (épargne salariale et retraite) for companies and helps them turn that benefit into an HR lever. A certified B Corp and mission-driven company, Epsor ranks among the top 10 employee-savings and retirement providers in France and serves more than 2,500 corporate clients. It targets HR, Compensation & Benefits, and Finance teams at mid-size and large French firms, combining a pedagogical, personalized saver experience, an open-architecture fund range (40+ funds from 15+ asset managers, with a strong ESG/SRI focus), and year-round support to run and promote the plan. Epsor is neither an asset manager nor a bank: it is the single point of contact for companies and their employees, and delegates account-keeping to Société Générale Securities Services (SGSS). Products span PEE, PER Collectif (PERECO), PER Obligatoire, intéressement, participation, abondement, and employee share ownership.
  Epsor exposes no public developer API; this profile captures its public identity and security posture for the API Evangelist network.'
image: https://cdn.prod.website-files.com/61a09ead743800be40bdf911/67e52901bbc5b0b46a27a334_home_opengraph_1200.png
layout: provider
modified: '2026-07-19'
name: Epsor
nav: Providers
network: true
overview: 'Epsor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Employee Savings, and Retirement.


  Epsor''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.81
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/epsor/epsor-2026-07-25T213527.png
security:
- kind: domain-security
  name: Epsor Domain Security
  slug: epsor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: epsor
tags:
- Company
- Financial Services
- Fintech
- Employee Savings
- Retirement
- Épargne Salariale
- Human Resources
- Compensation and Benefits
- ESG
- France
website: https://www.epsor.fr/
---
