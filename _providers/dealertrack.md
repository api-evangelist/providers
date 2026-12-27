---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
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
api_count: 3
apis:
- description: 'Real-time, bidirectional read access to Dealertrack DMS data through the Opentrack third-party integration program. Certified vendors can retrieve dealership data domains including vehicle inventory, '
  name: Dealertrack Opentrack DMS Data API
  provenance: modeled
  slug: dealertrack-opentrack-dms-data-api
- description: Real-time, bidirectional write access to the Dealertrack DMS through Opentrack. Certified vendors can push data back into the DMS - creating new deals, updating customer records, booking service appoi
  name: Dealertrack Opentrack DMS Write-Back API
  provenance: modeled
  slug: dealertrack-opentrack-dms-writeback-api
- description: Programmatic access to Dealertrack's dealer-to-lender credit application network and F&I workflow - submitting credit applications from a dealership to lenders and receiving decisions, plus related di
  name: Dealertrack Credit and Lender Network API
  provenance: modeled
  slug: dealertrack-credit-lender-network-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/dealertrack/security/dealertrack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dealertrack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dealertrack/security/dealertrack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealertrack-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dealertrack
- group: company
  title: ''
  type: Website
  url: https://us.dealertrack.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.coxautoinc.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.coxautoinc.com/
- group: commercial
  href: https://artifacts.apis.io/dealertrack/plans/dealertrack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dealertrack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dealertrack/rate-limits/dealertrack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dealertrack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dealertrack/finops/dealertrack-finops.yml
  title: ''
  type: FinOps
  url: finops/dealertrack-finops.yml
created: '2026-07-10'
description: Dealertrack is a Cox Automotive brand providing automotive dealership software - a cloud-based Dealer Management System (DMS), digital contracting and F&I tools, and the largest dealer-to-lender credit application network in the United States. Its developer surface is partner-gated. Dealership systems integrate through the Opentrack third-party integration program (real-time, bidirectional REST access to DMS data such as vehicles, customers, deals, repair orders, parts, and general ledger) and through the Cox Automotive Integration Platform partner storefront at developer.coxautoinc.com (OAuth-secured, partner onboarding required). Dealertrack publishes no open, self-service public API; access requires Opentrack certification and annual fees, integration through a certified Opentrack partner, or a Cox Automotive partner agreement. The endpoints described here are modeled from public product and program documentation, not from an open API reference.
finops:
- has_sources: true
  method: generated
  name: Dealertrack Finops
  primary_unit: ''
  service_category: Automotive Dealership Software
  slug: dealertrack-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dealertrack.png
layout: provider
modified: '2026-07-10'
name: Dealertrack
nav: Providers
network: true
overview: 'Dealertrack is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Dealership, DMS, Dealer Management System, and F&I.


  Dealertrack''s developer surface includes documentation, developer portal, and 7 more developer resources.'
plans:
- name: Dealertrack Plans Pricing
  plan_count: 3
  slug: dealertrack-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Dealertrack Rate Limits
  slug: dealertrack-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 14.3
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dealertrack/dealertrack-2026-07-25T211612.png
security:
- kind: domain-security
  name: Dealertrack Domain Security
  slug: dealertrack-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Dealertrack Vulnerability Disclosure
  slug: dealertrack-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dealertrack
tags:
- Automotive
- Dealership
- DMS
- Dealer Management System
- F&I
- Credit Application
- Lender Network
- Cox Automotive
- Opentrack
website: https://us.dealertrack.com/
---
