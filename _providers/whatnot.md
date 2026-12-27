---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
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
- description: Limited partner-facing endpoints for inventory and order integration with Whatnot. Not a publicly documented developer API; access is contingent on Whatnot Seller approval and partnership.
  name: Whatnot Seller / Partner API
  slug: seller-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/whatnot/security/whatnot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatnot-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Whatnot-Inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whatnot-inc
- group: company
  title: ''
  type: Website
  url: https://www.whatnot.com/
- group: other
  title: ''
  type: Developer
  url: https://www.whatnot.com/sellers
- group: commercial
  href: https://artifacts.apis.io/whatnot/plans/whatnot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whatnot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whatnot/rate-limits/whatnot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whatnot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whatnot/finops/whatnot-finops.yml
  title: ''
  type: FinOps
  url: finops/whatnot-finops.yml
created: '2026-05-08'
description: Whatnot is a live-stream commerce marketplace focused on collectibles and resale categories. Whatnot offers limited public APIs for sellers/streamers and approved partners; integration is largely managed through the Whatnot Seller App and partner program rather than a self-serve developer portal.
finops:
- has_sources: true
  method: generated
  name: Whatnot Finops
  primary_unit: ''
  service_category: Marketplace
  slug: whatnot-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whatnot.png
layout: provider
modified: '2026-05-08'
name: Whatnot
nav: Providers
network: true
overview: Whatnot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Live Commerce, Collectibles, and Resale.
plans:
- name: Whatnot Plans Pricing
  plan_count: 1
  slug: whatnot-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Whatnot Rate Limits
  slug: whatnot-rate-limits
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 5.1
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/whatnot/whatnot-2026-06-20T201430.png
security:
- kind: domain-security
  name: Whatnot Domain Security
  slug: whatnot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: whatnot
tags:
- Marketplace
- Live Commerce
- Collectibles
- Resale
website: https://www.whatnot.com/
---
