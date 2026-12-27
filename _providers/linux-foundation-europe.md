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
  href: https://artifacts.apis.io/linux-foundation-europe/plans/linux-foundation-europe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linux-foundation-europe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/linux-foundation-europe/rate-limits/linux-foundation-europe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linux-foundation-europe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linux-foundation-europe/finops/linux-foundation-europe-finops.yml
  title: ''
  type: FinOps
  url: finops/linux-foundation-europe-finops.yml
- group: auth
  href: https://artifacts.apis.io/linux-foundation-europe/security/linux-foundation-europe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linux-foundation-europe-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/linux-foundation-europe
- group: docs
  title: Linux Foundation Europe Documentation
  type: Documentation
  url: https://linuxfoundation.eu/projects
- group: build
  title: Linux Foundation Europe GitHub
  type: GitHubOrg
  url: https://github.com/lf-europe
created: '2026-03-16'
description: Linux Foundation Europe is a regional hub under the Linux Foundation for European open source projects, governance, and collaboration. It hosts OpenWallet Foundation, Servo, NeoNephos, and other projects, providing a European framework for open source innovation and digital sovereignty.
finops:
- has_sources: false
  method: generated
  name: Linux Foundation Europe Finops
  primary_unit: request
  service_category: API
  slug: linux-foundation-europe-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/linux-foundation-europe.png
layout: provider
modified: '2026-07-25'
name: Linux Foundation Europe
nav: Providers
network: true
overview: 'Linux Foundation Europe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Europe, Governance, Linux Foundation, and Open Source.


  Linux Foundation Europe''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: Linux Foundation Europe Plans Pricing
  plan_count: 3
  slug: linux-foundation-europe-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Linux Foundation Europe Rate Limits
  slug: linux-foundation-europe-rate-limits
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 8.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.77
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linux-foundation-europe/linux-foundation-europe-2026-06-20T184552.png
security:
- kind: domain-security
  name: Linux Foundation Europe Domain Security
  slug: linux-foundation-europe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linux-foundation-europe
tags:
- Europe
- Governance
- Linux Foundation
- Open Source
---
