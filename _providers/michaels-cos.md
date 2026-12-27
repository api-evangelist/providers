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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/michaels-cos/security/michaels-cos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/michaels-cos-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/michaels-cos/security/michaels-cos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/michaels-cos-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/michaels-stores-inc-
- group: company
  title: ''
  type: Website
  url: https://www.michaels.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.michaels.com/integrations
created: '2026-03-24'
description: The Michaels Companies is the largest arts and crafts specialty retailer in North America, providing materials, project ideas, and education for creative inspiration. This repository captures the APIs, developer tools, and machine-readable API artifacts for The Michaels Companies.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/michaels-cos.png
layout: provider
modified: '2026-04-28'
name: The Michaels Companies
nav: Providers
network: true
overview: The Michaels Companies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Arts and Crafts, Specialty Retail, and E-Commerce.
press:
- date: ''
  title: 'Research Update: The Michaels Cos. Inc. Upgraded'
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/sourceId/13060501
- date: ''
  title: Michaels Posts 40% Earnings Growth in Epic Comeback ...
  url: https://news.bloomberglaw.com/bankruptcy-law/michaels-posts-40-earnings-growth-in-epic-comeback-from-tariffs
- date: ''
  title: The Michaels Cos prices secondary offering at $27.85/share
  url: https://www.reuters.com/article/business/the-michaels-cos-prices-secondary-offering-at-2785share-idUSASC08WUD/
- date: ''
  title: 'Research Update: The Michaels Cos. Inc. Ratings A'
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/sourceId/101633013
- date: ''
  title: Michaels arts and crafts chain going private in $5 billion deal
  url: https://www.chicagotribune.com/2021/03/03/michaels-arts-and-crafts-chain-going-private-in-5-billion-deal/
random_paper: 8
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 5.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.06
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 9.5
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/michaels-cos/michaels-cos-2026-10-11T190749.png
security:
- kind: domain-security
  name: The Michaels Companies Domain Security
  slug: michaels-cos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: The Michaels Companies Vulnerability Disclosure
  slug: michaels-cos-vulnerability-disclosure
  summary_line: no policy recorded
slug: michaels-cos
tags:
- Retail
- Arts and Crafts
- Specialty Retail
- E-Commerce
website: https://www.michaels.com/
---
