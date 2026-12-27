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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Contivo 精算师：《精算制度汇编5.0》225份中国保险监管文件的检索与原文服务：按关键词返回相关文件、要点、关键数字、发文字号与效力状态。
  name: Contivo Actuary MCP
  slug: contivo-actuary-mcp
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/contivo-actuary/capabilities/contivo-actuary-capability-edges.yml
  title: Contivo Actuary Business Capability Map
  type: CapabilityMap
  url: capabilities/contivo-actuary-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/contivo-actuary/llms/contivo-actuary-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contivo-actuary-llms.txt
- group: agent
  href: https://artifacts.apis.io/contivo-actuary/mcp/contivo-actuary-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/contivo-actuary-mcp.yml
- group: other
  href: https://artifacts.apis.io/contivo-actuary/hosts/contivo-actuary-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contivo-actuary-hosts.yml
- group: other
  href: https://artifacts.apis.io/contivo-actuary/vendors/contivo-actuary-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contivo-actuary-vendors.yml
- group: auth
  href: https://artifacts.apis.io/contivo-actuary/security/contivo-actuary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contivo-actuary-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://contivo-actuary.supersubject.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://contivo-actuary.supersubject.ai/server.json
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found; only an MCP endpoint is documented.
  evidence:
  - status: 200
    url: https://contivo-actuary.supersubject.ai/server.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Contivo Actuary provides a Machine-Callable Platform (MCP) that streams access to a curated knowledge base of 225 Chinese insurance‑regulation documents, including actuarial rules, product development guidelines, negative lists, solvency standards, and investment‑management policies. The service is unauthenticated, read‑only, and integrates with AI assistants such as Claude, Cursor, Codex, Kimi, Zhipu, Dify, Kouzi, and WorkBuddy, enabling one‑line configuration for rapid retrieval of regulatory content.
json_schemas:
- name: PostV1AgentsConnectRequest
  property_count: 3
  slug: contivo-actuary-post-v1-agents-connect-request
jsonld:
- class_count: 1
  name: Contivo Actuary Context
  property_count: 3
  slug: contivo-actuary-context
layout: provider
mcp_servers:
- description: Remote MCP server at contivo-actuary.supersubject.ai.
  name: Contivo Actuary MCP Server
  slug: contivo-actuary-mcp-yml
modified: '2026-12-04'
name: Contivo Actuary
nav: Providers
network: true
overview: 'Contivo Actuary is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Regulations, Actuarial, and Knowledge Base.


  The Contivo Actuary catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Contivo Actuary''s developer surface includes documentation and 7 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Contivo Actuary API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: contivo-actuary-rules
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 16.6
      score: 5.2
      weight: 0.15
    base: 12.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 9.9
    developer_ergonomics: 9.3
    discoverability: 63.3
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
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Contivo Actuary Domain Security
  slug: contivo-actuary-domain-security
  summary_line: TLSv1.3 · DMARC
slug: contivo-actuary
tags:
- Company
- Insurance
- Regulations
- Actuarial
- Knowledge Base
website: https://contivo-actuary.supersubject.ai/
---
