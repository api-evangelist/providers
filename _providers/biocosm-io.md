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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote streamable-HTTP MCP server for querying BioCosm''s biotech knowledge graph: search nodes by name, gene symbol, target, therapeutic area or company; fetch node details, writeups, PoS estimates, f'
  name: BioCosm MCP Server
  slug: biocosm-mcp-server
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/biocosm-io/hosts/biocosm-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/biocosm-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/biocosm-io/vendors/biocosm-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/biocosm-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/biocosm-io/security/biocosm-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biocosm-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biocosm.io/
created: '2026-12-24'
description: BioCosm is an AI-generated biotech intelligence service for AI agents, exposing drugs, gene targets, diagnostics, pipeline compounds, clinical-trial outcomes, revenue and probability-of-success (PoS) estimates, plus analytical writeups with citations, through a public remote Model Context Protocol (MCP) server. The server states that its data is automatically generated, may be incomplete or wrong, and is not investment or medical advice.
layout: provider
mcp_servers:
- description: Remote MCP server at biocosm-mcp.fly.dev over streamable HTTP; 13 tools listed.
  name: BioCosm
  slug: biocosm
modified: '2026-12-24'
name: BioCosm
nav: Providers
network: true
overview: BioCosm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Clinical Trials, and Life Sciences.
plans:
- name: BioCosm Plans Pricing
  plan_count: 0
  slug: biocosm-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: BioCosm Rate Limits
  slug: biocosm-io-rate-limits
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 6.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 65.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BioCosm Domain Security
  slug: biocosm-io-domain-security
  summary_line: TLSv1.3
slug: biocosm-io
tags:
- Company
- Biotechnology
- Drug Discovery
- Clinical Trials
- Life Sciences
- MCP
- Artificial Intelligence
- Pharmaceuticals
website: https://biocosm.io/
---
