---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Local stdio MCP server for Trustabl Probe (io.github.trustabl/agent-network-access-probe in the MCP Registry). It lets a coding agent check Probe setup, install it, and scan an agent tool directory in
  name: Trustabl Probe MCP Server
  slug: trustabl-probe-mcp-server
- description: 'The trustabl CLI run as a local stdio MCP server (trustabl mcp), exposing the same deterministic agent-code scan as a tool so a coding agent can audit agent, tool, subagent and MCP-server code it has '
  name: Trustabl Agent Reliability Analyzer MCP Server
  slug: agent-reliability-analyzer-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/trustabl-ai/plans/trustabl-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trustabl-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/trustabl-ai/cli/trustabl-ai-cli.yml
  title: ''
  type: CLI
  url: cli/trustabl-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/trustabl-ai/changelog/trustabl-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trustabl-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/trustabl-ai/security/trustabl-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trustabl-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/trustabl-ai/llms/trustabl-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustabl-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/trustabl-ai/well-known/trustabl-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustabl-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustabl-ai/hosts/trustabl-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trustabl-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/trustabl-ai/integrations/trustabl-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trustabl-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/trustabl-ai/packages/trustabl-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/trustabl-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/trustabl-ai/packages/trustabl-ai-packages.yml
  title: ''
  type: Packages
  url: packages/trustabl-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.trustabl.ai/marketing/security/
- group: auth
  href: https://artifacts.apis.io/trustabl-ai/security/trustabl-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustabl-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trustabl.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.trustabl.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.trustabl.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trustabl.ai/marketing/for/developers
- group: company
  title: ''
  type: Blog
  url: https://www.trustabl.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trustabl
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trustabl.ai/marketing/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.trustabl.ai/marketing/try
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trustabl.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trustabl.ai/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.trustabl.ai/privacy/
created: '2026-12-24'
description: Trustabl (trustabl.ai, operated by Stable Innovations Inc.) builds reliability and governance tooling for AI agents. Its free, open-source Safe Agent Builder includes the Agent Reliability Analyzer (the trustabl CLI, a deterministic static analyzer for Claude Agent SDK, OpenAI Agents SDK, Google ADK, MCP and LangChain/LangGraph code that reports findings as text, JSON or SARIF), Trustabl Probe (sandboxes an agent tool and drafts a least-privilege network allow list), Forge and an OTEL label SDK, all of which run locally and ship as local stdio MCP servers listed in the MCP Registry. The paid Safe Agent Control Plane is deployed in the customer's own environment. Trustabl publishes no hosted HTTP API.
image: https://www.trustabl.ai/wp-content/uploads/2026/07/OG-tag-2.jpg
layout: provider
mcp_servers:
- description: Trustabl publishes its open-source agent reliability tools as local stdio MCP servers listed in the official MCP Registry. None is a hosted remote endpoint; each runs on the developer's own machine. T
  name: Trustabl MCP servers
  slug: io-github-trustabl-agent-network-access-probe
modified: '2026-12-24'
name: Trustabl
nav: Providers
network: true
overview: 'Trustabl is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Reliability, Static Analysis, and MCP.


  Trustabl''s developer surface includes CLI, changelog, documentation, getting-started guide, engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Trustabl Plans Pricing
  plan_count: 6
  slug: trustabl-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Trustabl Rate Limits
  slug: trustabl-ai-rate-limits
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    base: 32.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.22
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 63.3
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trustabl Domain Security
  slug: trustabl-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Trustabl Vulnerability Disclosure
  slug: trustabl-ai-vulnerability-disclosure
  summary_line: contact published
slug: trustabl-ai
tags:
- Company
- AI Agents
- Agent Reliability
- Static Analysis
- MCP
- Security
- Governance
- Open Source
- CLI
website: https://www.trustabl.ai/
---
