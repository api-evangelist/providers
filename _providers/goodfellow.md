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
- group: other
  title: Battery Ventures
  type: ParentCompany
  url: https://apis.io/providers/battery-ventures/
- group: auth
  href: https://artifacts.apis.io/goodfellow/security/goodfellow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodfellow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goodfellow.com/usa
- group: company
  title: ''
  type: About
  url: https://www.goodfellow.com/usa/about-the-goodfellow-group
- group: operate
  title: ''
  type: Support
  url: https://www.goodfellow.com/usa/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.goodfellow.com/usa/resources/category/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goodfellow.com/usa/quote-request
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodfellow.com/usa/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodfellow.com/usa/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/goodfellow/terms/goodfellow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goodfellow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goodfellow/privacy/goodfellow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goodfellow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goodfellow/eligibility/goodfellow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goodfellow-eligibility.yml
created: '2026-07-17'
description: Goodfellow (Goodfellow Advanced Materials) is a global specialty-materials supplier founded in 1946 and headquartered in Cambridgeshire, United Kingdom, serving research, prototyping and specialized manufacturing markets in more than 111 countries. Its catalog spans over 70,000 stocked products drawn from 700+ different materials in many forms, including metals, alloys, ceramics, polymers, composites, compounds and glass, alongside custom fabrication and laboratory testing services. Customers include universities, government research facilities, laboratories and advanced manufacturers, served through subsidiaries in the United States, China, France and Germany. Goodfellow was acquired by Battery Ventures in 2021 to help digitize its operations and fund materials acquisitions. Goodfellow is a business-to-business e-commerce and catalog operation; it does not currently publish a public developer API, developer portal, SDKs or webhooks.
image: https://www.goodfellow.com/media/og_image/default/GF_Linear_logo_Advanced_650.jpg
layout: provider
modified: '2026-07-19'
name: Goodfellow
nav: Providers
network: true
overview: 'Goodfellow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advanced Materials, Specialty Materials, Metals, and Ceramics.


  Goodfellow''s developer surface includes support, engineering blog, pricing, and 9 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodfellow/goodfellow-2026-07-25T220051.png
security:
- kind: domain-security
  name: Goodfellow Domain Security
  slug: goodfellow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goodfellow
tags:
- Company
- Advanced Materials
- Specialty Materials
- Metals
- Ceramics
- Polymers
- Composites
- Manufacturing
- Research
- E-Commerce
- Laboratory Services
website: https://www.goodfellow.com/usa
---
