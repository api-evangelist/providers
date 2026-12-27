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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: WebMCP Tool Agentic Access
  operation_count: 1
  slug: webmcp-tool-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://webmcp-tool.com
  baseurl_source: declared
  description: The Scan API from WebMCP Tool, for scan.
  name: WebMCP Tool Scan API
  slug: webmcp-tool-com-scan-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/webmcp-tool-com/agentic-access/webmcp-tool-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/webmcp-tool-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/webmcp-tool-com/rules/webmcp-tool-com-rules.yml
  title: ''
  type: Spectral
  url: rules/webmcp-tool-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/webmcp-tool-com/changelog/webmcp-tool-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/webmcp-tool-com-changelog.yml
- group: operate
  href: https://artifacts.apis.io/webmcp-tool-com/lifecycle/webmcp-tool-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/webmcp-tool-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/webmcp-tool-com/lifecycle/webmcp-tool-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/webmcp-tool-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/webmcp-tool-com/errors/webmcp-tool-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/webmcp-tool-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/webmcp-tool-com/conformance/webmcp-tool-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webmcp-tool-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webmcp-tool-com/llms/webmcp-tool-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webmcp-tool-com-llms.txt
- group: other
  href: https://artifacts.apis.io/webmcp-tool-com/a2a/webmcp-tool-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/webmcp-tool-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/webmcp-tool-com/mcp/webmcp-tool-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/webmcp-tool-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/webmcp-tool-com/well-known/webmcp-tool-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webmcp-tool-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/webmcp-tool-com/hosts/webmcp-tool-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webmcp-tool-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webmcp-tool.com/terms
- group: auth
  title: ''
  type: Security
  url: https://webmcp-tool.com/webmcp/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webmcp-tool.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://webmcp-tool.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://webmcp-tool.com/webmcp/chrome-setup
- group: docs
  title: ''
  type: APIReference
  url: https://webmcp-tool.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/webmcp-tool-com/security/webmcp-tool-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webmcp-tool-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webmcp-tool.com/
created: '2026-11-28'
description: WebMCP Tool provides a free, no‑account service that audits public websites for AI agent readiness. It evaluates 25 checks across six pillars, including crawler access, machine readability, actionability, WebMCP implementation, agent discovery, and interoperability. The platform publishes raw evidence for each finding, offers a public score, and supplies structured WebMCP and MCP contracts via well‑known endpoints. Co‑founders Gorden Wübbe, Tobias Sander, and Thilo Jansen run the service from Berlin, offering both free scans and paid implementation work.
image: https://webmcp-tool.com/opengraph-image-35z9bs?54c10234662627b5
layout: provider
mcp_servers:
- description: Remote MCP server at webmcp-tool.com.
  name: WebMCP Tool MCP Server
  slug: webmcp-tool-com-mcp-yml
modified: '2026-11-28'
name: WebMCP Tool
nav: Providers
network: true
overview: 'WebMCP Tool publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Scan API. Tagged areas include Agent Readiness, WebMCP, Remote MCP Server, E-Commerce, and Software-as-a-Service.


  The WebMCP Tool catalog on APIs.io includes 1 Spectral governance ruleset.


  WebMCP Tool''s developer surface includes changelog, documentation, getting-started guide, API reference, and 16 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: WebMCP Tool API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: webmcp-tool-com-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 41.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.12
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: WebMCP Tool Domain Security
  slug: webmcp-tool-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: webmcp-tool-com
tags:
- Agent Readiness
- WebMCP
- Remote MCP Server
- E-Commerce
- Software-as-a-Service
- Agency Tools
- Browser Tools
website: https://webmcp-tool.com/
---
