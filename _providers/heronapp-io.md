---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
- description: Remote streamable-http MCP server exposing Heron's agent-security tools (skill scan, MCP server scan, agent red-team, prompt inspection, agent posture, token scan, agent identity, trust index, attesta
  name: Heron MCP Server
  slug: heron-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/heronapp-io/plans/heronapp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heronapp-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/heronapp-io/hosts/heronapp-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/heronapp-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/heronapp-io/security/heronapp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heronapp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heronapp.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heronsec
created: '2026-12-25'
description: 'Heron (heronapp.io, operated under İçerikçi Medya) publishes free, wallet-signed 0-100 security and trust scores for what an AI agent runs and reads: SKILL.md agent skills, MCP servers (tool-poisoning and prompt-injection checks), an agent''s system prompt under red-team, runtime inspection of untrusted text, token contracts, and a combined agent posture score. It ships a remote MCP server listed in the official MCP registry as io.heronapp/heron and an open-source stdio client on GitHub. On 2026-12-25 heronapp.io did not resolve in DNS, so the hosted surface could not be reached.'
layout: provider
mcp_servers:
- description: 'Signed security scores for what an AI agent runs and reads: skills, MCP servers, prompts, tokens.'
  name: Heron MCP server
  slug: heron-mcp-server
modified: '2026-12-25'
name: Heron
nav: Providers
network: true
overview: Heron is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Security, MCP, and Prompt Injection.
plans:
- name: Heron Plans Pricing
  plan_count: 1
  slug: heronapp-io-plans-pricing
random_paper: 2
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 10.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.68
  coverage:
    artifact_dirs: 7
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 65.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Heron Domain Security
  slug: heronapp-io-domain-security
  summary_line: DMARC
slug: heronapp-io
tags:
- Company
- AI Agents
- Agent Security
- MCP
- Prompt Injection
- Security
website: https://heronapp.io/
---
