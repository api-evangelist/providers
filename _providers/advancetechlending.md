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
- group: operate
  href: https://artifacts.apis.io/advancetechlending/rate-limits/advancetechlending-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/advancetechlending-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/advancetechlending/plans/advancetechlending-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/advancetechlending-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/advancetechlending/llms/advancetechlending-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advancetechlending-llms.txt
- group: design
  href: https://artifacts.apis.io/advancetechlending/conformance/advancetechlending-conformance.yml
  title: ''
  type: Conformance
  url: conformance/advancetechlending-conformance.yml
- group: auth
  href: https://artifacts.apis.io/advancetechlending/security/advancetechlending-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advancetechlending-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://advance.ph/
- group: company
  title: ''
  type: About
  url: https://advance.ph/about
- group: operate
  title: ''
  type: Support
  url: https://advance.ph/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://advance.ph/faqs
- group: company
  title: ''
  type: Blog
  url: https://advance.ph/blog
- group: start
  title: ''
  type: SignUp
  url: https://advance.ph/sign-up
- group: start
  title: ''
  type: Login
  url: https://advance.ph/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://advance.ph/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://advance.ph/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/advancetechlending
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/advancetechlending
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/advance-tech-lending
- group: commercial
  href: https://artifacts.apis.io/advancetechlending/terms/advancetechlending-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/advancetechlending-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/advancetechlending/privacy/advancetechlending-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/advancetechlending-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/advancetechlending/ai-preferences/advancetechlending-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/advancetechlending-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/advancetechlending/data-license/advancetechlending-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/advancetechlending-data-license.yml
coverage:
  checked: '2026-09-09'
  detail: Advance Tech Lending publishes nothing developer-facing on its own hosts - advance.ph is a 15-page Webflow marketing site whose complete sitemap contains no /developers, /docs or /api path, api.advance.ph does not resolve in DNS, and partner.advance.ph redirects every path to /login?next=/ - so the only externally visible API for an Advance product is the third-party "Salary Loan by Advance Tech" partner listing inside UnionBank's api.ph marketplace, which itself answered 503 from its Akamai edge on every request during this pass.
  evidence:
  - status: 503
    url: https://api.ph/marketplace/partner-advance-lending/83/business/overview
  - status: 200
    url: https://advance.ph/sitemap.xml
  - status: 404
    url: https://advance.ph/openapi.json
  - status: 404
    url: https://advance.ph/.well-known/api-catalog
  - status: 200
    url: https://partner.advance.ph/
  - status: 404
    url: https://partner.advance.ph/openapi.json
  reason: marketplace-only
  state: gated
created: '2026-09-09'
description: 'Advance Tech Lending Inc. (operating as Advance, advance.ph) is a Philippine fintech lender founded in 2018 by Jaime de los Angeles and Addi Guevara and headquartered in Taguig, Metro Manila. It operates an on-demand salary access and working-capital platform for Southeast Asia: employees of enrolled employers can draw a Salary Advance of up to 50% of their monthly basic salary, and businesses can unlock cash through Direct Disbursement (invoice/receivables financing) and Payroll Disbursement (payroll funding during cash-flow gaps). The company is registered with the Philippine SEC (Company Reg. No. CS201819635) and holds Certificate of Authority No. 2765 as a lending company, and has raised roughly USD 16-17M in pre-Series A funding from investors including Accion Venture Lab, Lendable, Next Billion Ventures and Do Ventures. As of this profile Advance publishes no first-party developer program, API reference or machine-readable API contract: advance.ph is a 15-page marketing
  site with no developer path, partner.advance.ph redirects every path to a login, and the only externally visible API listing for its salary-loan product sits inside UnionBank''s api.ph partner marketplace.'
image: https://cdn.prod.website-files.com/65f7b73881129a65c906fbaa/6603cdd2a7f553cc07e761db_Logo%20Blue.png
layout: provider
modified: '2026-09-09'
name: Advance Tech Lending
nav: Providers
network: true
overview: 'Advance Tech Lending is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Fintech, Lending, Salary Advance, and Earned Wage Access.


  Advance Tech Lending''s developer surface includes support, engineering blog, signup flow, and 18 more developer resources.'
plans:
- name: Advance Tech Lending Plans Pricing
  plan_count: 0
  slug: advancetechlending-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Advance Tech Lending Rate Limits
  slug: advancetechlending-rate-limits
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.86
      facet: regulatory
      mean: 18.8
      score: 13.1
      weight: 0.15
    base: 16.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.63
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 15.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/advancetechlending/advancetechlending-2026-10-11T092854.png
security:
- kind: domain-security
  name: Advance Tech Lending Domain Security
  slug: advancetechlending-domain-security
  summary_line: TLSv1.3 · DMARC
slug: advancetechlending
tags:
- Financial Services
- Fintech
- Lending
- Salary Advance
- Earned Wage Access
- Invoice Financing
- Payroll
- Employee Benefits
- Philippines
- Southeast Asia
- Company
website: https://advance.ph/
---
