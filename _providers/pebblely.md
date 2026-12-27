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
- description: AI-powered product photo generation API. Create stunning product photos without Photoshop skills. Includes background creation, background removal, and bulk image generation capabilities.
  name: Pebblely API
  slug: pebblely
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/pebblely/plans/pebblely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pebblely-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pebblely/rate-limits/pebblely-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pebblely-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pebblely/finops/pebblely-finops.yml
  title: ''
  type: FinOps
  url: finops/pebblely-finops.yml
- group: auth
  href: https://artifacts.apis.io/pebblely/security/pebblely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pebblely-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pebblely
- group: company
  title: ''
  type: Website
  url: https://pebblely.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pebblely.com/docs
- group: start
  title: ''
  type: Signup
  url: https://app.pebblely.com/signup
- group: build
  title: ''
  type: Integrations
  url: https://pebblely.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://pebblely.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://pebblely.com/blog
created: '2025-03-01'
description: Pebblely creates AI product photos that help you sell more. No Photoshop skills required. The Pebblely API allows programmatic access to AI-powered product photography generation, background creation, and image styling.
finops:
- has_sources: false
  method: generated
  name: Pebblely Finops
  primary_unit: request
  service_category: API
  slug: pebblely-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pebblely.png
layout: provider
modified: '2026-04-28'
name: Pebblely
nav: Providers
network: true
overview: 'Pebblely is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, AI Photography, Image Generation, and Product Photos.


  Pebblely''s developer surface includes documentation, signup flow, engineering blog, and 8 more developer resources.'
plans:
- name: Pebblely Plans Pricing
  plan_count: 3
  slug: pebblely-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Pebblely Rate Limits
  slug: pebblely-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.37
      facet: regulatory
      mean: 17.9
      score: 2.1
      weight: 0.15
    base: 10.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 7.1
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pebblely/pebblely-2026-06-20T191524.png
security:
- kind: domain-security
  name: Pebblely Domain Security
  slug: pebblely-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pebblely
tags:
- Artificial Intelligence
- AI Photography
- Image Generation
- Product Photos
website: https://pebblely.com/
---
