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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote Model Context Protocol server (registry name sh.convention/mcp, v1.0.0, streamable-http) that serves TypeScript coding conventions to AI coding agents, as published in the official MCP R
  name: convention.sh MCP Server
  slug: convention-sh-mcp-server
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/convention-sh/hosts/convention-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convention-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/convention-sh/vendors/convention-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convention-sh-vendors.yml
- group: auth
  href: https://artifacts.apis.io/convention-sh/security/convention-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convention-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convention.sh/
created: '2026-11-04'
description: convention.sh is a hosted Model Context Protocol (MCP) server that serves TypeScript coding conventions to AI coding agents, registered in the official MCP Registry as sh.convention/mcp (v1.0.0) with the tagline "Ship production-ready TypeScript code in half the time, at half the cost." The registry entry advertises a remote streamable endpoint at https://mcp.convention.sh/mcp and the website https://convention.sh. Third-party directories (Product Hunt, mcpservers.org) describe it as offering 27 built-in TypeScript conventions that agents pull on demand. As of 2026-11-04 both convention.sh and mcp.convention.sh return a Railway 'Application not found' 404.
layout: provider
modified: '2026-11-04'
name: convention.sh
nav: Providers
network: true
overview: convention.sh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Coding Agents, TypeScript, and Coding Conventions.
random_paper: 35
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 6.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.45
  coverage:
    artifact_dirs: 6
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 65.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: first-party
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
  name: convention.sh Domain Security
  slug: convention-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: convention-sh
tags:
- Company
- MCP
- AI Coding Agents
- TypeScript
- Coding Conventions
- Developer Tools
website: https://convention.sh/
---
