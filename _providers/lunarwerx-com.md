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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lunarwerx-com/llms/lunarwerx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lunarwerx-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lunarwerx-com/mcp/lunarwerx-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lunarwerx-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/lunarwerx-com/hosts/lunarwerx-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lunarwerx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lunarwerx-com/vendors/lunarwerx-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lunarwerx-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lunarwerx.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lunarwerx.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LunarWerxs
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/LunarWerxs/SageThumbs-2k/releases/latest
- group: auth
  href: https://artifacts.apis.io/lunarwerx-com/security/lunarwerx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lunarwerx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lunarwerx.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lunarwerxs/connections-ai
coverage:
  checked: '2026-11-17'
  detail: LunarWerx provides no public API contracts or developer documentation.
  evidence:
  - status: 200
    url: https://lunarwerx.com
  reason: not-a-software-company
  state: none
created: '2026-11-17'
description: LunarWerx is an independent software studio that builds and operates its own suite of free, open‑source tools and utilities for developers, AI agents, and everyday users. It offers a public, no‑auth MCP server, a collection of desktop and web apps ranging from media management to AI‑assisted workflows, and maintains an active Discord community. All products are self‑hosted or run locally, emphasizing privacy and extensibility.
image: https://lunarwerx.com/logowhite.webp
layout: provider
mcp_servers:
- description: Remote MCP server at lunarwerx.com.
  name: LunarWerx MCP Server
  slug: lunarwerx-com-mcp-yml
modified: '2026-11-17'
name: LunarWerx
nav: Providers
network: true
overview: 'LunarWerx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Desktop Utilities, Developer Tools, AI Tooling, Media Server Tools, and Mobile App.


  LunarWerx''s developer surface includes changelog and 10 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 12.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 58.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lunarwerx-com/lunarwerx-com-2026-12-08T225535.png
security:
- kind: domain-security
  name: LunarWerx Domain Security
  slug: lunarwerx-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lunarwerx-com
tags:
- Desktop Utilities
- Developer Tools
- AI Tooling
- Media Server Tools
- Mobile App
- Software Studio
website: https://lunarwerx.com/
---
