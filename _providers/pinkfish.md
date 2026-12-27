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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Pinkfish Agentic Access
  operation_count: 4
  slug: pinkfish-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://triggers.app.pinkfish.ai
  baseurl_source: declared
  description: Poll run status and retrieve results
  name: Pinkfish Runs API
  slug: pinkfish-runs-api
- baseURL: https://triggers.app.pinkfish.ai
  baseurl_source: declared
  description: Execute published workflows via API and webhook triggers
  name: Pinkfish Triggers API
  slug: pinkfish-triggers-api
artifact_total: 11
collections:
- collection_type: open
  name: AI Workflow Runs API
  slug: open-pinkfish-runs-api
- collection_type: open
  name: AI Workflow Runs Triggers API
  slug: open-pinkfish-triggers-api
common:
- group: commercial
  href: https://artifacts.apis.io/pinkfish/plans/pinkfish-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinkfish-plans-pricing.yml
- group: other
  title: Genesys
  type: ParentCompany
  url: https://apis.io/providers/genesys/
- group: other
  href: https://artifacts.apis.io/pinkfish/overlays/pinkfish-triggers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pinkfish-triggers-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://pinkfish.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pinkfish.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pinkfish.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pinkfish.ai/api-reference/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.pinkfish.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pinkfish.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.pinkfish.ai
- group: start
  title: ''
  type: Login
  url: https://app.pinkfish.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pinkfish.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pinkfish.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.pinkfish.ai/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pinkfish-ai
- group: build
  title: ''
  type: Integrations
  url: https://www.pinkfish.ai/integrations
- group: agent
  href: https://artifacts.apis.io/pinkfish/mcp/pinkfish-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pinkfish-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pinkfish/llms/pinkfish-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinkfish-llms.txt
- group: auth
  href: https://artifacts.apis.io/pinkfish/authentication/pinkfish-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinkfish-authentication.yml
- group: design
  href: https://artifacts.apis.io/pinkfish/conventions/pinkfish-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pinkfish-conventions.yml
- group: design
  href: https://artifacts.apis.io/pinkfish/errors/pinkfish-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pinkfish-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pinkfish/lifecycle/pinkfish-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pinkfish-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pinkfish/conformance/pinkfish-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinkfish-conformance.yml
- group: design
  href: https://artifacts.apis.io/pinkfish/data-model/pinkfish-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pinkfish-data-model.yml
- group: auth
  href: https://artifacts.apis.io/pinkfish/security/pinkfish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinkfish-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pinkfish/agentic-access/pinkfish-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pinkfish-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/pinkfish/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  title: ''
  type: Webhooks
  url: https://docs.pinkfish.ai/api-reference/endpoint/webhook-trigger
created: '2026-07-17'
description: Pinkfish is an enterprise agentic AI and business orchestration platform that runs multi-step workflows across an organization's stack, combining AI agents with real system integrations, permissions, and auditability for critical operations. The platform pairs a natural-language "Coworker" and visual agentic workflow editor with domain-specific Agents, a Guardian monitoring and self-healing layer, and a library of 1,500+ ready-to-deploy MCP tools spanning 500+ enterprise integrations (Salesforce, Slack, Stripe, Zendesk, Jira, and more). Published workflows are exposed programmatically through the Triggers API (an API-key authenticated HTTP surface supporting synchronous and asynchronous execution, webhook triggers, and run polling) and through the embedded Pinkfish Sidekick MCP server. Pinkfish was surfaced as a portfolio company of Norwest Venture Partners and was acquired by Genesys.
image: https://www.pinkfish.ai/favicon.png
layout: provider
mcp_servers:
- description: Pinkfish publishes an official embedded MCP server, "Pinkfish Sidekick" (workflow building), that exposes the platform's workflow create/update/run/ publish/trigger surface as MCP tools. Beyond Sideki
  name: Pinkfish MCP Server
  slug: pinkfish-mcp-yml
modified: '2026-07-20'
name: Pinkfish
nav: Providers
network: true
overview: 'Pinkfish publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Runs API and Triggers API. Tagged areas include Company, Artificial Intelligence, AI Agents, Agentic Workflows, and Automation.


  The Pinkfish catalog on APIs.io includes 1 Spectral governance ruleset.


  Pinkfish''s developer surface includes documentation, API reference, engineering blog, pricing, signup flow, changelog, authentication, and 21 more developer resources.'
plans:
- name: Pinkfish Plans Pricing
  plan_count: 4
  slug: pinkfish-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Pinkfish API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: pinkfish-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.61
  coverage:
    artifact_dirs: 25
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 24.8
    developer_ergonomics: 39.0
    discoverability: 71.7
    operational_transparency: 11.9
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pinkfish/pinkfish-2026-08-17T081239.png
security:
- kind: authentication
  name: Pinkfish Authentication
  slug: pinkfish-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pinkfish Domain Security
  slug: pinkfish-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Trigger a Pinkfish workflow and get results
  slug: pinkfish-trigger-and-poll
  url: https://artifacts.apis.io/pinkfish/skills/pinkfish-trigger-and-poll.md
slug: pinkfish
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agentic Workflows
- Automation
- Orchestration
- MCP
- Integration
- Enterprise
- No-Code
website: https://pinkfish.ai
---
