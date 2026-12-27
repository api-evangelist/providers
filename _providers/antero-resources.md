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
- description: 'Antero Resources Corporation (NYSE: AR) files annual reports (10-K), quarterly reports (10-Q), current reports (8-K), proxy statements, and other regulatory disclosures with the U.S. Securities and Ex'
  name: Antero Resources SEC EDGAR Filings
  slug: antero-resources-sec-edgar-filings
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/antero-resources/plans/antero-resources-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/antero-resources-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/antero-resources/rate-limits/antero-resources-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/antero-resources-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/antero-resources/finops/antero-resources-finops.yml
  title: ''
  type: FinOps
  url: finops/antero-resources-finops.yml
- group: auth
  href: https://artifacts.apis.io/antero-resources/security/antero-resources-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antero-resources-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/antero-resources
- group: company
  title: ''
  type: Website
  url: https://www.anteroresources.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anteroresources.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anteroresources.com/privacy-notice
- group: company
  title: ''
  type: Blog
  url: https://www.anteroresources.com/news-events/press-releases/rss
- group: operate
  title: ''
  type: Support
  url: https://www.anteroresources.com/contact-us
- group: agent
  href: https://artifacts.apis.io/antero-resources/llms/antero-resources-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/antero-resources-llms.txt
- group: design
  href: https://artifacts.apis.io/antero-resources/conformance/antero-resources-conformance.yml
  title: ''
  type: Conformance
  url: conformance/antero-resources-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/antero-resources/terms/antero-resources-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/antero-resources-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/antero-resources/privacy/antero-resources-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/antero-resources-privacy-policy.yml
coverage:
  checked: '2026-09-02'
  detail: Antero Resources is an Appalachian Basin natural-gas and NGL producer whose product is a hydrocarbon, not software; its entire web estate is 47 pages of investor-relations HTML and PDF forms (its own sitemap.xml lists no developer, API or integration page), and every contract-discovery path - /openapi.json, /swagger.json, /api-docs, /llms.txt and all seven named /.well-known/ paths - returns HTTP 404 on www.anteroresources.com.
  evidence:
  - status: 404
    url: https://www.anteroresources.com/openapi.json
  - status: 404
    url: https://www.anteroresources.com/.well-known/agent-card.json
  - status: 404
    url: https://www.anteroresources.com/llms.txt
  - status: 200
    url: https://www.anteroresources.com/sitemap.xml
  - status: 200
    url: https://data.sec.gov/submissions/CIK0001433270.json
  reason: not-a-software-company
  state: none
created: '2026-03-23'
description: Antero Resources is an independent oil and natural gas company engaged in the exploration, development, and production of natural gas, NGLs, and oil properties in the Appalachian Basin (West Virginia and Ohio). It is one of the largest natural gas producers in the United States, with operations focused on the Marcellus and Utica Shale formations.
finops:
- has_sources: true
  method: generated
  name: Antero Resources Finops
  primary_unit: ''
  service_category: Public Filings
  slug: antero-resources-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/antero-resources.png
layout: provider
modified: '2026-09-02'
name: Antero Resources
nav: Providers
network: true
overview: 'Antero Resources is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Natural Gas, NGL, Oil and Gas, and Upstream.


  Antero Resources'' developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: Antero Resources Plans Pricing
  plan_count: 1
  slug: antero-resources-plans-pricing
press:
- date: ''
  title: 10-K Filing
  url: https://www.anteroresources.com/investors/sec-filings/all-sec-filings/content/0001558370-24-001162/ar-20231231x10k.htm
- date: ''
  title: Antero Resources Announces First Quarter 2026 Financial and Operating Results
  url: https://www.anteroresources.com/news-events/press-releases/detail/257/antero-resources-announces-first-quarter-2026-financial-and
- date: ''
  title: Antero Resources and Antero Midstream Announce Michael N. Kennedy to Serve as Chief Executive Officer, President and Director
  url: https://www.anteroresources.com/news-events/press-releases/detail/248/antero-resources-and-antero-midstream-announce-michael-n
- date: ''
  title: Why Antero Resources Corporation (AR) Is Skyrocketing ...
  url: https://finance.yahoo.com/news/why-antero-resources-corporation-ar-112447343.html
- date: ''
  title: Antero Resources Announces First Quarter 2026 Earnings Release Date and Conference Call
  url: https://www.anteroresources.com/news-events/press-releases/detail/256/antero-resources-announces-first-quarter-2026-earnings
- date: ''
  title: Antero Resources Announces Fourth Quarter 2025 Earnings Release Date and Conference Call
  url: https://www.anteroresources.com/news-events/press-releases/detail/254/antero-resources-announces-fourth-quarter-2025-earnings
- date: ''
  title: Antero Resources to acquire HG Energy assets for $2.8 ...
  url: https://in.investing.com/news/company-news/antero-resources-to-acquire-hg-energy-assets-for-28-billion-93CH-5142178
- date: ''
  title: Antero Resources Announces Third Quarter 2025 Financial and Operating Results
  url: https://www.anteroresources.com/news-events/press-releases/detail/251/antero-resources-announces-third-quarter-2025-financial-and
random_paper: 1
rate_limits:
- limit_count: 1
  name: Antero Resources Rate Limits
  slug: antero-resources-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 13.2
      score: 11.1
      weight: 0.15
    base: 22.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.28
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.0
    catalog_earned_first_party: 8.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 22.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/antero-resources/antero-resources-2026-06-20T172022.png
security:
- kind: domain-security
  name: Antero Resources Domain Security
  slug: antero-resources-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: antero-resources
tags:
- Energy
- Natural Gas
- NGL
- Oil and Gas
- Upstream
website: https://www.anteroresources.com
---
