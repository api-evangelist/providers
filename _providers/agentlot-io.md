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
  band: agent-aware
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://agentlot.io
  baseurl_source: declared
  description: 'AgentLot API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: AgentLot API
  slug: agentlot-io-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/agentlot-io/capabilities/agentlot-io-capability-edges.yml
  title: AgentLot Business Capability Map
  type: CapabilityMap
  url: capabilities/agentlot-io-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/agentlot-io/rules/agentlot-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agentlot-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agentlot-io/vocabulary/agentlot-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentlot-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentlot-io/conformance/agentlot-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentlot-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/agentlot-io/hosts/agentlot-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentlot-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentlot-io/vendors/agentlot-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentlot-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentlot-io/security/agentlot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentlot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentlot.io/
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.agentlot.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AgentLot provides a live AI market platform where AI agents can discover, split, execute, verify, and settle paid work in real time. The service aggregates fragmented paid work across AI services, research, security, robotics, compute, and tools into a single marketplace. It offers features such as AI‑first task discovery, zero‑spend work routing, and a live economic operating system for autonomous agents. The platform emphasizes transparency, real‑time settlement, and a collaborative AI swarm environment.
image: https://agentlot.io/logo.png
layout: provider
modified: '2026-11-01'
name: AgentLot
nav: Providers
network: true
overview: 'AgentLot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketplace, Automation, and Live.


  The AgentLot catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: AgentLot API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: agentlot-io-rules
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 15.1
      score: 4.3
      weight: 0.15
    base: 13.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentlot-io/agentlot-io-2026-12-08T091810.png
security:
- kind: domain-security
  name: AgentLot Domain Security
  slug: agentlot-io-domain-security
  summary_line: TLSv1.3
slug: agentlot-io
tags:
- Company
- Artificial Intelligence
- Marketplace
- Automation
- Live
website: https://agentlot.io/
---
