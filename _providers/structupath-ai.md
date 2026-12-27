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
- description: MCP-native automation tools for structural steel, providing 14 live tools callable via AI agents.
  name: StructuPath MCP
  slug: structupath-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/structupath-ai/llms/structupath-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/structupath-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/structupath-ai/hosts/structupath-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/structupath-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/structupath-ai/vendors/structupath-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/structupath-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StructuPath
- group: auth
  href: https://artifacts.apis.io/structupath-ai/security/structupath-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/structupath-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.structupath.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.structupath.ai/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.structupath.ai/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/structupath
- group: company
  title: ''
  type: Twitter
  url: https://x.com/StructuPath
created: '2026-11-25'
description: StructuPath builds MCP-native automation tools for structural steel fabrication and construction. Founded by a working fabricator in Denver, Colorado, the company offers open‑source steel‑estimating software, consulting, and a suite of free AI‑callable tools for takeoffs, beam sizing, and more. Their platform integrates with Claude, ChatGPT and custom agents, providing real‑world production‑grade utilities for the steel industry.
image: https://www.structupath.ai/opengraph-image?1a6f3b46d57669ae
layout: provider
modified: '2026-11-25'
name: StructuPath
nav: Providers
network: true
overview: 'StructuPath is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Construction, Steel, Automation, and Tools.


  StructuPath''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 9.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StructuPath Domain Security
  slug: structupath-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: structupath-ai
tags:
- Artificial Intelligence
- Construction
- Steel
- Automation
- Tools
- Open Source
website: https://www.structupath.ai/
---
