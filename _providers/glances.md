---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/glances/hosts/glances-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glances-hosts.yml
- group: other
  href: https://artifacts.apis.io/glances/vendors/glances-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glances-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://nicolargo.github.io/glances
coverage:
  checked: '2026-10-28'
  detail: The provider's website does not expose any machine‑readable API specification.
  evidence:
  - status: 404
    url: https://glances.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Glances is an open‑source, cross‑platform system monitoring tool written in Python. It provides a curses‑based interface, a web UI, and a RESTful JSON API (plus XML‑RPC) that can be used to retrieve real‑time metrics such as CPU, memory, load, disk I/O, network, sensors, containers and more. The tool runs on Linux, BSD, macOS and Windows, and can export data to various back‑ends like InfluxDB, Elasticsearch, RabbitMQ, and Grafana. It is actively maintained by the community and documented at Read the Docs.
layout: provider
modified: '2026-10-28'
name: Glances
nav: Providers
network: true
overview: Glances is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Monitoring, Open Source, Python, and Cross-Platform.
random_paper: 13
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glances/glances-2026-11-03T132837.png
slug: glances
tags:
- Company
- Monitoring
- Open Source
- Python
- Cross-Platform
website: https://nicolargo.github.io/glances
---
