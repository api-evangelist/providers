---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- description: The H.B. Fuller Company API provides access to platform services and data for enterprise integration and automation.
  name: H.B. Fuller Company API
  slug: h-b-fuller-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/h-b-fuller/plans/h-b-fuller-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/h-b-fuller-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/h-b-fuller/rate-limits/h-b-fuller-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/h-b-fuller-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/h-b-fuller/finops/h-b-fuller-finops.yml
  title: ''
  type: FinOps
  url: finops/h-b-fuller-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.hbfuller.com/en/blog
- group: auth
  href: https://artifacts.apis.io/h-b-fuller/security/h-b-fuller-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/h-b-fuller-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hb-fuller
- group: company
  title: ''
  type: Website
  url: https://www.hbfuller.com
- group: company
  title: ''
  type: About
  url: https://www.hbfuller.com/en/about-us
- group: company
  title: ''
  type: Investor Relations
  url: https://investors.hbfuller.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.hbfuller.com/en/newsroom
- group: operate
  title: ''
  type: Contact
  url: https://www.hbfuller.com/en/about-us/contact-us
- group: agent
  title: ''
  type: LlmsText
  url: https://www.hbfuller.com/llms.txt
created: '2026-04-19'
description: H.B. Fuller Company is a major US corporation and Fortune 1000 company. The H.B. Fuller Company API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: H.B. Fuller Company Finops
  primary_unit: partner-agreement
  service_category: Industrial / Manufacturer Partner API
  slug: h-b-fuller-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/h-b-fuller.png
layout: provider
modified: '2026-10-06'
name: H.B. Fuller Company
nav: Providers
network: true
overview: 'H.B. Fuller Company is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Adhesives, Sealants, and Chemicals.


  H.B. Fuller Company''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: H.B. Fuller Company Plans Pricing
  plan_count: 1
  slug: h-b-fuller-plans-pricing
press:
- date: ''
  title: H.B. Fuller Releases 2023 Sustainability Report
  url: https://newsroom.hbfuller.com/press-releases/press-release-details/2024/H.B.-Fuller-Releases-2023-Sustainability-Report/default.aspx
- date: ''
  title: H.B. Fuller Unveils Innovative Duo of Solution and ...
  url: https://www.prnewswire.com/news-releases/hb-fuller-unveils-innovative-duo-of-solution-and-technology-services-in-eimea-300913455.html
- date: ''
  title: 'AI in Manufacturing: How to Stay Ahead'
  url: https://www.hbfuller.com/en/blog/thegluetalkblog/2020/september/ai-in-manufacturing-how-to-stay-ahead
- date: ''
  title: H.B. Fuller - Governance - Executive Management
  url: https://investors.hbfuller.com/governance/executive-management/default.aspx
- date: ''
  title: H. B. Fuller Company (FUL) reports earnings - Quartz
  url: https://qz.com/h-b-fuller-company-ful-reports-earnings-1851746632
random_paper: 22
rate_limits:
- limit_count: 1
  name: H.B. Fuller Company Rate Limits
  slug: h-b-fuller-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/h-b-fuller/h-b-fuller-2026-06-20T182546.png
security:
- kind: domain-security
  name: H.B. Fuller Company Domain Security
  slug: h-b-fuller-domain-security
  summary_line: TLSv1.3 · DMARC
slug: h-b-fuller
tags:
- Adhesives
- Sealants
- Chemicals
website: https://www.hbfuller.com
---
