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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Heade.rs Agentic Access
  operation_count: 1
  slug: heade-rs-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://heade.rs
  baseurl_source: declared
  description: The Heade.rs API API from Heade.rs — 1 operation(s) for heade.rs api.
  name: Heade.rs Heade.rs API
  slug: heade-rs-heade-rs-api-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/heade-rs/agentic-access/heade-rs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heade-rs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/heade-rs/rules/heade-rs-rules.yml
  title: ''
  type: Spectral
  url: rules/heade-rs-rules.yml
- group: agent
  href: https://artifacts.apis.io/heade-rs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heade-rs/conformance/heade-rs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heade-rs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heade-rs/llms/heade-rs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heade-rs-llms.txt
- group: build
  href: https://artifacts.apis.io/heade-rs/mcp/heade-rs-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/heade-rs-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/heade-rs/mcp/heade-rs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heade-rs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/heade-rs/well-known/heade-rs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heade-rs-well-known.yml
- group: other
  href: https://artifacts.apis.io/heade-rs/hosts/heade-rs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heade-rs-hosts.yml
- group: other
  href: https://artifacts.apis.io/heade-rs/vendors/heade-rs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heade-rs-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seeARMS
- group: auth
  href: https://artifacts.apis.io/heade-rs/security/heade-rs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heade-rs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heade.rs/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://heade.rs/.well-known/agent-skills/index.json
created: '2026-11-11'
description: Heade.rs provides a free, fast, web‑based tool for looking up domain names, IP addresses, and autonomous system numbers. It returns hosting details, DNS records, registration data, email policies, TLS certificates, and network routing information. The service is built on Claude Code and runs on Cloudflare, offering a simple HTTP API that can be queried with curl or integrated into MCP clients without authentication.
image: https://heade.rs/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at heade.rs.
  name: Heade.rs MCP Server
  slug: heade-rs-mcp-yml
modified: '2026-11-11'
name: Heade.rs
nav: Providers
network: true
overview: 'Heade.rs publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Heade.rs API. Tagged areas include Company, DNS, IP, Networks, and Tool.


  The Heade.rs catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Heade.rs API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: heade-rs-rules
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 24.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 1.7
    discoverability: 85.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/heade-rs/heade-rs-2026-12-08T214019.png
security:
- kind: domain-security
  name: Heade.rs Domain Security
  slug: heade-rs-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: lookup
  slug: heade-rs-lookup-skill
  url: https://artifacts.apis.io/heade-rs/skills/heade-rs-lookup-skill.md
slug: heade-rs
tags:
- Company
- DNS
- IP
- Networks
- Tool
website: https://heade.rs/
---
