---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.fbn.com
  baseurl_source: spec
  description: FBN Direct is the member-facing ecommerce marketplace offering 7,200+ crop protection, seed, fertilizer, livestock, and farm supply products at transparent pricing with direct-to-farm delivery. Delive
  name: FBN Direct Inputs Marketplace
  slug: fbn-direct-inputs-marketplace
- baseURL: https://www.fbn.com
  baseurl_source: spec
  description: 'FBN Insights and seed analytics deliver personalized benchmarking, seed performance analysis, and crowdsourced agronomic data from the network. Delivered as a member-facing product surface; no public '
  name: FBN Analytics and Insights
  slug: fbn-analytics
- baseURL: https://www.fbn.com
  baseurl_source: spec
  description: FBN Crop Marketing lets members review local bids, manage contracts, track scale tickets, and receive payments through a technology platform. Delivered as a member-facing product surface; no public de
  name: FBN Crop Marketing
  slug: fbn-crop-marketing
- baseURL: https://www.fbn.com
  baseurl_source: spec
  description: FBN Finance offers agricultural operating lines, equipment and land loans, refinancing, and crop insurance to member farms. Delivered as a member-facing product surface; no public developer API is doc
  name: FBN Finance
  slug: fbn-finance
- baseURL: https://www.fbn.com
  baseurl_source: spec
  description: 'Norm is FBN''s LLM-based AI agronomy advisor, answering members'' questions on seed selection, crop protection, pest and disease management, irrigation, fertilization, and rotation. Free for registered '
  name: Norm AI Advisor
  slug: norm-ai-advisor
- description: The fbn.com member application - account, farm, and field management plus access to agronomy insights, pricing transparency, and marketplace ordering. Member-only product, not a public API.
  name: FBN Member Platform
  provenance: unpublished
  slug: member-platform
- description: Precision-agronomy product that ingests planting, application, and harvest data from 60+ precision monitor types, normalizes it, and benchmarks performance across the FBN network. Surface is the FBN m
  name: FBN Analytics
  slug: analytics
- description: Direct-to-farmer e-commerce marketplace for crop inputs - seed, crop protection, adjuvants, and animal health - with transparent pricing and direct-to-farm delivery. Member-only ordering surface.
  name: FBN Direct Marketplace
  slug: marketplace
artifact_total: 13
collections:
- collection_type: open
  name: Farmers Business Network API
  slug: open-farmers-business-network
common:
- group: auth
  href: https://artifacts.apis.io/farmers-business-network/security/farmers-business-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmers-business-network-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/farmers-business-network
- group: company
  title: ''
  type: Website
  url: https://www.fbn.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.fbn.com/community/blog
- group: commercial
  href: https://artifacts.apis.io/farmers-business-network/plans/farmers-business-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/farmers-business-network-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/farmers-business-network/rate-limits/farmers-business-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/farmers-business-network-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/farmers-business-network/finops/farmers-business-network-finops.yml
  title: ''
  type: FinOps
  url: finops/farmers-business-network-finops.yml
created: '2026-06-20'
description: Farmers Business Network (FBN) is a farmer-to-farmer ag-tech network serving 117,000+ member farms across the U.S. and Canada. Its membership platform pairs the FBN Direct inputs marketplace with seed and farm analytics, crop marketing, agricultural financing, and Norm, an AI agronomy advisor. FBN exposes these as member-facing web and mobile product surfaces; it does not publish a public or partner developer API.
finops:
- has_sources: true
  method: generated
  name: Farmers Business Network Finops
  primary_unit: ''
  service_category: Marketplace and Financial Services
  slug: farmers-business-network-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/farmers-business-network.png
layout: provider
modified: '2026-06-20'
name: Farmers Business Network
nav: Providers
network: true
overview: 'Farmers Business Network publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: FBN Direct Inputs Marketplace, FBN Analytics and Insights, and FBN Crop Marketing. Tagged areas include AgTech, Agriculture, Marketplace, Farm Analytics, and AI Advisor.


  Farmers Business Network''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: Farmers Business Network Plans Pricing
  plan_count: 3
  slug: farmers-business-network-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Farmers Business Network Rate Limits
  slug: farmers-business-network-rate-limits
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 18.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/farmers-business-network/farmers-business-network-2026-10-11T185229.png
security:
- kind: domain-security
  name: Farmers Business Network Domain Security
  slug: farmers-business-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: farmers-business-network
tags:
- AgTech
- Agriculture
- Marketplace
- Farm Analytics
- AI Advisor
- Data
- Farming
website: https://www.fbn.com
---
