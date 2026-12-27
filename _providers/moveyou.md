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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Our scaled based platform meets all your business requirements in the fields of mobility and energy. Explore the powerful solutions or consult one of our experts for advice. Together, we are building '
  name: MoveYou
  slug: moveyou
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/moveyou/plans/moveyou-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moveyou-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moveyou/rate-limits/moveyou-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moveyou-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moveyou/finops/moveyou-finops.yml
  title: ''
  type: FinOps
  url: finops/moveyou-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.moveyou.com/
- group: auth
  href: https://artifacts.apis.io/moveyou/security/moveyou-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moveyou-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moveyou/security/moveyou-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moveyou-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moveyou
- group: build
  title: ''
  type: Integrations
  url: https://moveyou.com/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://moveyou.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://moveyou.com/feed/
- group: other
  href: https://artifacts.apis.io/moveyou/compliance/moveyou-compliance.yml
  title: ''
  type: Attestations
  url: compliance/moveyou-compliance.yml
created: '2025-02-08'
description: Our scaled based platform meets all your business requirements in the fields of mobility and energy. Explore the powerful solutions or consult one of our experts for advice. Together, we are building a sustainable future for your organization.
finops:
- has_sources: false
  method: generated
  name: MoveYou Finops
  primary_unit: request
  service_category: API
  slug: moveyou-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moveyou.png
layout: provider
modified: '2026-04-28'
name: MoveYou
nav: Providers
network: true
overview: 'MoveYou is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Mobility, and Sustainability.


  MoveYou''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: MoveYou Plans Pricing
  plan_count: 3
  slug: moveyou-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: MoveYou Rate Limits
  slug: moveyou-rate-limits
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 13.2
      score: 4.8
      weight: 0.15
    base: 10.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.06
  coverage:
    artifact_dirs: 10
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
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moveyou/moveyou-2026-06-20T185834.png
security:
- kind: domain-security
  name: MoveYou Domain Security
  slug: moveyou-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: MoveYou Trust Center
  slug: moveyou-trust-center
  summary_line: ISO 27001, GDPR
slug: moveyou
tags:
- Energy
- Mobility
- Sustainability
website: https://www.moveyou.com/
---
