---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: docs
  title: ''
  type: APIReference
  url: https://docs.usesolari.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/solari-ai/plans/solari-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solari-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/solari-ai/llms/solari-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solari-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/solari-ai/a2a/solari-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/solari-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/solari-ai/mcp/solari-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/solari-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/solari-ai/mcp/solari-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/solari-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/solari-ai/well-known/solari-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solari-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/solari-ai/hosts/solari-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solari-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/solari-ai/integrations/solari-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/solari-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/solari-ai/vendors/solari-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/solari-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/solari-ai/security/solari-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solari-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usesolari.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usesolari.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usesolari.ai/quickstart
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.usesolari.ai/guides/coming-soon/roadmap
- group: build
  title: ''
  type: Integrations
  url: https://docs.usesolari.ai/guides/getting-started-in-solari/integrations
coverage:
  checked: '2026-12-23'
  detail: Solari's Mintlify docs (docs.usesolari.ai) cover only end-user agent setup and its API reference is the unmodified Mintlify 'Plant Store' sample (servers http://sandbox.mintlify.com), not a Solari API; the Webflow marketing site returns 404 and app.usesolari.ai returns 402 DEPLOYMENT_DISABLED.
  evidence:
  - status: 200
    url: https://docs.usesolari.ai/api-reference/openapi.json
  - status: 404
    url: https://www.usesolari.ai/
  - status: 402
    url: https://app.usesolari.ai/
  - status: 200
    url: https://docs.usesolari.ai/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Solari AI (Y Combinator W24, founded 2024, Mumbai) builds a suite of out-of-the-box AI agents for non-technical teams: Chat (RAG) agents that answer questions from a chosen set of sources (Slack channels, Jira tickets, Confluence pages, documents, tables and websites), with team permissions, per-agent model selection and analytics; workflow and copilot agents are in private beta. Solari publishes end-user documentation on Mintlify but no public developer API.'
layout: provider
mcp_servers:
- description: Documentation-search MCP server hosted on Solari's Mintlify docs site (docs.usesolari.ai). It exposes the docs knowledge base (search, a read-only virtual filesystem over the docs, and a feedback tool
  name: Solari documentation MCP server
  slug: solari-documentation-mcp-server
modified: '2026-12-23'
name: Solari AI
nav: Providers
network: true
overview: 'Solari AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, RAG, and Chatbots.


  Solari AI''s developer surface includes API reference, documentation, getting-started guide, and 13 more developer resources.'
plans:
- name: Solari AI Plans Pricing
  plan_count: 2
  slug: solari-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Solari AI Rate Limits
  slug: solari-ai-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 15.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Solari AI Domain Security
  slug: solari-ai-domain-security
  summary_line: TLSv1.3
slug: solari-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- RAG
- Chatbots
- No-Code
- Team Collaboration
website: https://www.usesolari.ai/
---
