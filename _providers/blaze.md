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
  href: https://artifacts.apis.io/blaze/hosts/blaze-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blaze-hosts.yml
- group: auth
  href: https://artifacts.apis.io/blaze/security/blaze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blaze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withblaze.app/
coverage:
  checked: '2026-12-11'
  detail: Unable to fetch any API documentation or contract; the provider's front door (https://withblaze.app/) is unreachable.
  evidence:
  - status: none
    url: https://withblaze.app/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Blaze is a startup focused on providing a powerful, developer-friendly platform for building, deploying, and scaling real-time data pipelines and event-driven applications. The company emphasizes simplicity, performance, and extensive integrations, aiming to help engineers accelerate product development and operational efficiency. While details are limited, the service appears to target modern cloud-native workloads and offers APIs for managing data streams, transformations, and monitoring. Blaze positions itself as a Y‑Combinator‑backed innovator in the data infrastructure space, seeking to empower developers with robust tooling and scalable architecture.
layout: provider
modified: '2026-12-10'
name: Blaze
nav: Providers
network: true
overview: Blaze is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Real-Time, and Y Combinator.
random_paper: 6
score:
  band: minimal
  composite: 1.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 1.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blaze Domain Security
  slug: blaze-domain-security
  summary_line: DNSSEC
slug: blaze
tags:
- Company
- Data
- Real-Time
- Y Combinator
website: https://withblaze.app/
---
