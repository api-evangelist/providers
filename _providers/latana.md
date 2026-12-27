---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.latana.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.latana.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.latana.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.latana.com/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.latana.com/legal-terms/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.latana.com/legal-terms/privacy-policy
- group: company
  title: ''
  type: Impressum
  url: https://www.latana.com/legal-terms/impressum
- group: company
  title: ''
  type: About
  url: https://www.latana.com/about-us
- group: other
  title: ''
  type: Team
  url: https://www.latana.com/our-team
- group: company
  title: ''
  type: Careers
  url: https://www.latana.com/careers
- group: company
  title: ''
  type: PressRoom
  url: https://www.latana.com/press-room
- group: other
  title: ''
  type: CaseStudies
  url: https://www.latana.com/case-studies
- group: auth
  href: https://artifacts.apis.io/latana/security/latana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latana-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/latana/llms/latana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latana-llms.txt
- group: commercial
  href: https://artifacts.apis.io/latana/plans/latana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/latana-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/latana/rate-limits/latana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/latana-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/latana/packages/latana-packages.yml
  title: ''
  type: Packages
  url: packages/latana-packages.yml
- group: design
  href: https://artifacts.apis.io/latana/conformance/latana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/latana-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/latana/terms/latana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/latana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/latana/privacy/latana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/latana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/latana/eligibility/latana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/latana-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/latana/data-license/latana-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/latana-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: 'Latana ships brand tracking only as an end-user product — a dashboard, a CSV export and a Slack bot the Customer Success team provisions by email — with no developer program of any kind: /developers, /api and /integrations all 404, and the sitemap has no developer page. A private Rails backend does exist at back.latana.com and mounts an API reference at /api-docs, but it is protected by HTTP Basic authentication and is never offered, priced or documented as a customer-facing API, so it is an internal application backend rather than a withheld API product.'
  evidence:
  - status: 404
    url: https://www.latana.com/developers
  - status: 401
    url: https://back.latana.com/api-docs
  - status: 404
    url: https://www.latana.com/llms.txt
  - status: 404
    url: https://www.latana.com/.well-known/api-catalog
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Latana is a Berlin-based brand tracking and consumer-insights platform that measures brand awareness, brand perception, purchase consideration and ad awareness for global consumer brands. Rather than buying responses from incentivized survey panels, Latana collects non-incentivized micro-surveys through advertising placements to reach everyday consumers, then applies Bayesian modelling and machine-learning quality assurance to project the sample onto real-world populations, including small and hard-to-reach markets. The product is delivered as a dashboard covering brand health tracking, competitor benchmarking, purchase funnel tracking and brand strategy planning, sold per market per year across Essential, Pro and Custom tiers. Customers include Unilever, Amazon, IKEA, Uber, PVH and Emma Sleep. Latana is backed by Balderton Capital. As of August 2026 Latana publishes no public API, developer portal, SDKs or machine-readable API description; delivery is through the app.latana.com
  dashboard, CSV export and a Latana Slack app whose access the Customer Success team provisions on request. A private Rails backend at back.latana.com serves the dashboard over /api/v2 and /api/v3 and mounts an API reference at /api-docs behind HTTP Basic authentication, and an LLM surface at llmagent.latana.com backs the in-product data assistant, but neither is documented, marketed or offered to customers as an API product.
image: https://cdn.prod.website-files.com/6475c5eea8e20ed4cd6ee36e/647d9733ae633cba5002ee6b_Favicon.png
layout: provider
modified: '2026-08-12'
name: Latana
nav: Providers
network: true
overview: 'Latana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brand Tracking, Market Research, Consumer Insights, and Brand Awareness.


  Latana''s developer surface includes pricing, engineering blog, and 20 more developer resources.'
plans:
- name: Latana Plans Pricing
  plan_count: 3
  slug: latana-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Latana Rate Limits
  slug: latana-rate-limits
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.5
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 22.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/latana/latana-2026-07-25T224552.png
security:
- kind: domain-security
  name: Latana Domain Security
  slug: latana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: latana
tags:
- Company
- Brand Tracking
- Market Research
- Consumer Insights
- Brand Awareness
- Marketing Analytics
- Survey Data
- Advertising
- Software-as-a-Service
website: https://www.latana.com/
---
