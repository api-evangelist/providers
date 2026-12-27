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
  href: https://artifacts.apis.io/erie-insurance/security/erie-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/erie-insurance-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/erie-insurance-group
- group: company
  title: Erie Insurance
  type: Website
  url: https://www.erieinsurance.com
- group: company
  title: About Us - Erie Insurance
  type: About
  url: https://www.erieinsurance.com/about-us
- group: company
  title: Careers - Erie Insurance
  type: Careers
  url: https://www.erieinsurance.com/careers
- group: operate
  title: ERIE Support Center
  type: Support
  url: https://www.erieinsurance.com/support-center
- group: company
  title: Erie Insurance Blog
  type: Blog
  url: https://www.erieinsurance.com/blog
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://www.erieinsurance.com/terms-of-use
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.erieinsurance.com/privacy-policy
- group: start
  title: ERIE Account Login
  type: Login
  url: https://www.erieinsurance.com/Account/login/Login
- group: operate
  title: Contact ERIE
  type: Contact
  url: https://www.erieinsurance.com/contact-erie
- group: company
  title: ERIE Newsroom
  type: Newsroom
  url: https://www.erieinsurance.com/newsroom
- group: build
  href: https://artifacts.apis.io/erie-insurance/packages/erie-insurance-packages.yml
  title: ''
  type: Packages
  url: packages/erie-insurance-packages.yml
- group: commercial
  href: https://artifacts.apis.io/erie-insurance/plans/erie-insurance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/erie-insurance-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/erie-insurance/rate-limits/erie-insurance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/erie-insurance-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/erie-insurance/lifecycle/erie-insurance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/erie-insurance-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/erie-insurance/llms/erie-insurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/erie-insurance-llms.txt
- group: commercial
  href: https://artifacts.apis.io/erie-insurance/terms/erie-insurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/erie-insurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/erie-insurance/eligibility/erie-insurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/erie-insurance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/erie-insurance/ai-preferences/erie-insurance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/erie-insurance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/erie-insurance/data-license/erie-insurance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/erie-insurance-data-license.yml
coverage:
  checked: '2026-09-06'
  detail: Erie publishes no developer portal at all — developer/developers/api/apis/partner/partners.erieinsurance.com are all NXDOMAIN and the 6,110-URL sitemap contains no developer page — while a live public SOAP gateway at services.erieinsurance.com proves an integration surface exists and answers a byte-identical 500 SOAP env:Fault to every anonymous request including ?wsdl, so the only route to Erie's machine surface is an independent-agency appointment behind the ERIE business/agent login.
  evidence:
  - status: 500
    url: https://services.erieinsurance.com/?wsdl
  - status: 500
    url: https://services.erieinsurance.com/erie-negative-control-7f3ab91c
  - status: 200
    url: https://www.erieinsurance.com/Account/login/Login
  - status: 404
    url: https://www.erieinsurance.com/.well-known/api-catalog
  - status: 404
    url: https://www.erieinsurance.com/llms.txt
  - status: 200
    url: https://www.erieinsurance.com/sitemap.xml
  reason: partner-login
  state: gated
created: '2026-03-21'
description: 'Erie Insurance Group (NASDAQ: ERIE) is a Fortune 500 property and casualty insurance company headquartered in Erie, Pennsylvania. The company offers auto, home, business, and life insurance products through a network of independent agents across multiple U.S. states.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/erie-insurance.png
layout: provider
modified: '2026-09-06'
name: Erie Insurance
nav: Providers
network: true
overview: 'Erie Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Auto Insurance, Fortune 500, Home Insurance, Insurance, and Business Insurance.


  Erie Insurance''s developer surface includes support, engineering blog, and 19 more developer resources.'
plans:
- name: Erie Insurance Plans Pricing
  plan_count: 0
  slug: erie-insurance-plans-pricing
press:
- date: ''
  title: Erie CIO Partha Srinivasa on AI, productivity, and culture
  url: https://www.linkedin.com/posts/theinsurer_insurance-ai-underwriting-activity-7379597342213042178-uXgx
- date: ''
  title: Erie Insurance Group News and Press Releases
  url: https://www.prnewswire.com/news/erie-insurance-group/
- date: ''
  title: Erie Insurance invests in Feathery, AI-driven data ...
  url: https://www.linkedin.com/posts/cerity-partners-ventures_cvc-strategiccapital-fintech-activity-7394489416150364160-UaUl
- date: ''
  title: Insurer conquers change management
  url: https://www.networkworld.com/article/846108/infrastructure-management-insurer-conquers-change-management.html
- date: ''
  title: 'Erie CEO: AI Not Intended to Replace Company Employees'
  url: https://news.ambest.com/newscontent.aspx?refnum=274084&altsrc=23
random_paper: 34
rate_limits:
- limit_count: 0
  name: Erie Insurance Rate Limits
  slug: erie-insurance-rate-limits
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.03
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/erie-insurance/erie-insurance-2026-06-20T180813.png
security:
- kind: domain-security
  name: Erie Insurance Domain Security
  slug: erie-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: erie-insurance
tags:
- Auto Insurance
- Fortune 500
- Home Insurance
- Insurance
- Business Insurance
- Life Insurance
- Property and Casualty
website: https://www.erieinsurance.com
---
