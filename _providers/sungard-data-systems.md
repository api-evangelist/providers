---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SunGard Financial Systems offered software and services for trading, treasury, risk management, capital markets, and investment management. Products included Adaptiv (credit and market risk), Front Ar
  name: SunGard Financial Systems
  slug: sungard-financial-systems
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/sungard-data-systems/plans/sungard-data-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sungard-data-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sungard-data-systems/rate-limits/sungard-data-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sungard-data-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sungard-data-systems/finops/sungard-data-systems-finops.yml
  title: ''
  type: FinOps
  url: finops/sungard-data-systems-finops.yml
- group: auth
  href: https://artifacts.apis.io/sungard-data-systems/security/sungard-data-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sungard-data-systems-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sungard-labs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sungard
- group: company
  title: ''
  type: Website
  url: https://www.sungard-data-systems.com
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/SunGard
created: '2026-05-02'
description: SunGard Data Systems was a software and technology services company that provided software and processing solutions to financial services, education, and the public sector. In November 2015, SunGard was acquired by Fidelity National Information Services (FIS) for approximately $9.1 billion. Key product lines included SunGard Financial Systems (trading, treasury, risk management, capital markets), SunGard AvantGard (cash and liquidity management), SunGard K-12 (student information systems), and SunGard Higher Education (ERP for universities). Post-acquisition, these products were integrated into the FIS portfolio.
finops:
- has_sources: false
  method: generated
  name: SunGard Data Systems Finops
  primary_unit: request
  service_category: API
  slug: sungard-data-systems-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sungard-data-systems.png
layout: provider
modified: '2026-05-02'
name: SunGard Data Systems
nav: Providers
network: true
overview: SunGard Data Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Capital Markets, Risk Management, Treasury, and Enterprise Software.
plans:
- name: SunGard Data Systems Plans Pricing
  plan_count: 3
  slug: sungard-data-systems-plans-pricing
press:
- date: ''
  title: TPG in $11.3 Billion Buyout of SunGard Data Systems
  url: https://www.clearygottlieb.com/news-and-insights/news-listing/tpg-in-%24113-billion-buyout-of-sungard-data-systems32
- date: ''
  title: Private Investment Firms to Pay $11.3 Billion for SunGard ...
  url: https://www.nytimes.com/2005/03/28/business/private-investment-firms-to-pay-113-billion-for-sungard-data.html
- date: ''
  title: SunGard Higher Education Releases Talent Management ...
  url: https://www.educause.edu/about/corporate-participation/member-press-releases/sungard-higher-education-releases-talent-management-suite
- date: ''
  title: Investment firms seek buyout of SunGard
  url: https://www.computerwoche.de/article/2607825/investment-firms-seek-buyout-of-sungard-2.html
- date: ''
  title: Investment Firms Offer $10.5B for SunGard
  url: https://www.computerworld.com/article/1721035/investment-firms-offer-10-5b-for-sungard.html
random_paper: 8
rate_limits:
- limit_count: 5
  name: SunGard Data Systems Rate Limits
  slug: sungard-data-systems-rate-limits
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SunGard Data Systems Domain Security
  slug: sungard-data-systems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sungard-data-systems
tags:
- Financial Services
- Capital Markets
- Risk Management
- Treasury
- Enterprise Software
- Acquired
- Fortune 1000
website: https://www.sungard-data-systems.com
---
