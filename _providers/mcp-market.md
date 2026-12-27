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
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Marketplace API for discovering and comparing MCP servers, providing listings, rankings, and server details.
  name: MCP Market API
  slug: mcp-market-api-2
- baseURL: https://gw.mcp.market
  baseurl_source: declared
  description: 'MCP Market API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MCP Market API
  slug: mcp-market-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/mcp-market/rules/mcp-market-rules.yml
  title: ''
  type: Spectral
  url: rules/mcp-market-rules.yml
- group: design
  href: https://artifacts.apis.io/mcp-market/vocabulary/mcp-market-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcp-market-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mcp-market/conformance/mcp-market-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcp-market-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcp-market/llms/mcp-market-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcp-market-llms.txt
- group: other
  href: https://artifacts.apis.io/mcp-market/hosts/mcp-market-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcp-market-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcp-market/vendors/mcp-market-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcp-market-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://mcp.market/best/security
- group: company
  title: ''
  type: Newsroom
  url: https://mcp.market/best/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Reload
- group: docs
  title: ''
  type: Documentation
  url: https://docs.github.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.market/stacks/developer
- group: auth
  href: https://artifacts.apis.io/mcp-market/security/mcp-market-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcp-market-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcp.market/
coverage:
  checked: '2026-11-18'
  detail: The website is a Next.js app with JavaScript‑rendered content; no machine‑readable OpenAPI spec was found despite probing common paths.
  evidence:
  - status: 404
    url: https://mcp.market/openapi.json
  - status: 404
    url: https://mcp.market/openapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MCP Market is a curated marketplace for Model Context Protocol (MCP) servers, providing safety grades, user reviews, and detailed comparisons. It helps developers discover, evaluate, and integrate MCP servers for AI agents, offering rankings, research, and tools to ensure secure and reliable deployments across platforms.
image: https://mcp.market/og.png
layout: provider
modified: '2026-11-18'
name: MCP Market
nav: Providers
network: true
overview: 'MCP Market is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Server Registry, AI Agents, and Developer Tools.


  The MCP Market catalog on APIs.io includes 1 Spectral governance ruleset.


  MCP Market''s developer surface includes documentation and 12 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: MCP Market API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: mcp-market-rules
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 16.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.41
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 16.4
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
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcp-market/mcp-market-2026-12-08T230417.png
security:
- kind: domain-security
  name: MCP Market Domain Security
  slug: mcp-market-domain-security
  summary_line: TLSv1.3
slug: mcp-market
tags:
- Marketplace
- Server Registry
- AI Agents
- Developer Tools
website: https://mcp.market/
---
