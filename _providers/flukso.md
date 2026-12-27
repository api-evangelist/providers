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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/flukso/hosts/flukso-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flukso-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://flukso.net/user/register
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flukso
- group: auth
  href: https://artifacts.apis.io/flukso/security/flukso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flukso-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flukso.net/
- group: docs
  title: ''
  type: Documentation
  url: https://flukso.net/about
- group: docs
  title: ''
  type: APIReference
  url: https://flukso.net/dash
- group: company
  title: ''
  type: Blog
  url: https://flukso.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://flukso.net/shop
- group: operate
  title: ''
  type: Support
  url: https://flukso.net/forum
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI or other machine‑readable contract was found; attempts to fetch common spec URLs returned only redirects or HTML.
  evidence:
  - status: 302
    url: https://flukso.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Flukso provides rock-solid, non‑intrusive monitoring solutions for residential and commercial utilities. Their platform offers real‑time data access through an API, covering electricity, water, gas consumption and solar generation. Users can purchase Fluksometer sensors and integrate the data into custom applications, benefiting from offline capability, health checks, and multi‑utility support across the EU.
layout: provider
modified: '2026-11-16'
name: Flukso
nav: Providers
network: true
overview: 'Flukso is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Monitoring, IoT, and Utilities.


  Flukso''s developer surface includes signup flow, documentation, API reference, engineering blog, pricing, support, and 4 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 13.2
      score: 0.0
      weight: 0.15
    base: 10.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.83
  coverage:
    artifact_dirs: 12
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 35.7
    operational_transparency: 4.8
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flukso/flukso-2026-12-08T210129.png
security:
- kind: domain-security
  name: Flukso Domain Security
  slug: flukso-domain-security
  summary_line: TLSv1.2
slug: flukso
tags:
- Company
- Monitoring
- IoT
- Utilities
website: https://flukso.net/
---
