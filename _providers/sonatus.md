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
- group: operate
  href: https://artifacts.apis.io/sonatus/rate-limits/sonatus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sonatus-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/sonatus/security/sonatus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonatus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sonatus.com/
- group: company
  title: ''
  type: About
  url: https://www.sonatus.com/company/
- group: company
  title: ''
  type: Blog
  url: https://www.sonatus.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.sonatus.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sonatus
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sonatus.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sonatus.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sonatus.com/company/newsroom/
- group: other
  title: ''
  type: Resources
  url: https://www.sonatus.com/resources/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sonatus
- group: company
  title: ''
  type: Twitter
  url: https://x.com/sonatushq
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/sonatus_stock/
- group: commercial
  href: https://artifacts.apis.io/sonatus/plans/sonatus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sonatus-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sonatus/llms/sonatus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sonatus-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sonatus/terms/sonatus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sonatus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sonatus/privacy/sonatus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sonatus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sonatus/eligibility/sonatus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sonatus-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sonatus/data-license/sonatus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sonatus-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: Sonatus' documentation host docs.sonatus.com answers CloudFront "Request blocked" (AWS WAF deny) with HTTP 403 on every path — including paths that do not exist and with a browser User-Agent — and has never been captured by the Internet Archive, while the public www.sonatus.com sitemap index contains no developer, docs or API section at all; the SDK and APIs Sonatus markets ship only to contracted vehicle OEM customers.
  evidence:
  - status: 403
    url: https://docs.sonatus.com/
  - status: 200
    url: https://www.sonatus.com/sitemap_index.xml
  - status: 404
    url: https://www.sonatus.com/openapi.json
  - status: 0
    url: https://api.sonatus.com/
  reason: customer-only-docs
  state: gated
created: '2026-08-28'
description: 'Sonatus, Inc. is a Sunnyvale, California automotive software company, founded in 2018, that builds cloud-to-edge vehicle AI software for software-defined vehicles (SDVs). Its Fastlane platform pairs in-vehicle Fastlane Edge software with Fastlane Collector for dynamic, policy-driven vehicle data collection, Fastlane Insight for cloud-side analysis, and Fastlane Copilot for quick-start integration, alongside the Sonatus Automator vehicle-automation product. Sonatus states its technology is deployed in more than eight million vehicles worldwide, and it is backed by Hyundai Motor Group, Kia, LG, Marvell, NEC, Foxconn and Translink Capital. Sonatus sells to vehicle OEMs and tier-one suppliers rather than to individual developers: it markets an SDK comprising Sonatus Automator, APIs and documentation, but that developer surface is delivered to contracted OEM customers and is not published on any public developer portal.'
image: https://www.sonatus.com/wp-content/uploads/2023/05/sonatus-logo.svg
layout: provider
modified: '2026-08-28'
name: Sonatus
nav: Providers
network: true
overview: 'Sonatus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Software Defined Vehicle, Vehicle Data, and Connected Vehicles.


  Sonatus'' developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: Sonatus Plans Pricing
  plan_count: 0
  slug: sonatus-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Sonatus Rate Limits
  slug: sonatus-rate-limits
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.07
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 12.1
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
screenshot: https://apis.io/screenshots/sonatus/sonatus-2026-09-02T160206.png
security:
- kind: domain-security
  name: Sonatus Domain Security
  slug: sonatus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sonatus
tags:
- Company
- Automotive
- Software Defined Vehicle
- Vehicle Data
- Connected Vehicles
- Automotive Software
- Edge AI
- Telematics
- Embedded Software
- Artificial Intelligence
website: https://www.sonatus.com/
---
