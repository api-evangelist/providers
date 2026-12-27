---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides worldwide elevation data via a simple GET endpoint. Free tier allows limited requests per IP; paid plans increase limits and throughput.
  name: Elevation API
  slug: elevation-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/open-elevation/rate-limits/open-elevation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-elevation-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/open-elevation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/open-elevation/hosts/open-elevation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-elevation-hosts.yml
- group: other
  href: https://artifacts.apis.io/open-elevation/vendors/open-elevation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/open-elevation-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Jorl17/open-elevation/blob/master/docs/host-your-own.md
- group: auth
  href: https://artifacts.apis.io/open-elevation/security/open-elevation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-elevation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://open-elevation.com/
- group: commercial
  href: https://artifacts.apis.io/open-elevation/terms/open-elevation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/open-elevation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/open-elevation/privacy/open-elevation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/open-elevation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/open-elevation/eligibility/open-elevation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/open-elevation-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/open-elevation/data-license/open-elevation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/open-elevation-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Open‑Elevation provides a public GET endpoint at https://api.open-elevation.com/api/v1/lookup but no machine‑readable OpenAPI or other spec is published.
  evidence:
  - status: 404
    url: https://api.open-elevation.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Open-Elevation provides a free, open-source elevation API that offers worldwide elevation data derived from NASA/USGS SRTM datasets. Users can query elevations via simple HTTP GET requests without needing an API key for modest usage, while paid plans grant higher limits and faster throughput. The service is hosted publicly at open-elevation.com and also offers self-hosted Docker images for private deployments. It aims to be an easy-to-use alternative to commercial elevation services.
image: https://open-elevation.com/images/logo.svg
layout: provider
modified: '2026-10-28'
name: Open-Elevation
nav: Providers
network: true
overview: 'Open-Elevation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Elevation, Geospatial, Open Source, and Free.


  Open-Elevation''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: Open-Elevation Plans Pricing
  plan_count: 4
  slug: open-elevation-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Open-Elevation Rate Limits
  slug: open-elevation-rate-limits
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 29.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.65
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 26.0
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 28.6
  provenance:
    conformance: unknown
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/open-elevation/open-elevation-2026-11-03T140627.png
security:
- kind: authentication
  name: Open-Elevation Authentication
  slug: open-elevation-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Open-Elevation Domain Security
  slug: open-elevation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: open-elevation
tags:
- Company
- Elevation
- Geospatial
- Open Source
- Free
website: https://open-elevation.com/
---
