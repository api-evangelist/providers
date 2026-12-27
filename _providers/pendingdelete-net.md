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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PendingDelete.net Agentic Access
  operation_count: 1
  slug: pendingdelete-net-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://mcp.pendingdelete.net
  baseurl_source: declared
  description: Remote Model Context Protocol server (JSON-RPC 2.0 over streamable HTTP, no key, rate-limited) exposing search_domains, to search names in pending delete or released and not re-registered with filters
  name: PendingDelete.net MCP Server
  slug: pendingdeletenet-mcp-api
- description: Public, keyless static JSON and CSV datasets of daily domain drop lists. An index document at /datasets/index.json lists the tracked TLDs, the available lists, columns and metrics, and per-TLD list fi
  name: PendingDelete.net Drop List Datasets
  slug: pendingdeletenet-rest-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/pendingdelete-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/pendingdelete-net/agentic-access/pendingdelete-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pendingdelete-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pendingdelete-net/rules/pendingdelete-net-rules.yml
  title: ''
  type: Spectral
  url: rules/pendingdelete-net-rules.yml
- group: design
  href: https://artifacts.apis.io/pendingdelete-net/errors/pendingdelete-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pendingdelete-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pendingdelete-net/conformance/pendingdelete-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pendingdelete-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pendingdelete-net/llms/pendingdelete-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pendingdelete-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/pendingdelete-net/mcp/pendingdelete-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pendingdelete-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pendingdelete-net/well-known/pendingdelete-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pendingdelete-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/pendingdelete-net/hosts/pendingdelete-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pendingdelete-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/pendingdelete-net/vendors/pendingdelete-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pendingdelete-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pendingdelete-net/security/pendingdelete-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pendingdelete-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pendingdelete.net
- group: docs
  title: ''
  type: Documentation
  url: https://pendingdelete.net/datasets
- group: company
  title: ''
  type: Blog
  url: https://pendingdelete.net/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pendingdelete.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pendingdelete.net/privacy
created: '2026-12-02'
description: Pending Delete provides a free JSON index of daily domain drop lists, covering domains in pending delete across .com, .net, .org and over a thousand other extensions. The service confirms drop times against each registry and offers downloadable daily lists, enabling users to monitor domain redemption, pending delete status, or availability. It aims to simplify domain lifecycle tracking for developers, investors, and domain enthusiasts, offering a simple API for programmatic access to up‑to‑date drop data, supporting integration into monitoring tools, research pipelines, and domain investment workflows.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pendingdelete.net; 2 tools listed.
  name: PendingDelete.net MCP Server
  slug: pendingdelete-net-mcp-yml
modified: '2026-12-06'
name: PendingDelete.net
nav: Providers
network: true
overview: 'PendingDelete.net publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including MCP Server, and 1 more. Tagged areas include Domain, Data, Free, and Monitoring.


  The PendingDelete.net catalog on APIs.io includes 1 Spectral governance ruleset.


  PendingDelete.net''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: PendingDelete.net API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: pendingdelete-net-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.46
  coverage:
    artifact_dirs: 20
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 51.9
    developer_ergonomics: 17.9
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PendingDelete.net Domain Security
  slug: pendingdelete-net-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pendingdelete-net
tags:
- Domain
- Data
- Free
- Monitoring
website: https://pendingdelete.net
---
