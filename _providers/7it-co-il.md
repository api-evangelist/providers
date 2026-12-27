---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: 7IT Solutions Agentic Access
  operation_count: 7
  slug: 7it-co-il-agentic-access
  summary_line: 7 operations · 7 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server (registry name io.github.XLSV777/7maps) for finding a live MCP server or tool for a job, checking a server before connecting, owner claims and reports. Free tools plu
  name: 7Maps MCP Server
  slug: 7maps-mcp-server
- description: Public, read-only remote MCP server (registry name io.github.XLSV777/7it) with store speed tests, web-app security checks, email authentication, accessibility and AI shopper readiness checks, automati
  name: 7IT Solutions MCP Server
  slug: 7it-solutions-mcp-server
- description: A2A 1.0 (and 0.3) JSON-RPC agent that finds a live MCP server or A2A agent for a task, reports the status of one and gives the risk line of an npm or PyPI MCP package. Read only; advertised by a signe
  name: 7Maps A2A Agent
  slug: 7maps-a2a-agent
- baseURL: https://7it.co.il
  baseurl_source: declared
  description: The 7Maps API from 7IT Solutions, for 7maps.
  name: 7IT Solutions 7 Maps API
  slug: 7it-co-il-7maps-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/7it-co-il/agentic-access/7it-co-il-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/7it-co-il-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/7it-co-il/plans/7it-co-il-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/7it-co-il-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/7it-co-il/rules/7it-co-il-rules.yml
  title: ''
  type: Spectral
  url: rules/7it-co-il-rules.yml
- group: design
  href: https://artifacts.apis.io/7it-co-il/vocabulary/7it-co-il-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/7it-co-il-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/7it-co-il/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/7it-co-il/changelog/7it-co-il-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/7it-co-il-changelog.yml
- group: design
  href: https://artifacts.apis.io/7it-co-il/conventions/7it-co-il-conventions.yml
  title: ''
  type: Conventions
  url: conventions/7it-co-il-conventions.yml
- group: auth
  href: https://artifacts.apis.io/7it-co-il/authentication/7it-co-il-authentication.yml
  title: ''
  type: Authentication
  url: authentication/7it-co-il-authentication.yml
- group: design
  href: https://artifacts.apis.io/7it-co-il/lifecycle/7it-co-il-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/7it-co-il-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/7it-co-il/errors/7it-co-il-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/7it-co-il-problem-types.yml
- group: design
  href: https://artifacts.apis.io/7it-co-il/conformance/7it-co-il-conformance.yml
  title: ''
  type: Conformance
  url: conformance/7it-co-il-conformance.yml
- group: other
  href: https://artifacts.apis.io/7it-co-il/overlays/7it-co-il-7maps-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/7it-co-il-7maps-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/7it-co-il/llms/7it-co-il-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/7it-co-il-llms.txt
- group: other
  href: https://artifacts.apis.io/7it-co-il/a2a/7it-co-il-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/7it-co-il-a2a.yml
- group: build
  href: https://artifacts.apis.io/7it-co-il/mcp/7it-co-il-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/7it-co-il-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/7it-co-il/mcp/7it-co-il-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/7it-co-il-mcp.yml
- group: auth
  href: https://artifacts.apis.io/7it-co-il/well-known/7it-co-il-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/7it-co-il-security.txt
- group: agent
  href: https://artifacts.apis.io/7it-co-il/well-known/7it-co-il-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/7it-co-il-well-known.yml
- group: other
  href: https://artifacts.apis.io/7it-co-il/hosts/7it-co-il-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/7it-co-il-hosts.yml
- group: build
  href: https://artifacts.apis.io/7it-co-il/integrations/7it-co-il-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/7it-co-il-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/7it-co-il/vendors/7it-co-il-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/7it-co-il-vendors.yml
- group: build
  href: https://artifacts.apis.io/7it-co-il/packages/7it-co-il-packages.yml
  title: ''
  type: SDKs
  url: packages/7it-co-il-packages.yml
