---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: 'The first-party HTTP API behind the AdvisorCheck consumer web application, served from an AWS API Gateway custom domain at api.advisorcheck.com. It is an internal application backend, not a published '
  name: AdvisorCheck Platform API
  slug: advisorcheck-platform-api
artifact_total: 4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://help.advisorcheck.com/en/articles/53-what-is-advisorcheck-premium
- group: auth
  href: https://artifacts.apis.io/advisorcheck/security/advisorcheck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advisorcheck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.advisorcheck.com/
- group: company
  title: ''
  type: About
  url: https://www.advisorcheck.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://help.advisorcheck.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.advisorcheck.com/
- group: company
  title: ''
  type: Blog
  url: https://www.advisorcheck.com/blog/what-does-a-financial-advisor-do
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.advisorcheck.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.advisorcheck.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/advisorcheck/llms/advisorcheck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advisorcheck-llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://help.advisorcheck.com/en/collections/7-getting-started-with-advisorchceck
- group: commercial
  href: https://artifacts.apis.io/advisorcheck/plans/advisorcheck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/advisorcheck-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/advisorcheck/rate-limits/advisorcheck-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/advisorcheck-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/advisorcheck/conformance/advisorcheck-conformance.yml
  title: ''
  type: Conformance
  url: conformance/advisorcheck-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/advisorcheck/terms/advisorcheck-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/advisorcheck-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/advisorcheck/privacy/advisorcheck-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/advisorcheck-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/advisorcheck/eligibility/advisorcheck-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/advisorcheck-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/advisorcheck/ai-preferences/advisorcheck-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/advisorcheck-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/advisorcheck/data-license/advisorcheck-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/advisorcheck-data-license.yml
coverage:
  checked: '2026-09-09'
  detail: 'AdvisorCheck ships a consumer web product only: api.advisorcheck.com is an AWS API Gateway custom domain serving the app''s own backend and answers 403 "Missing Authentication Token" on /openapi.json, /swagger.json, /api-docs, /graphql and /mcp alike, while the company''s complete public help-center index (help.advisorcheck.com/llms.txt, HTTP 200, 95 lines, 9 collections) contains no developer, API, SDK or integration topic at all — and the marketing host is separately unreadable behind a Vercel Security Checkpoint (x-vercel-mitigated: challenge) on every path.'
  evidence:
  - status: 403
    url: https://api.advisorcheck.com/openapi.json
  - status: 200
    url: https://api.advisorcheck.com/ping
  - status: 200
    url: https://help.advisorcheck.com/llms.txt
  - status: 429
    url: https://www.advisorcheck.com/
  reason: no-developer-program
  state: none
created: '2026-09-09'
description: AdvisorCheck is a consumer-first platform for researching, comparing and continuously monitoring US financial advisors and the firms they work for. It compiles verified public regulatory data — FINRA BrokerCheck, the SEC's Investment Adviser Public Disclosure (IAPD) system, court records and six industry certification bodies — into profiles covering roughly 380,000 investment adviser representatives and 620,000 registered representatives. A free tier covers search and basic advisor monitoring; the paid AdvisorCheck Premium membership adds Advanced Monitoring with firm-stability insights (AUM changes, advisor headcount and retention, client acquisition trends, leadership and ownership changes, new firm disclosures). AdvisorCheck was founded in 2019, is headquartered in Englewood Cliffs, New Jersey with an office in Los Angeles, and raised a $1.8M seed round in June 2023. The company operates an application API at api.advisorcheck.com but publishes no public developer program,
  API reference or machine-readable contract.
image: https://staticfiles.gleap.io/ghelpcenter_logos/jdvki1Q6KfvVYn6WJ5IbzFkAMI1HDBnm3wWzcecsDmKnxPzAOwQgpAeq64xEys7QLTIbrs9OKCX.png
layout: provider
modified: '2026-09-09'
name: AdvisorCheck
nav: Providers
network: true
overview: 'AdvisorCheck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Regulatory Data, and Background Checks.


  AdvisorCheck''s developer surface includes pricing, support, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: AdvisorCheck Plans Pricing
  plan_count: 2
  slug: advisorcheck-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: AdvisorCheck Rate Limits
  slug: advisorcheck-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 20.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/advisorcheck/advisorcheck-2026-10-11T092912.png
security:
- kind: domain-security
  name: AdvisorCheck Domain Security
  slug: advisorcheck-domain-security
  summary_line: TLSv1.3 · DMARC
slug: advisorcheck
tags:
- Company
- Financial Services
- Fintech
- Regulatory Data
- Background Checks
- Investor Protection
- Financial Advisors
- Wealth Management
- Consumer Finance
- Compliance
website: https://www.advisorcheck.com/
---
