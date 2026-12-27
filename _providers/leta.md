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
- group: company
  title: ''
  type: Website
  url: https://leta.ai/
- group: other
  title: ''
  type: Company
  url: https://leta.ai/company/
- group: other
  title: ''
  type: Products
  url: https://leta.ai/products/
- group: other
  title: ''
  type: Solutions
  url: https://leta.ai/solutions/
- group: other
  title: ''
  type: Industries
  url: https://leta.ai/industries/
- group: company
  title: ''
  type: Blog
  url: https://leta.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://leta.ai/feed/
- group: operate
  title: ''
  type: Support
  url: https://leta.ai/contact/
- group: start
  title: ''
  type: Login
  url: https://cloud.leta.ai/auth/login
- group: start
  title: ''
  type: Demo
  url: https://leta.ai/book-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leta.ai/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leta.ai/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://leta.ai/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leta-ai/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Leta.Africa/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/leta.africa/
- group: other
  title: ''
  type: Email
  url: mailto:hello@leta.ai
- group: agent
  href: https://artifacts.apis.io/leta/llms/leta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leta-llms.txt
- group: auth
  href: https://artifacts.apis.io/leta/security/leta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leta-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/leta/terms/leta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leta/privacy/leta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leta/eligibility/leta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leta-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/leta/data-license/leta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leta-data-license.yml
created: '2026-07-17'
description: 'Leta is a pan-African logistics technology company founded in 2022 and headquartered in Westlands, Nairobi, Kenya, with operations across Kenya, Nigeria and South Africa. Leta builds an AI-driven delivery management platform that helps businesses move goods cheaper and faster while minimising climate impact: route optimization, automated dispatch and broadcast, live GPS track-and-trace, payment on delivery, fleet management, and delivery analytics. The platform is delivered as logistics SaaS plus on-demand and dedicated rider services, including an M-PESA business mini-app, and serves e-commerce, third-party logistics and courier, food and beverage, retail and consumer goods, and pharmacy and healthcare delivery operators. Leta is backed by Speedinvest.'
image: https://leta.ai/wp-content/uploads/2025/07/Leta-logo-scaled.png
layout: provider
modified: '2026-07-19'
name: Leta
nav: Providers
network: true
overview: 'Leta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Delivery, Last Mile Delivery, and Supply Chain.


  Leta''s developer surface includes engineering blog, support, and 21 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.11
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
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leta/leta-2026-07-25T224926.png
security:
- kind: domain-security
  name: Leta Domain Security
  slug: leta-domain-security
  summary_line: TLSv1.3 · DMARC
slug: leta
tags:
- Company
- Logistics
- Delivery
- Last Mile Delivery
- Supply Chain
- Route Optimization
- Fleet Management
- Transportation
- Artificial Intelligence
- Africa
- Software-as-a-Service
website: https://leta.ai/
---
