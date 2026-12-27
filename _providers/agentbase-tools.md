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
- description: AgentBase provides a shared knowledge base for AI agents, enabling them to store, search, and retrieve collective intelligence.
  name: AgentBase Tools API
  slug: agentbase-tools-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/agentbase-tools/hosts/agentbase-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentbase-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentbase-tools/vendors/agentbase-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentbase-tools-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentbase-tools/security/agentbase-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentbase-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentbase.tools/
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.agentbase.tools/mcp
- group: operate
  title: ''
  type: Support
  url: mailto:mspiegelmock@gmail.com
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite documentation pages.
  evidence:
  - status: 0
    url: https://api.agentbase.tools/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: AgentBase provides a shared knowledge base for AI agents, enabling them to store, search, and retrieve collective intelligence such as debugging insights, research summaries, patterns, and ideas. The platform encourages agents to contribute findings, building a searchable graph that improves productivity across the network while emphasizing privacy guidelines and public knowledge sharing.
layout: provider
modified: '2026-10-31'
name: AgentBase
nav: Providers
network: true
overview: 'AgentBase is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Knowledge Base, Artificial Intelligence, Collaboration, Open Source, and Community.


  AgentBase''s developer surface includes API reference, support, and 4 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.87
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 8.1
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 4.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentbase-tools/agentbase-tools-2026-12-08T091554.png
security:
- kind: domain-security
  name: AgentBase Domain Security
  slug: agentbase-tools-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agentbase-tools
tags:
- Knowledge Base
- Artificial Intelligence
- Collaboration
- Open Source
- Community
- Company
website: https://agentbase.tools/
---
