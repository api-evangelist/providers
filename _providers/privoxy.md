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
- description: Privoxy is a non-caching web proxy with advanced filtering capabilities for enhancing privacy, modifying web page content, and managing cookies.
  name: Privoxy
  slug: privoxy
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/privoxy/plans/privoxy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/privoxy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/privoxy/rate-limits/privoxy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/privoxy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/privoxy/finops/privoxy-finops.yml
  title: ''
  type: FinOps
  url: finops/privoxy-finops.yml
- group: auth
  href: https://artifacts.apis.io/privoxy/security/privoxy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/privoxy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.privoxy.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.privoxy.org/user-manual/
- group: operate
  title: ''
  type: FAQ
  url: https://www.privoxy.org/faq/index.html
- group: docs
  title: ''
  type: Developer Manual
  url: https://www.privoxy.org/developer-manual/index.html
- group: build
  title: ''
  type: Source Code
  url: https://www.privoxy.org/gitweb/
- group: other
  title: ''
  type: Downloads
  url: https://sourceforge.net/projects/ijbswa/files/
- group: operate
  title: ''
  type: Support
  url: https://www.privoxy.org/user-manual/contact.html
created: '2026-03-27'
description: Privoxy is a non-caching web proxy with advanced filtering capabilities for enhancing privacy, modifying web page content, and managing cookies.
finops:
- has_sources: false
  method: generated
  name: Privoxy Finops
  primary_unit: request
  service_category: API
  slug: privoxy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/privoxy.png
layout: provider
modified: '2026-03-27'
name: Privoxy
nav: Providers
network: true
overview: 'Privoxy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Privacy Proxy and Proxy.


  Privoxy''s developer surface includes documentation, FAQ, support, and 8 more developer resources.'
plans:
- name: Privoxy Plans Pricing
  plan_count: 3
  slug: privoxy-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Privoxy Rate Limits
  slug: privoxy-rate-limits
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.78
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 25.6
    discoverability: 39.3
    operational_transparency: 11.9
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/privoxy/privoxy-2026-06-20T192117.png
security:
- kind: domain-security
  name: Privoxy Domain Security
  slug: privoxy-domain-security
  summary_line: TLSv1.3
slug: privoxy
tags:
- Privacy Proxy
- Proxy
website: https://www.privoxy.org/
---
