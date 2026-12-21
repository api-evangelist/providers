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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Proxyman is a modern, native macOS app for HTTP/HTTPS debugging proxy with advanced features for API development and testing.
  name: Proxyman
  slug: proxyman
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/proxyman/plans/proxyman-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proxyman-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/proxyman/rate-limits/proxyman-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proxyman-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/proxyman/finops/proxyman-finops.yml
  title: ''
  type: FinOps
  url: finops/proxyman-finops.yml
- group: auth
  href: https://artifacts.apis.io/proxyman/security/proxyman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxyman-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/proxyman
- group: company
  title: ''
  type: Website
  url: https://proxyman.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.proxyman.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nicklama
- group: company
  title: ''
  type: Blog
  url: https://proxyman.com/rss.xml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://proxyman.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-27'
description: Proxyman is a modern, native macOS app for HTTP/HTTPS debugging proxy with advanced features for API development and testing.
finops:
- has_sources: false
  method: generated
  name: Proxyman Finops
  primary_unit: request
  service_category: API
  slug: proxyman-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/proxyman.png
layout: provider
modified: '2026-04-28'
name: Proxyman
nav: Providers
network: true
overview: 'Proxyman is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Debugging Proxy and Proxy.


  Proxyman''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Proxyman Plans Pricing
  plan_count: 3
  slug: proxyman-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Proxyman Rate Limits
  slug: proxyman-rate-limits
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 11.9
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proxyman/proxyman-2026-06-20T192227.png
security:
- kind: domain-security
  name: Proxyman Domain Security
  slug: proxyman-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proxyman
tags:
- Debugging Proxy
- Proxy
website: https://proxyman.io/
---