- group: build
  href: https://artifacts.apis.io/7it-co-il/packages/7it-co-il-packages.yml
  title: ''
  type: Packages
  url: packages/7it-co-il-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://7it.co.il/security/
- group: auth
  href: https://artifacts.apis.io/7it-co-il/security/7it-co-il-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/7it-co-il-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/7it-co-il/security/7it-co-il-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7it-co-il-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://7it.co.il/
- group: docs
  title: ''
  type: Documentation
  url: https://7it.co.il/guides/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://7it.co.il/7maps/agents/
- group: start
  title: ''
  type: GettingStarted
  url: https://7it.co.il/tools/guard/help/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://7it.co.il/tools/guard/help/
- group: company
  title: ''
  type: Blog
  url: https://7it.co.il/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://7it.co.il/blog/feed.xml
- group: company
  title: ''
  type: Newsroom
  url: https://7it.co.il/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/XLSV777
- group: commercial
  title: ''
  type: Pricing
  url: https://7it.co.il/plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://7it.co.il/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://7it.co.il/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://7it.co.il/#contact
- group: company
  title: ''
  type: About
  url: https://7it.co.il/about/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://7it.co.il/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://7it.co.il/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://7it.co.il/privacy/
- group: other
  title: ''
  type: AITransparency
  url: https://7it.co.il/terms/
created: '2026-12-23'
description: 7IT Solutions is an Israeli software studio founded in 2013 and run by senior engineer Lior Aharonov. It operates 7Maps, a live, independently checked directory of public remote MCP servers and A2A agents for AI agents (status, sign-in, tool risk estimates, change tracking and routing to the least-privileged server for a task), exposed as a remote MCP server, an A2A agent and an x402 pay-per-call REST API described in OpenAPI. It also runs 7IT Guard, an outside watch on web apps built with AI, a public read-only MCP server of web checks, and builds custom software, automation and eCommerce integrations to order.
image: https://7it.co.il/og-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at 7it.co.il over streamable HTTP; 22 tools listed.
  name: io.github.XLSV777/7it
  slug: io-github-xlsv777-7it
modified: '2026-12-23'
name: 7IT Solutions
nav: Providers
network: true
overview: '7IT Solutions publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including 7 Maps API, and 3 more. Tagged areas include Company, MCP, AI Agents, A2A, and x402.


  The 7IT Solutions catalog on APIs.io includes 1 Spectral governance ruleset.


  7IT Solutions'' developer surface includes changelog, authentication, documentation, getting-started guide, support, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: 7IT Solutions Plans Pricing
  plan_count: 8
  slug: 7it-co-il-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: 7IT Solutions Rate Limits
  slug: 7it-co-il-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: 7IT Solutions API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: 7it-co-il-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 19.5
      score: 38.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.4
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 57.8
    developer_ergonomics: 62.8
    discoverability: 86.7
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 38.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: 7IT Solutions Authentication
  slug: 7it-co-il-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: 7IT Solutions Domain Security
  slug: 7it-co-il-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 7IT Solutions Vulnerability Disclosure
  slug: 7it-co-il-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: guard
  slug: 7it-co-il-guard
  url: https://artifacts.apis.io/7it-co-il/skills/7it-co-il-guard.md
- name: mcp-preflight
  slug: 7it-co-il-mcp-preflight
  url: https://artifacts.apis.io/7it-co-il/skills/7it-co-il-mcp-preflight.md
- name: vet-an-mcp-server-with-x402
  slug: 7it-co-il-vet-an-mcp-server-with-x402
  url: https://artifacts.apis.io/7it-co-il/skills/7it-co-il-vet-an-mcp-server-with-x402.md
slug: 7it-co-il
tags:
- Company
- MCP
- AI Agents
- A2A
- x402
- Agentic Payments
- Monitoring
- Security
- Developer Tools
- Israel
website: https://7it.co.il/
---
