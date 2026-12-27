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
- description: API for Canopus Networks observability platform (no public documentation found)
  name: Canopus Networks API
  slug: canopus-networks-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/canopus-networks/hosts/canopus-networks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/canopus-networks-hosts.yml
- group: auth
  href: https://artifacts.apis.io/canopus-networks/security/canopus-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canopus-networks-domain-security.yml
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI or other machine‑readable contract discovered despite probing common spec URLs on the provider's site.
  evidence:
  - status: 404
    url: https://www.canopusai.com/openapi.json
  - status: 404
    url: https://www.canopusai.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Canopus Networks provides an AI‑native network observability platform that combines real‑time telemetry, eBPF‑based packet inspection, and large‑language‑model analysis to help university and enterprise teams understand traffic, detect anomalies, and answer operational questions. The solution offers passive taps, specialist AI agents, and a unified dashboard for visibility across campus, cloud, and 5G environments. Headquartered in North Sydney, Australia, the company serves education and enterprise customers with a focus on security, cost‑optimization, and AI‑driven insights.
layout: provider
modified: '2026-11-29'
name: Canopus Networks
nav: Providers
network: true
overview: Canopus Networks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Network Observability, Artificial Intelligence, Education, Enterprise, and Security.
random_paper: 19
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.14
      facet: regulatory
      mean: 18.4
      score: 4.1
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.22
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Canopus Networks Domain Security
  slug: canopus-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: canopus-networks
tags:
- Network Observability
- Artificial Intelligence
- Education
- Enterprise
- Security
---
