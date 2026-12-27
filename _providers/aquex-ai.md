---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
    mcp_registry_listing: listed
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
  score: 8.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Read-only Streamable HTTP MCP endpoint for OODS Foundry: catalog and object registry reads, tokens and manifest data, chart rendering and certification, recorded screen previews and tool schemas. No a'
  name: OODS Foundry Hosted MCP
  slug: oods-foundry-hosted-mcp
- description: Local stdio MCP server and CLI that records project decisions, learnings, sessions, sprints and missions in a SQLite database in the repository, with an optional hosted dashboard and project messaging
  name: Reasonbook MCP Server
  slug: reasonbook-mcp
- description: 'Local stdio MCP adapter that gives AI assistants TraceLab research workflows against the hosted service: search and cited answers, projects, collections, documents, evidence, reports and DeepSearch mi'
  name: TraceLab MCP Adapter
  slug: tracelab-mcp
- description: Local CLI and stdio MCP server that captures what the browser displays on a website and compares it with a Figma library and design tokens, showing examples of the elements that use each differing val
  name: Stage1
  slug: stage1
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/aquex-ai/rate-limits/aquex-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aquex-ai-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/aquex-ai/changelog/aquex-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aquex-ai-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://reasonbook.ai/docs/security
- group: auth
  href: https://artifacts.apis.io/aquex-ai/security/aquex-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aquex-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aquex-ai/authentication/aquex-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aquex-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/aquex-ai/lifecycle/aquex-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aquex-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aquex-ai/conformance/aquex-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aquex-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aquex-ai/mcp/aquex-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aquex-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/aquex-ai/hosts/aquex-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aquex-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/aquex-ai/integrations/aquex-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aquex-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aquex-ai/vendors/aquex-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aquex-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/aquex-ai/packages/aquex-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/aquex-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/aquex-ai/packages/aquex-ai-packages.yml
  title: ''
  type: Packages
  url: packages/aquex-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://aquex.ai/
- group: auth
  href: https://artifacts.apis.io/aquex-ai/security/aquex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aquex-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://reasonbook.ai/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kneelinghorse
- group: operate
  title: ''
  type: Support
  url: mailto:hello@aquex.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reasonbook.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reasonbook.ai/privacy
created: '2026-12-24'
description: 'aquex.ai is a design systems and AI workflow studio for product teams. It ships four tools anyone can install and runs services on them: Reasonbook, a local-first MCP server and CLI that keeps a project''s decisions, reasons and open work in a SQLite record across agent sessions (with an optional hosted dashboard at reasonbook.ai); TraceLab, a hosted research service with cited answers and an MCP adapter; OODS Foundry, an object-oriented design system driven over MCP with a free read-only hosted endpoint; and Stage1, a CLI and MCP server that captures what a website ships and compares it to Figma libraries and design tokens.'
image: https://aquex.ai/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at oods-foundry.com; 9 tools listed.
  name: aquex.ai MCP servers
  slug: aquex-ai-mcp-servers
modified: '2026-12-24'
name: aquex.ai
nav: Providers
network: true
overview: 'aquex.ai is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design Systems, AI Agents, MCP, and Developer Tools.


  aquex.ai''s developer surface includes changelog, authentication, documentation, support, and 16 more developer resources.'
plans:
- name: aquex.ai Plans Pricing
  plan_count: 0
  slug: aquex-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 6
  name: aquex.ai Rate Limits
  slug: aquex-ai-rate-limits
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 29.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.12
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 65.0
    operational_transparency: 57.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: aquex.ai Authentication
  slug: aquex-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: aquex.ai Domain Security
  slug: aquex-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: aquex.ai Vulnerability Disclosure
  slug: aquex-ai-vulnerability-disclosure
  summary_line: contact published
slug: aquex-ai
tags:
- Company
- Design Systems
- AI Agents
- MCP
- Developer Tools
- Product Design
- Research
website: https://aquex.ai/
---
