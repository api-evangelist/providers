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
- description: REST API for creating and sending personalized postcards and letters, managing contact lists, tracking delivery, and automating direct mail campaigns with webhook support.
  name: Postalytics API
  slug: postalytics-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/postalytics/security/postalytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postalytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.postalytics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.postalytics.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/postalytics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/postalytics
- group: company
  title: ''
  type: Blog
  url: https://www.postalytics.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.postalytics.com/direct-mail-pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.postalytics.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/postalytics
- group: commercial
  href: https://artifacts.apis.io/postalytics/plans/postalytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postalytics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/postalytics/rate-limits/postalytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postalytics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postalytics/finops/postalytics-finops.yml
  title: ''
  type: FinOps
  url: finops/postalytics-finops.yml
created: 2026-06-13
description: Postalytics is a direct mail automation platform with a REST API for creating and sending personalized postcards and letters with real-time mail tracking and analytics. The API enables programmatic campaign management for triggered drip campaigns and batch smart-send mailings, with supported SDKs in Python, Node.js, Rust, Java, Go, and C#.
finops:
- has_sources: false
  method: generated
  name: Postalytics Finops
  primary_unit: ''
  service_category: ''
  slug: postalytics-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/postalytics.png
jsonld:
- class_count: 21
  name: Postalytics Context
  property_count: 2
  slug: postalytics-context
layout: provider
modified: '2026-06-13'
name: Postalytics
nav: Providers
network: true
overview: 'Postalytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Direct Mail, Postcards, Letters, Mail Automation, and Print.


  The Postalytics catalog on APIs.io includes 1 JSON-LD context.


  Postalytics'' developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Postalytics Plans Pricing
  plan_count: 4
  slug: postalytics-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Postalytics Rate Limits
  slug: postalytics-rate-limits
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 24.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/postalytics/postalytics-2026-06-20T191950.png
security:
- kind: domain-security
  name: Postalytics Domain Security
  slug: postalytics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: postalytics
tags:
- Direct Mail
- Postcards
- Letters
- Mail Automation
- Print
- Tracking
- Analytics
website: https://www.postalytics.com/
---
