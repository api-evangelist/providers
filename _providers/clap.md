---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/clap/plans/clap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clap-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.clap.company/rss/
- group: auth
  href: https://artifacts.apis.io/clap/security/clap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://welcome.clap.company
- group: company
  title: ''
  type: Blog
  url: https://blog.clap.company
- group: commercial
  title: ''
  type: Pricing
  url: https://welcome.clap.company/pricing
- group: start
  title: ''
  type: Login
  url: https://www.clap.company/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://welcome.clap.company/agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://welcome.clap.company/privacy
- group: operate
  title: ''
  type: Support
  url: https://clapguide.oopy.io
- group: other
  href: https://artifacts.apis.io/clap/privacy/clap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clap-privacy-policy.yml
created: '2026-07-17'
description: CLAP (주식회사 디웨일 / Dwhale Inc.) is a South Korean SaaS company offering an AI-powered, customizable performance management platform for enterprises. It covers the full performance lifecycle — multi-rater evaluations and calibration, OKR-style goal setting and alignment, continuous feedback and 1-on-1 meetings, and CLAP AI for diagnostics, feedback drafting, and automation — with tailored reporting and tool integrations. CLAP serves 1,000+ companies and claims to cut the HR time spent on performance management by up to 80%. The company is headquartered in Gangnam, Seoul, and is a portfolio company of 500 Global. CLAP publishes no public API or developer portal; this profile captures its identity and web properties.
image: https://cdn.prod.website-files.com/67bbfe0ae068394547052297/6a34d2be7f19ea8c03d1bd30_Screenshot%202026-06-19%20at%202.25.01%E2%80%AFPM.png
layout: provider
modified: '2026-10-06'
name: CLAP
nav: Providers
network: true
overview: 'CLAP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Performance Management, Software-as-a-Service, and OKRs.


  CLAP''s developer surface includes engineering blog, pricing, support, and 8 more developer resources.'
plans:
- name: CLAP Plans Pricing
  plan_count: 4
  slug: clap-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 18.8
      score: 9.0
      weight: 0.15
    base: 18.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clap/clap-2026-07-25T205458.png
security:
- kind: domain-security
  name: CLAP Domain Security
  slug: clap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clap
tags:
- Company
- Human Resources
- Performance Management
- Software-as-a-Service
- OKRs
- Employee Feedback
- Artificial Intelligence
- South Korea
website: https://welcome.clap.company
---
