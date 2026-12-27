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
    agent_skills: documented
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
  score: 7.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/rfsrisk-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rfsrisk-ai/llms/rfsrisk-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rfsrisk-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/rfsrisk-ai/mcp/rfsrisk-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rfsrisk-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rfsrisk-ai/well-known/rfsrisk-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rfsrisk-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rfsrisk-ai/hosts/rfsrisk-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rfsrisk-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rfsrisk-ai/vendors/rfsrisk-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rfsrisk-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rfsrisk-ai/security/rfsrisk-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rfsrisk-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rfsrisk.ai/
coverage:
  checked: '2026-11-23'
  detail: The provider offers a restricted DeFi risk platform with no publicly documented API.
  evidence:
  - status: 200
    url: https://rfsrisk.ai/
  reason: tenant-only
  state: none
created: '2026-11-23'
description: RFS Consulting Global LLC provides an Institutional DeFi Risk Intelligence Platform that offers proprietary risk intelligence, real‑time on‑chain data, and supervisory tools for institutional investors. The platform monitors decentralized finance protocols, tokenized funds, stablecoins and digital assets, delivering hourly risk scores, key risk indicators, and compliance insights. Access is restricted to credentialed participants, and the service includes dashboards, analytics, and a regulatory intelligence framework.
layout: provider
mcp_servers:
- description: Remote MCP server at syri.rfsrisk.ai.
  name: RFS Consulting Global LLC MCP Server
  slug: rfsrisk-ai-mcp-yml
modified: '2026-11-23'
name: RFS Consulting Global LLC
nav: Providers
network: true
overview: RFS Consulting Global LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Risk Intelligence, Institutional, Cryptocurrency, and Analytics.
random_paper: 19
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 5.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 1.7
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RFS Consulting Global LLC Domain Security
  slug: rfsrisk-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: get-score
  slug: rfsrisk-ai-get-score
  url: https://artifacts.apis.io/rfsrisk-ai/skills/rfsrisk-ai-get-score.md
slug: rfsrisk-ai
tags:
- DeFi
- Risk Intelligence
- Institutional
- Cryptocurrency
- Analytics
website: https://rfsrisk.ai/
---
