---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    markdown_negotiation: true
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
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST APIs for the full embedded insurance lifecycle including quoting, rating, binding, policy management, claims intake through settlement, premium payments (card, ACH, bank rail, escrow), and compli
  name: Sure Platform API
  slug: sure-platform-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/sure/security/sure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sureapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.sureapp.com/solutions/platform/apis
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sureapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sure-insurance
- group: company
  title: ''
  type: Blog
  url: https://www.sureapp.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sureapp.com/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sureapp.com/solutions/platform/apis
- group: other
  title: ''
  type: X
  url: https://x.com/surehq
- group: commercial
  href: https://artifacts.apis.io/sure/plans/sure-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sure-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sure/rate-limits/sure-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sure-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sure/finops/sure-finops.yml
  title: ''
  type: FinOps
  url: finops/sure-finops.yml
created: '2026-06-13'
description: Sure is an embedded insurance platform providing purpose-built REST APIs for distributing insurance products through digital channels. The platform enables brands, carriers, MGAs, and marketplaces to build, launch, and scale digital insurance programs covering quoting, binding, policy management, claims processing, payments, and compliance workflows across all 50 US states.
finops:
- has_sources: false
  method: generated
  name: Sure Finops
  primary_unit: ''
  service_category: ''
  slug: sure-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sure.png
layout: provider
modified: '2026-06-13'
name: Sure
nav: Providers
network: true
overview: 'Sure is listed with 1 API on the [APIs.io](https://apis.io/) network: Platform API. Tagged areas include Insurance, Embedded Insurance, Insurtech, Policy Management, and Claims.


  Sure''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Sure Plans Pricing
  plan_count: 2
  slug: sure-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Sure Rate Limits
  slug: sure-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 20.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sure/sure-2026-06-20T194803.png
security:
- kind: domain-security
  name: Sure Domain Security
  slug: sure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sure
tags:
- Insurance
- Embedded Insurance
- Insurtech
- Policy Management
- Claims
- Payments
- Compliance
website: https://www.sureapp.com
---
