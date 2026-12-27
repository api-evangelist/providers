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
api_count: 3
apis:
- description: The LegiScan Pull API is an RPC-style JSON service that allows clients to query the national legislative database on demand. Operations include retrieving session lists, master bill lists, bill detail
  name: LegiScan Pull API
  slug: legiscan-pull-api
- description: The LegiScan Push API is a paid subscription service that delivers real-time legislative updates to a client-hosted endpoint. Changes detected in bill information are pushed every 15 minutes to 4 hour
  name: LegiScan Push API
  slug: legiscan-push-api
- description: 'The LegiScan Bulk Dataset API provides access to weekly snapshot ZIP archives containing all getBill, getRollCall, and getPerson payload records as individual JSON files for each legislative session. '
  name: LegiScan Bulk Dataset API
  slug: legiscan-bulk-dataset-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/legiscan/security/legiscan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legiscan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://legiscan.com
- group: docs
  title: ''
  type: Documentation
  url: https://legiscan.com/legiscan
- group: docs
  title: ''
  type: APIReference
  url: https://legiscan.com/gaits/documentation/legiscan
- group: company
  title: ''
  type: Blog
  url: https://legiscan.com/news-update
- group: commercial
  title: ''
  type: Pricing
  url: https://legiscan.com/pricing/api
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/legiscan
- group: other
  title: ''
  type: X
  url: https://x.com/LegiScan
- group: commercial
  href: https://artifacts.apis.io/legiscan/plans/legiscan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/legiscan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/legiscan/rate-limits/legiscan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/legiscan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/legiscan/finops/legiscan-finops.yml
  title: ''
  type: FinOps
  url: finops/legiscan-finops.yml
created: '2026-06-13'
description: LegiScan is a national legislative tracking service providing real-time data on bill activity, voting records, and legislative actions across all 50 US states and Congress. The LegiScan API offers a JSON-based RPC-style interface supporting both pull and push data delivery models. Developers and organizations can monitor legislation in near real-time, search full-text bill content, retrieve roll call votes, access sponsor and legislator information, and download bulk session datasets. The free public tier provides 30,000 queries per month, with paid subscription plans offering higher limits and push-based real-time updates pushed every 15 minutes to 4 hours as changes are detected.
finops:
- has_sources: true
  method: generated
  name: LegiScan Finops
  primary_unit: ''
  service_category: Data & Analytics
  slug: legiscan-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/legiscan.png
layout: provider
modified: '2026-06-13'
name: LegiScan
nav: Providers
network: true
overview: 'LegiScan is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Legislative Tracking, Government, Bills, Voting Records, and State Legislation.


  LegiScan''s developer surface includes documentation, API reference, engineering blog, pricing, and 7 more developer resources.'
plans:
- name: LegiScan Plans Pricing
  plan_count: 4
  slug: legiscan-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: LegiScan Rate Limits
  slug: legiscan-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 14.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LegiScan Domain Security
  slug: legiscan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: legiscan
tags:
- Legislative Tracking
- Government
- Bills
- Voting Records
- State Legislation
- Congressional Data
- Civic Tech
website: https://legiscan.com
---
