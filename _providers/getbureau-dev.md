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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 9.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/getbureau-dev/llms/getbureau-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getbureau-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/getbureau-dev/mcp/getbureau-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getbureau-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getbureau-dev/well-known/getbureau-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getbureau-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/getbureau-dev/hosts/getbureau-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getbureau-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/getbureau-dev/vendors/getbureau-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getbureau-dev-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getbureau.dev/privacy
- group: auth
  href: https://artifacts.apis.io/getbureau-dev/security/getbureau-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getbureau-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getbureau.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.getbureau.dev/inside
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/mahoudeau/bureau
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mahoudeau
coverage:
  checked: '2026-11-09'
  detail: No machine‑readable API specification was found on any host.
  evidence:
  - status: DNS error
    url: https://api.getbureau.dev/
  - status: 405
    url: https://getbureau.dev/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Bureau is an open-source, self‑hosted AI operating system that provides a dedicated office for AI agents. It briefs agents before each task, stores what they learn, and offers a mission queue with leases, a critic, and a review gate. The platform works with Claude Code, Codex, any HTTP client, and chat apps over MCP, enabling agents to improve over time while giving developers full control over data and deployment.
image: https://www.getbureau.dev/og.png?v=a3db9f8e
layout: provider
mcp_servers:
- description: Remote MCP server at www.getbureau.dev.
  name: Bureau MCP Server
  slug: getbureau-dev-mcp-yml
modified: '2026-11-09'
name: Bureau
nav: Providers
network: true
overview: 'Bureau is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Open Source, Self-Hosted, Automation, and Agents.


  Bureau''s developer surface includes documentation and 10 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 10.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 8.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getbureau-dev/getbureau-dev-2026-12-08T212009.png
security:
- kind: domain-security
  name: Bureau Domain Security
  slug: getbureau-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getbureau-dev
tags:
- Artificial Intelligence
- Open Source
- Self-Hosted
- Automation
- Agents
website: https://www.getbureau.dev/
---
