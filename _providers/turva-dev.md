---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: Turva.dev Agentic Access
  operation_count: 54
  slug: turva-dev-agentic-access
  summary_line: 54 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The Acp API from Turva.dev — 5 operation(s) for acp.
  name: Turva.dev Acp API
  slug: turva-dev-acp-api
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The Agent API from Turva.dev — 6 operation(s) for agent.
  name: Turva.dev Agent API
  slug: turva-dev-agent-api
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The Auth.md API from Turva.dev — 1 operation(s) for auth.md.
  name: Turva.dev Auth.md API
  slug: turva-dev-auth-md-api
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The Llms Full.txt API from Turva.dev — 1 operation(s) for llms full.txt.
  name: Turva.dev Llms Full.txt API
  slug: turva-dev-llms-full-txt-api
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The Llms.txt API from Turva.dev — 1 operation(s) for llms.txt.
  name: Turva.dev Llms.txt API
  slug: turva-dev-llms-txt-api
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The Llms Txt Validator API from Turva.dev — 1 operation(s) for llms txt validator.
  name: Turva.dev Llms Txt Validator API
  slug: turva-dev-llms-txt-validator-api
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The Markdown Parity Check API from Turva.dev — 1 operation(s) for markdown parity check.
  name: Turva.dev Markdown Parity Check API
  slug: turva-dev-markdown-parity-check-api
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The Message:send API from Turva.dev — 1 operation(s) for message:send.
  name: Turva.dev Message:send API
  slug: turva-dev-message-send-api
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The Oauth API from Turva.dev — 2 operation(s) for oauth.
  name: Turva.dev OAuth API
  slug: turva-dev-oauth-api
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The Sitemap.xml API from Turva.dev — 1 operation(s) for sitemap.xml.
  name: Turva.dev Sitemap.xml API
  slug: turva-dev-sitemap-xml-api
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The Tasks API from Turva.dev — 2 operation(s) for tasks.
  name: Turva.dev Tasks API
  slug: turva-dev-tasks-api
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The Turva.dev Agent API API from Turva.dev — 2 operation(s) for turva.dev agent api.
  name: Turva.dev Turva.dev Agent API
  slug: turva-dev-turva-dev-agent-api-api
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The .well Known API from Turva.dev — 21 operation(s) for .well known.
  name: Turva.dev .well Known API
  slug: turva-dev-well-known-api
- baseURL: https://turva.dev
  baseurl_source: declared
  description: The X402 API from Turva.dev — 1 operation(s) for x402.
  name: Turva.dev X402 API
  slug: turva-dev-x402-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/turva-dev/capabilities/turva-dev-capability-edges.yml
  title: Turva.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/turva-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/turva-dev/agentic-access/turva-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/turva-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/turva-dev/rate-limits/turva-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/turva-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/turva-dev/rules/turva-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/turva-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/turva-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://turva.dev/legal#reporting-a-vulnerability
- group: design
  href: https://artifacts.apis.io/turva-dev/errors/turva-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/turva-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/turva-dev/conformance/turva-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/turva-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/turva-dev/llms/turva-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turva-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/turva-dev/a2a/turva-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/turva-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/turva-dev/mcp/turva-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/turva-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/turva-dev/well-known/turva-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/turva-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/turva-dev/well-known/turva-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/turva-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/turva-dev/hosts/turva-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/turva-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/turva-dev/vendors/turva-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/turva-dev-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/turva-dev
- group: docs
  title: ''
  type: Documentation
  url: https://turva.dev/guides
- group: company
  title: ''
  type: Blog
  url: https://turva.dev/blog
- group: docs
  title: ''
  type: APIReference
  url: https://turva.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/turva-dev/security/turva-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/turva-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/turva-dev/security/turva-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turva-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turva.dev/
created: '2026-11-27'
description: Turva.dev provides independent agent‑readiness audits for websites and APIs. The service evaluates how AI assistants interpret product information across web pages, structured data, and APIs, and delivers a written report with prioritized fixes. Additional offerings include active security testing, implementation to make sites AI‑readable, and ongoing advisory for continued compliance.
image: https://turva.dev/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.turva.dev.
  name: Turva.dev MCP Server
  slug: turva-dev-mcp-yml
modified: '2026-11-27'
name: Turva.dev
nav: Providers
network: true
overview: 'Turva.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Acp API, Agent API, Auth.md API, and 11 more. Tagged areas include Audit, AI Agent Readiness, Security Testing, Implementation, and Advisory.


  The Turva.dev catalog on APIs.io includes 1 Spectral governance ruleset.


  Turva.dev''s developer surface includes documentation, engineering blog, API reference, and 19 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 1
  name: Turva.dev Rate Limits
  slug: turva-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Turva.dev API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: turva-dev-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.21
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 48.3
    developer_ergonomics: 20.3
    discoverability: 85.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Turva.dev Domain Security
  slug: turva-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Turva.dev Vulnerability Disclosure
  slug: turva-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: turva-dev-audit-order
  slug: turva-dev-audit-order
  url: https://artifacts.apis.io/turva-dev/skills/turva-dev-audit-order.md
slug: turva-dev
tags:
- Audit
- AI Agent Readiness
- Security Testing
- Implementation
- Advisory
website: https://turva.dev/
---
