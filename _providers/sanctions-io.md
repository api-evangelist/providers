---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: sanctions.io Agentic Access
  operation_count: 29
  slug: sanctions-io-agentic-access
  summary_line: 29 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.sanctions.io
  baseurl_source: declared
  description: API tokens, company and webhook configuration, users, plans, and usage.
  name: sanctions.io Account Management API
  slug: sanctions-io-account-management-api
- baseURL: https://api.sanctions.io
  baseurl_source: declared
  description: Keyword search of news articles for adverse media screening (requires Accept version=3.0).
  name: sanctions.io Adverse Media API
  slug: sanctions-io-adverse-media-api
- baseURL: https://api.sanctions.io
  baseurl_source: declared
  description: Screen up to 10,000 names in a single request.
  name: sanctions.io Batch Screening API
  slug: sanctions-io-batch-screening-api
- baseURL: https://api.sanctions.io
  baseurl_source: declared
  description: Sanctions and watchlist sources available for screening, and database export.
  name: sanctions.io Data Sources API
  slug: sanctions-io-data-sources-api
- baseURL: https://api.sanctions.io
  baseurl_source: declared
  description: Continuous monitoring entries, alerts, and result review.
  name: sanctions.io Monitoring API
  slug: sanctions-io-monitoring-api
- baseURL: https://api.sanctions.io
  baseurl_source: declared
  description: Real-time single screening against sanctions, PEP, and criminal watchlists.
  name: sanctions.io Screening API
  slug: sanctions-io-screening-api
artifact_total: 20
collections:
- collection_type: open
  name: sanctions.io Account Management API
  slug: open-sanctions-io-account-management-api
- collection_type: open
  name: sanctions.io Account Management Adverse Media API
  slug: open-sanctions-io-adverse-media-api
- collection_type: open
  name: sanctions.io Account Management Batch Screening API
  slug: open-sanctions-io-batch-screening-api
- collection_type: open
  name: sanctions.io Account Management Data Sources API
  slug: open-sanctions-io-data-sources-api
- collection_type: open
  name: sanctions.io Account Management Monitoring API
  slug: open-sanctions-io-monitoring-api
- collection_type: open
  name: sanctions.io Account Management Screening API
  slug: open-sanctions-io-screening-api
- collection_type: open
  name: sanctions.io API
  slug: open-sanctions-io
common:
- group: other
  href: https://artifacts.apis.io/sanctions-io/capabilities/sanctions-io-capability-edges.yml
  title: sanctions.io Business Capability Map
  type: CapabilityMap
  url: capabilities/sanctions-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sanctions-io/agentic-access/sanctions-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sanctions-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sanctions-io/security/sanctions-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sanctions-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sanctions-io/authentication/sanctions-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sanctions-io-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sanctions-io-llc
- group: company
  title: ''
  type: Website
  url: https://www.sanctions.io
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.sanctions.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sanctions.io/pricing-calculator
- group: start
  title: ''
  type: Signup
  url: https://api.sanctions.io/users/signup
- group: company
  title: ''
  type: Blog
  url: https://www.sanctions.io/blog
- group: operate
  title: ''
  type: Support
  url: https://help.sanctions.io/
- group: commercial
  href: https://artifacts.apis.io/sanctions-io/plans/sanctions-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sanctions-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sanctions-io/rate-limits/sanctions-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sanctions-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sanctions-io/finops/sanctions-io-finops.yml
  title: ''
  type: FinOps
  url: finops/sanctions-io-finops.yml
created: '2026-07-11'
description: sanctions.io is a sanctions, PEP, and criminal watchlist screening API for AML (anti-money laundering) compliance. The REST API (base https://api.sanctions.io) screens individuals, entities, vessels, and aircraft against 75+ sanctions lists from 30+ jurisdictions (OFAC SDN and Non-SDN, EU, UN, HM Treasury, and more), over one million politically exposed person (PEP) records, criminal watchlists like Interpol Red Notices and FBI Most Wanted, and adverse media from 60,000+ news sources. It supports real-time single screening, batch screening of up to 10,000 records per request, continuous monitoring with webhook alerts, and a full sanctions database export, all behind Bearer token auth with Accept-header versioning and a self-serve 7-day free trial.
finops:
- has_sources: true
  method: generated
  name: sanctions.io Finops
  primary_unit: ''
  service_category: Compliance and Risk Screening
  slug: sanctions-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sanctions-io.png
layout: provider
modified: '2026-07-11'
name: sanctions.io
nav: Providers
network: true
overview: 'sanctions.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account Management API, Adverse Media API, Batch Screening API, and 3 more. Tagged areas include AML, Sanctions Screening, Compliance, PEP Screening, and Watchlist.


  The sanctions.io catalog on APIs.io includes 1 Spectral governance ruleset.


  sanctions.io''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, support, and 8 more developer resources.'
plans:
- name: sanctions.io Plans Pricing
  plan_count: 5
  slug: sanctions-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 6
  name: sanctions.io Rate Limits
  slug: sanctions-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: sanctions.io API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: sanctions-io-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.23
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 60.1
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sanctions-io/sanctions-io-2026-08-17T081724.png
security:
- kind: authentication
  name: sanctions.io Authentication
  slug: sanctions-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: sanctions.io Domain Security
  slug: sanctions-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sanctions-io
tags:
- AML
- Sanctions Screening
- Compliance
- PEP Screening
- Watchlist
- KYC
- RegTech
website: https://www.sanctions.io
---
