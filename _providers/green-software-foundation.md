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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/green-software-foundation/plans/green-software-foundation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/green-software-foundation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/green-software-foundation/rate-limits/green-software-foundation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/green-software-foundation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/green-software-foundation/finops/green-software-foundation-finops.yml
  title: ''
  type: FinOps
  url: finops/green-software-foundation-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.greensoftware.foundation/
- group: auth
  href: https://artifacts.apis.io/green-software-foundation/security/green-software-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/green-software-foundation-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/green-software-foundation
- group: docs
  title: Green Software Foundation Documentation
  type: Documentation
  url: https://greensoftware.foundation/articles
- group: build
  title: Green Software Foundation GitHub
  type: GitHubOrg
  url: https://github.com/Green-Software-Foundation
- group: company
  title: ''
  type: Blog
  url: https://greensoftware.foundation/articles
created: '2026-03-16'
description: The Green Software Foundation is a Linux Foundation project founded by Accenture, GitHub, Microsoft, and ThoughtWorks to build standards, tools, and best practices for reducing the carbon emissions of software. It developed the Software Carbon Intensity specification and provides patterns for building green software.
finops:
- has_sources: false
  method: generated
  name: Green Software Foundation Finops
  primary_unit: request
  service_category: API
  slug: green-software-foundation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/green-software-foundation.png
layout: provider
modified: '2026-07-25'
name: Green Software Foundation
nav: Providers
network: true
overview: 'Green Software Foundation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Carbon, Linux Foundation, Software, and Sustainability.


  Green Software Foundation''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Green Software Foundation Plans Pricing
  plan_count: 3
  slug: green-software-foundation-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Green Software Foundation Rate Limits
  slug: green-software-foundation-rate-limits
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 39.3
    operational_transparency: 11.9
  previous_composite: 7.1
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
screenshot: https://apis.io/screenshots/green-software-foundation/green-software-foundation-2026-06-20T182353.png
security:
- kind: domain-security
  name: Green Software Foundation Domain Security
  slug: green-software-foundation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: green-software-foundation
tags:
- Carbon
- Linux Foundation
- Software
- Sustainability
website: https://www.greensoftware.foundation/
---
