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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Streamable HTTP MCP endpoint providing I‑Ching and Tarot divination readings.
  name: Contivo Oracle MCP
  slug: contivo-oracle-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/contivo-oracle/mcp/contivo-oracle-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/contivo-oracle-mcp.yml
- group: agent
  href: https://artifacts.apis.io/contivo-oracle/well-known/contivo-oracle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contivo-oracle-well-known.yml
- group: other
  href: https://artifacts.apis.io/contivo-oracle/hosts/contivo-oracle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contivo-oracle-hosts.yml
- group: other
  href: https://artifacts.apis.io/contivo-oracle/vendors/contivo-oracle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contivo-oracle-vendors.yml
- group: auth
  href: https://artifacts.apis.io/contivo-oracle/security/contivo-oracle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contivo-oracle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://contivo-oracle.supersubject.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://contivo-oracle.supersubject.ai/server.json
coverage:
  checked: '2026-12-04'
  detail: Documentation page renders via JavaScript and provides no machine‑readable spec.
  evidence:
  - status: 200
    url: https://contivo-oracle.supersubject.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Contivo Oracle provides a source‑first I‑Ching and Rider‑Waite tarot divination service via a streamable HTTP MCP endpoint. The service returns deterministic readings of the 64 hexagrams and 384 lines, accompanied by bilingual classical source texts. It is hosted at contivo‑oracle.supersubject.ai and the codebase is open‑source on GitHub, offering both an iOS app and a public Worker backend. The platform emphasizes reflection over prediction, delivering up to 30 readings per day per anonymous caller.
image: https://yarrow.pages.dev/r/assets/short_ready_trial_og_en_v2.png
json_schemas:
- name: PostV1AgentsConnectRequest
  property_count: 3
  slug: contivo-oracle-post-v1-agents-connect-request
jsonld:
- class_count: 1
  name: Contivo Oracle Context
  property_count: 3
  slug: contivo-oracle-context
layout: provider
mcp_servers:
- description: Remote MCP server at contivo-oracle.supersubject.ai.
  name: Contivo Oracle MCP Server
  slug: contivo-oracle-mcp-yml
modified: '2026-12-04'
name: Contivo Oracle
nav: Providers
network: true
overview: 'Contivo Oracle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Divination, iching, Tarot, Oracle, and Open Source.


  The Contivo Oracle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Contivo Oracle''s developer surface includes documentation and 6 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Contivo Oracle API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: contivo-oracle-rules
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 12.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 9.9
    developer_ergonomics: 9.3
    discoverability: 60.0
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Contivo Oracle Domain Security
  slug: contivo-oracle-domain-security
  summary_line: TLSv1.3 · DMARC
slug: contivo-oracle
tags:
- Divination
- iching
- Tarot
- Oracle
- Open Source
website: https://contivo-oracle.supersubject.ai/
---
