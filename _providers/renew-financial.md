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
  href: https://artifacts.apis.io/renew-financial/security/renew-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renew-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://renewfinancial.com/
- group: company
  title: ''
  type: About
  url: https://renewfinancial.com/about
- group: company
  title: ''
  type: Blog
  url: https://renewfinancial.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://renewfinancial.com/service-and-support-pace-financing-customers
- group: operate
  title: ''
  type: HelpCenter
  url: https://renewfinancial.com/resources/pace-faqs
- group: start
  title: ''
  type: SignUp
  url: https://applycontractors.renewfinancial.com
- group: start
  title: ''
  type: Login
  url: https://contractors.renewfinancial.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://renewfinancial.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://renewfinancial.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/renewfinancial
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/renewable-funding-llc
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/renewfinancial
- group: company
  title: ''
  type: Careers
  url: https://renewfinancial.com/careers
- group: other
  title: ''
  type: Licensing
  url: https://renewfinancial.com/lending-licenses
- group: company
  title: ''
  type: Investors
  url: https://renewfinancial.com/about/investors
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/renew-financial_stock/
- group: agent
  href: https://artifacts.apis.io/renew-financial/llms/renew-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/renew-financial-llms.txt
- group: build
  href: https://artifacts.apis.io/renew-financial/packages/renew-financial-packages.yml
  title: ''
  type: Packages
  url: packages/renew-financial-packages.yml
- group: commercial
  href: https://artifacts.apis.io/renew-financial/plans/renew-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/renew-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/renew-financial/rate-limits/renew-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/renew-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/renew-financial/terms/renew-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/renew-financial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/renew-financial/privacy/renew-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/renew-financial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/renew-financial/eligibility/renew-financial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/renew-financial-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/renew-financial/ai-preferences/renew-financial-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/renew-financial-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/renew-financial/data-license/renew-financial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/renew-financial-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: api.renewfinancial.com is a live AWS API Gateway custom domain backing Renew Financial's contractor platform, but it answers every anonymous path with HTTP 403 {"message":"Forbidden"}, and the only door to it is the login form at contractors.renewfinancial.com — an SPA that returns a 200 HTML shell for every URL and exposes no spec, no docs and no developer sign-up.
  evidence:
  - status: 403
    url: https://api.renewfinancial.com/openapi.json
  - status: 403
    url: https://api.renewfinancial.com/
  - status: 200
    url: https://contractors.renewfinancial.com/login
  - status: 404
    url: https://renewfinancial.com/.well-known/api-catalog
  - status: 404
    url: https://renewfinancial.com/llms.txt
  reason: partner-login
  state: gated
created: '2026-08-26'
description: Renew Financial (Renew Financial Group LLC) is a specialty consumer finance company founded in 2008 and headquartered in Oakland, California that pioneered and administers Property Assessed Clean Energy (PACE) financing for residential energy efficiency, renewable energy, water efficiency and resiliency home improvements. It administers the CaliforniaFIRST program in California and RenewPACE in Florida, funding solar, HVAC, roofing, windows, landscaping, hurricane and seismic projects through a voluntary property tax assessment repaid over terms up to 30 years. The company is licensed by the California Department of Financial Protection and Innovation as a PACE Program Administrator (#60DBO-90653) and carries NMLS ID 1788120. Renew Financial runs a contractor technology platform and an online homeowner application, but publishes no public developer program, API documentation, SDK or machine-readable API contract.
image: https://renewfinancial.com/wp-content/uploads/2023/07/home-image-share.png
layout: provider
modified: '2026-08-26'
name: Renew Financial
nav: Providers
network: true
overview: 'Renew Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Lending, Consumer Finance, and PACE Financing.


  Renew Financial''s developer surface includes engineering blog, support, signup flow, and 23 more developer resources.'
plans:
- name: Renew Financial Plans Pricing
  plan_count: 0
  slug: renew-financial-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Renew Financial Rate Limits
  slug: renew-financial-rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.46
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/renew-financial/renew-financial-2026-10-11T192420.png
security:
- kind: domain-security
  name: Renew Financial Domain Security
  slug: renew-financial-domain-security
  summary_line: TLSv1.3 · DMARC
slug: renew-financial
tags:
- Company
- Financial Services
- Lending
- Consumer Finance
- PACE Financing
- Home Improvement
- Clean Energy
- Energy Efficiency
- Solar
- Real Estate
website: https://renewfinancial.com/
---
