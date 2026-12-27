---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Geocoding, autocomplete, reverse geocoding, and routing services as described on the pricing page.
  name: LatLong Maps API
  slug: latlong-maps-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/latlong-ai/hosts/latlong-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/latlong-ai-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://latlong.ai/maps/playground
- group: auth
  href: https://artifacts.apis.io/latlong-ai/security/latlong-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latlong-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://latlong.ai/
- group: company
  title: ''
  type: Blog
  url: https://latlong.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://latlong.ai/pricing
- group: operate
  title: ''
  type: Contact
  url: https://latlong.ai/about/contact
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on api.latlong.ai despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.latlong.ai/openapi.json
  - status: 0
    url: https://api.latlong.ai/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: LatLong AI provides geospatial products—including mapping infrastructure, a no‑code analytics engine, and field‑operations software—for organizations that need location‑based insights. Its offerings serve automobile OEMs and dealers, banks and insurers, and logistics companies for tasks such as territory planning, site selection, white‑space analysis, marketing and field data capture.
image: https://latlong.ai/opengraph-image?7f75ff8029ebfa39
layout: provider
modified: '2026-11-14'
name: LatLong AI
nav: Providers
network: true
overview: 'LatLong AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mapping, Analytics, Automobile, BFSI, and Logistics.


  LatLong AI''s developer surface includes sandbox, engineering blog, pricing, and 4 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/latlong-ai/latlong-ai-2026-12-08T224010.png
security:
- kind: domain-security
  name: LatLong AI Domain Security
  slug: latlong-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: latlong-ai
tags:
- Mapping
- Analytics
- Automobile
- BFSI
- Logistics
website: https://latlong.ai/
---
