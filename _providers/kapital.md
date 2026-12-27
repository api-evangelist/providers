---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/kapital/security/kapital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kapital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kapital.com/
- group: company
  title: ''
  type: Blog
  url: https://kapital.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://kapital.com/recursos/costos-y-comisiones
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kapital.com/recursos/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kapital.com/recursos/aviso-de-privacidad
- group: start
  title: ''
  type: SignUp
  url: https://onboarding.kapital.com/registro-inicial
- group: start
  title: ''
  type: Login
  url: https://app.kapital.com/
- group: operate
  title: ''
  type: Support
  url: https://kapital.com/recursos/aclaraciones
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KapitalMx
- group: agent
  href: https://artifacts.apis.io/kapital/llms/kapital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kapital-llms.txt
- group: design
  href: https://artifacts.apis.io/kapital/conformance/kapital-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kapital-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kapital/conformance/kapital-conformance.yml
  title: ''
  type: Compliance
  url: conformance/kapital-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/kapital/plans/kapital-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kapital-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kapital/rate-limits/kapital-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kapital-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kapital/terms/kapital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kapital-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kapital/privacy/kapital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kapital-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kapital/eligibility/kapital-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kapital-eligibility.yml
coverage:
  checked: '2026-08-23'
  detail: Kapital Bank ships regulated banking only as an end-user product - its whole 58-URL sitemap contains no developer, API, integration or documentation page, robots.txt disallows /api/*, and the only two API hosts that resolve are private app backends (api.kapital.com answers "404 page not found" on every path behind Imperva, and api.kapital.mx is an AWS ALB catch-all returning the same 50-byte {"code":200,"message":"Exito","response":false} for every path including a nonexistent control path).
  evidence:
  - status: 200
    url: https://kapital.com/sitemaps/sitemap-pages.xml
  - status: 200
    url: https://kapital.com/robots.txt
  - status: 404
    url: https://api.kapital.com/openapi.json
  - status: 200
    url: https://api.kapital.mx/.well-known/this-path-does-not-exist-ae-probe
  - status: 0
    url: https://developers.kapital.com/
  - status: 200
    url: https://kapital.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: Kapital (KPTL MEXICO BANK, S.A., Institucion de Banca Multiple, Kapital Mexico Grupo Financiero) is a licensed Mexican bank and AI-native financial platform for SMEs and corporates, founded in 2019 and headquartered in Mexico City. Its ecosystem combines business and personal deposit accounts, corporate cards, SPEI and SPID transfers, FX cash/transfers/cheques and derivatives (forwards, interest rates), working-capital and revolving credit (Credito Empresarial, Credito PyME, Credito FLEX), factoring, and fixed-income investments (Pagare, CEDES) with Kapital IA, a native artificial-intelligence layer that reconciles cash flow, projects sales, validates supplier pricing and flags anomalous costs. It is supervised by the CNBV and Banco de Mexico, with deposits protected by IPAB, and it also operates in Colombia as Kapital Colombia. Kapital publishes no public developer portal, OpenAPI, SDK or webhook surface; the banking surface is delivered through its own web and mobile applications.
image: https://images.ctfassets.net/vr3zuj968faf/4ukUDPhZ4HcU709aDP2z4W/672ff99991179687f553c2de8c41dbd4/Kapital__1_.webp
layout: provider
modified: '2026-08-23'
name: Kapital
nav: Providers
network: true
overview: 'Kapital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Financial Services, Fintech, Small and Medium Businesses, and Payments.


  Kapital''s developer surface includes engineering blog, pricing, signup flow, support, and 14 more developer resources.'
plans:
- name: Kapital Plans Pricing
  plan_count: 0
  slug: kapital-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Kapital Rate Limits
  slug: kapital-rate-limits
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.88
      facet: regulatory
      mean: 20.4
      score: 14.5
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.38
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 17.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kapital/kapital-2026-10-11T190411.png
security:
- kind: domain-security
  name: Kapital Domain Security
  slug: kapital-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kapital
tags:
- Banking
- Financial Services
- Fintech
- Small and Medium Businesses
- Payments
- Foreign Exchange
- Lending
- Treasury
- Artificial Intelligence
- Mexico
- Latin America
website: https://kapital.com/
---
