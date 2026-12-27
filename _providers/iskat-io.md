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
- description: 'Remote MCP server (streamable HTTP) for Russian-language web search for agents: hybrid retrieval, product prices and full page text, as described in the official MCP Registry entry io.iskat/webdex.'
  name: Iskat Webdex MCP Server
  slug: iskat-webdex-mcp
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/iskat-io/hosts/iskat-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/iskat-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/iskat-io/security/iskat-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iskat-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iskat.io/
coverage:
  checked: '2026-12-25'
  detail: Every path on iskat.io, including the MCP endpoint https://iskat.io/mcp that Iskat registered in the official MCP Registry in August 2026, returns an nginx 502 Bad Gateway, and the site TLS certificate expired on 2026-11-07, so the service appears to be offline with no other published developer surface.
  evidence:
  - status: 502
    url: https://iskat.io/
  - status: 502
    url: https://iskat.io/mcp
  - status: 502
    url: https://iskat.io/llms.txt
  - status: 502
    url: https://iskat.io/docs
  reason: defunct
  state: none
created: '2026-12-25'
description: Iskat (iskat.io) is a Russian-language web search service built for AI agents. Its only published developer surface is a remote Model Context Protocol server, io.iskat/webdex, listed in the official MCP Registry as offering hybrid retrieval, product prices and full page text over streamable HTTP at https://iskat.io/mcp. As of December 2026 the site and the MCP endpoint return an nginx 502 and the TLS certificate has expired, so the service appears to be offline.
layout: provider
modified: '2026-12-25'
name: Iskat
nav: Providers
network: true
overview: Iskat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Search, Web Search, MCP, and AI Agents.
random_paper: 1
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.4
  coverage:
    artifact_dirs: 6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Iskat Domain Security
  slug: iskat-io-domain-security
  summary_line: no transport/DNS hardening detected
slug: iskat-io
tags:
- Company
- Search
- Web Search
- MCP
- AI Agents
- Russian Language
website: https://iskat.io/
---
