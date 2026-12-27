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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/xepelin/security/xepelin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xepelin-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://xepelin.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/xepelin/security/xepelin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xepelin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xepelin.com
- group: company
  title: ''
  type: Blog
  url: https://xepelin.com/blog
- group: operate
  title: ''
  type: Support
  url: https://xepelin.cl/centro-de-ayuda
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xepelinapp
- group: start
  title: ''
  type: SignUp
  url: https://app.xepelin.com/register/
- group: start
  title: ''
  type: Login
  url: https://app.xepelin.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xepelin.cl/legal/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xepelin.cl/legal/politica-de-privacidad
- group: commercial
  title: ''
  type: Pricing
  url: https://xepelin.cl/legal/tasas-y-comisiones
- group: company
  title: ''
  type: Careers
  url: https://xepelin.com/trabaja-con-nosotros
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xepelinofficial/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCVvKrRx0AEMXsDHNuA_TAIA
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/xepelinoficial
- group: build
  href: https://artifacts.apis.io/xepelin/packages/xepelin-packages.yml
  title: ''
  type: Packages
  url: packages/xepelin-packages.yml
- group: agent
  href: https://artifacts.apis.io/xepelin/well-known/xepelin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xepelin-well-known.yml
- group: auth
  href: https://artifacts.apis.io/xepelin/well-known/xepelin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xepelin-security.txt
- group: agent
  href: https://artifacts.apis.io/xepelin/llms/xepelin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xepelin-llms.txt
- group: commercial
  href: https://artifacts.apis.io/xepelin/terms/xepelin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xepelin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xepelin/privacy/xepelin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xepelin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xepelin/eligibility/xepelin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xepelin-eligibility.yml
created: '2026-07-17'
description: Xepelin is a Chilean-founded fintech operating in Chile and Mexico that provides digital financial services for small and mid-sized businesses, including invoice factoring (adelanto de facturas), supplier payment financing (confirming), working capital credit lines, and collections and payments management, alongside XData, a financial-intelligence product for evaluating clients and suppliers. The company reports more than 60,000 business customers and over five billion USD financed in the last three years, with digital credit approval in under 24 hours. Xepelin does not currently publish a public developer API, developer portal, or API documentation.
image: https://xepelin.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Xepelin
nav: Providers
network: true
overview: 'Xepelin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Factoring, Invoice Financing, and Working Capital.


  Xepelin''s developer surface includes engineering blog, support, signup flow, pricing, YouTube channel, and 18 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 19.5
      score: 20.0
      weight: 0.15
    base: 16.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xepelin/xepelin-2026-09-02T171113.png
security:
- kind: domain-security
  name: Xepelin Domain Security
  slug: xepelin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Xepelin Vulnerability Disclosure
  slug: xepelin-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: xepelin
tags:
- Company
- Fintech
- Factoring
- Invoice Financing
- Working Capital
- Payments
- Lending
- Small Business
- Latin America
- Financial Intelligence
website: https://xepelin.com
---
