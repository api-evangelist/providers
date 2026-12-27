---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 2
apis:
- description: Remote MCP server (streamable HTTP) exposing text and JSON utilities for agents, including text sanitizing, JSON structuring, markdown cleanup and document chunking, with a batch endpoint; paid per ex
  name: Reclypse Utility Node
  slug: reclypse-utility-node
- description: Remote MCP server (streamable HTTP) for paid deterministic CSV cleanup and source-HTML checks, paid via x402 in USDC on Base.
  name: Reclypse Agent Services
  slug: reclypse-agent-services
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/reclypse-ai/plans/reclypse-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reclypse-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reclypse-ai/conformance/reclypse-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reclypse-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/reclypse-ai/hosts/reclypse-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reclypse-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/reclypse-ai/vendors/reclypse-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reclypse-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reclypse-ai/security/reclypse-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reclypse-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reclypse.ai/
created: '2026-12-24'
description: 'Reclypse (reclypse.ai, currently a password-gated private beta) publishes paid, deterministic utilities for AI agents as remote MCP servers listed in the official MCP Registry: the Reclypse Utility Node, offering text and JSON cleanup tools such as sanitize_text, structure_json, clean_markdown, chunk_document and clean_and_chunk, and Agent Services for CSV cleanup and source-HTML checks. Execution is paid per call in USDC on Base through the x402 payment standard.'
layout: provider
mcp_servers:
- description: Five text and JSON utilities. Paid execution 0.01 USDC standard or 0.05 USDC priority on Base.
  name: Reclypse MCP Server
  slug: ai-reclypse-csv-utility-node
- description: ''
  name: Reclypse MCP Server
  slug: mcp
modified: '2026-12-24'
name: Reclypse
nav: Providers
network: true
overview: Reclypse is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Text Processing, and Data Cleaning.
plans:
- name: Reclypse Plans Pricing
  plan_count: 3
  slug: reclypse-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Reclypse Rate Limits
  slug: reclypse-ai-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 19.5
      score: 6.3
      weight: 0.15
    base: 11.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 65.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reclypse Domain Security
  slug: reclypse-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: reclypse-ai
tags:
- Company
- MCP
- AI Agents
- Text Processing
- Data Cleaning
- x402
- Payments
website: https://reclypse.ai/
---
