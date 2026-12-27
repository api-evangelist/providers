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
  href: https://artifacts.apis.io/selective-insurance-group/security/selective-insurance-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selective-insurance-group-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/selective-insurance-group/llms/selective-insurance-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/selective-insurance-group-llms.txt
- group: design
  href: https://artifacts.apis.io/selective-insurance-group/conformance/selective-insurance-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/selective-insurance-group-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/selective-insurance-group/plans/selective-insurance-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/selective-insurance-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/selective-insurance-group/rate-limits/selective-insurance-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/selective-insurance-group-rate-limits.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/selective-insurance-group
- group: company
  title: ''
  type: Website
  url: https://www.selective.com
- group: company
  title: ''
  type: Blog
  url: https://www.selective.com/about-selective/blog
- group: operate
  title: ''
  type: Support
  url: https://www.selective.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.selective.com/site-services/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.selective.com/site-services/user-agreement
- group: start
  title: ''
  type: Login
  url: https://customer1.selectiveinsurance.com/WebApplications/Enterprise/Authentication/Login.aspx
- group: commercial
  href: https://artifacts.apis.io/selective-insurance-group/terms/selective-insurance-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/selective-insurance-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/selective-insurance-group/privacy/selective-insurance-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/selective-insurance-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/selective-insurance-group/eligibility/selective-insurance-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/selective-insurance-group-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/selective-insurance-group/data-license/selective-insurance-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/selective-insurance-group-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: 'Selective Insurance Group serves policyholders and independent agents entirely through login-gated web portals — there is no developer surface of any kind: developer.selective.com and api.selective.com do not resolve in DNS, and /developers, /developer, /api, /api-docs, /openapi.json, /swagger.json and /llms.txt all return 404 from the Sitecore origin on www.selective.com, whose 577-URL sitemap contains no API, developer or integration page.'
  evidence:
  - status: 0
    url: https://developer.selective.com/
  - status: 0
    url: https://api.selective.com/
  - status: 404
    url: https://www.selective.com/developers
  - status: 404
    url: https://www.selective.com/openapi.json
  - status: 404
    url: https://www.selective.com/llms.txt
  - status: 404
    url: https://www.selective.com/.well-known/api-catalog
  - status: 404
    url: https://www.selective.com/.well-known/agent-card.json
  - status: 404
    url: https://customer1.selectiveinsurance.com/.well-known/security.txt
  - status: 200
    url: https://www.selective.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-03-24'
description: 'Selective Insurance Group, Inc. (NASDAQ: SIGI) is a Branchville, New Jersey holding company whose insurance subsidiaries underwrite standard commercial lines, standard personal lines, and excess and surplus lines property and casualty insurance, plus flood insurance written through the National Flood Insurance Program''s Write Your Own program. Coverage is distributed exclusively through independent insurance agents and brokers across the Eastern and Midwestern United States. Selective operates customer and agent self-service portals (MySelective, and the agent portal at customer1.selectiveinsurance.com) and supports policy, billing and claims download into agency management systems, but publishes no public developer program, API documentation, or machine-readable API contract as of this profile.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/selective-insurance-group.png
layout: provider
modified: '2026-08-28'
name: Selective Insurance Group
nav: Providers
network: true
overview: 'Selective Insurance Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 1000, Insurance, Property and Casualty, Commercial Insurance, and Personal Insurance.


  Selective Insurance Group''s developer surface includes engineering blog, support, and 14 more developer resources.'
plans:
- name: Selective Insurance Group Plans Pricing
  plan_count: 0
  slug: selective-insurance-group-plans-pricing
press:
- date: ''
  title: selective insurance group, inc.
  url: https://www.sec.gov/Archives/edgar/data/230557/000110465925028157/tm252568d4_def14a.htm
- date: ''
  title: Selective Insurance Group
  url: https://www.reinsurancene.ws/tag/selective-insurance-group/
- date: ''
  title: Selective Insurance Group Inc Earnings Call Transcripts
  url: https://www.morningstar.com/stocks/xnas/sigi/earnings-transcript
- date: ''
  title: SIGI 1Q25 Conf Call Transcript
  url: https://www.selective.com/~/media/Files/S/Selective-V2/reports-presentations/earnings/sigi-1q25-conf-call-transcript.pdf
- date: ''
  title: Selective Insurance Group, Inc.
  url: https://www.fitchratings.com/research/insurance/selective-insurance-group-inc-20-05-2025
random_paper: 19
rate_limits:
- limit_count: 0
  name: Selective Insurance Group Rate Limits
  slug: selective-insurance-group-rate-limits
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 16.6
      score: 12.8
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.73
  coverage:
    artifact_dirs: 16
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
  previous_composite: 13.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/selective-insurance-group/selective-insurance-group-2026-10-11T125654.png
security:
- kind: domain-security
  name: Selective Insurance Group Domain Security
  slug: selective-insurance-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: selective-insurance-group
tags:
- Fortune 1000
- Insurance
- Property and Casualty
- Commercial Insurance
- Personal Insurance
- Flood Insurance
- Excess and Surplus
- Independent Agents
- Financial Services
website: https://www.selective.com
---
