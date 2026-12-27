---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Archal Agentic Access
  operation_count: 16
  slug: archal-agentic-access
  summary_line: 16 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.archal.ai
  baseurl_source: declared
  description: Hosted clone session lifecycle.
  name: Archal Sessions API
  slug: archal-sessions-api
- baseURL: https://api.archal.ai
  baseurl_source: declared
  description: The Environments API from Archal — 3 operation(s) for environments.
  name: Archal Environments API
  slug: archal-environments-api
arazzos:
- description: Provision a hosted clone session, POST a request into the cloned service through the runtime proxy, read the resulting trace, then stop the session.
  name: Create an Archal clone session, drive it, and read the trace
  slug: archal-create-and-evaluate
artifact_total: 16
collections:
- collection_type: open
  name: Archal Auth API
  slug: open-archal-auth-api
- collection_type: open
  name: Archal Auth Catalog API
  slug: open-archal-catalog-api
- collection_type: open
  name: Archal Auth Results API
  slug: open-archal-results-api
- collection_type: open
  name: Archal Auth Runtime API
  slug: open-archal-runtime-api
- collection_type: open
  name: Archal Auth Sessions API
  slug: open-archal-sessions-api
common:
- group: design
  href: https://artifacts.apis.io/archal/rules/archal-rules.yml
  title: ''
  type: Spectral
  url: rules/archal-rules.yml
- group: design
  href: https://artifacts.apis.io/archal/vocabulary/archal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/archal-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/archal/a2a/archal-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/archal-a2a.yml
- group: build
  href: https://artifacts.apis.io/archal/mcp/archal-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/archal-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/archal/mcp/archal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/archal-mcp.yml
- group: other
  href: https://artifacts.apis.io/archal/hosts/archal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/archal-hosts.yml
- group: build
  href: https://artifacts.apis.io/archal/integrations/archal-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/archal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/archal/vendors/archal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/archal-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://archal.ai/sign-up?source=landing&cta=nav-api-key
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.archal.ai/pricing-usage
- group: other
  href: https://artifacts.apis.io/archal/capabilities/archal-capability-edges.yml
  title: Archal Business Capability Map
  type: CapabilityMap
  url: capabilities/archal-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.archal.ai/
- group: agent
  href: https://artifacts.apis.io/archal/agentic-access/archal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/archal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/archal/security/archal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/archal/authentication/archal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/archal-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.archal.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.archal.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.archal.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.archal.ai/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Archal-Labs
- group: build
  href: https://artifacts.apis.io/archal/packages/archal-packages.yml
  title: ''
  type: Packages
  url: packages/archal-packages.yml
- group: build
  href: https://artifacts.apis.io/archal/packages/archal-packages.yml
  title: ''
  type: SDKs
  url: packages/archal-packages.yml
- group: build
  href: https://artifacts.apis.io/archal/cli/archal-cli.yml
  title: ''
  type: CLI
  url: cli/archal-cli.yml
- group: start
  href: https://artifacts.apis.io/archal/sandbox/archal-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/archal-sandbox.yml
- group: design
  href: https://artifacts.apis.io/archal/conventions/archal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/archal-conventions.yml
- group: design
  href: https://artifacts.apis.io/archal/conventions/archal-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/archal-conventions.yml
- group: design
  href: https://artifacts.apis.io/archal/errors/archal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/archal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/archal/lifecycle/archal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/archal-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/archal/conformance/archal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/archal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/archal/mcp/archal-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/archal-mcp.yml
- group: agent
  href: https://artifacts.apis.io/archal/llms/archal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archal-llms.txt
- group: other
  href: https://artifacts.apis.io/archal/overlays/archal-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/archal-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/archal/data-model/archal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/archal-data-model.yml
- group: agent
  href: https://artifacts.apis.io/archal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Archal is a Y Combinator (S26) company building QA and an improvement loop for AI agents. It provisions hosted, service-shaped CLONES of real SaaS services — GitHub, Slack, Stripe, Jira, Linear, Supabase, Ramp, HubSpot, Datadog, Discord, Google Workspace and more — so an agent that can send emails, change code repositories, or call third-party APIs is tested and scored before it touches production. Clones hold state, enforce referential integrity, and return authentic error shapes, unlike traditional mocks. Its Autoloop turns real production agent traces into reproducible failures and can open a fix PR. Archal ships an npm CLI and Vitest SDK, a device-auth login, a runtime clone proxy, and per-session MCP endpoints.
image: https://docs.archal.ai/logo/dark.svg
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP.
  name: Archal MCP Server
  slug: archal
modified: '2026-07-18'
name: Archal
nav: Providers
network: true
overview: 'Archal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Sessions API and Environments API. Tagged areas include Company, AI Agents, Agent Testing, Developer Tools, and API Testing.


  The Archal catalog on APIs.io includes 1 Spectral governance ruleset.


  Archal''s developer surface includes signup flow, pricing, authentication, documentation, API reference, getting-started guide, CLI, and 27 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Archal API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 4
  slug: archal-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.06
  coverage:
    artifact_dirs: 33
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 57.0
    developer_ergonomics: 78.4
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/archal/archal-2026-07-25T201020.png
security:
- kind: authentication
  name: Archal Authentication
  slug: archal-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Archal Domain Security
  slug: archal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: environment
  slug: archal-environment
  url: https://artifacts.apis.io/archal/skills/archal-environment.md
- name: inspect-archal-runs-traces-and-results
  slug: archal-inspect-results
  url: https://artifacts.apis.io/archal/skills/archal-inspect-results.md
- name: run-an-agent-against-an-archal-clone-session
  slug: archal-run-clone-session
  url: https://artifacts.apis.io/archal/skills/archal-run-clone-session.md
slug: archal
tags:
- Company
- AI Agents
- Agent Testing
- Developer Tools
- API Testing
- Sandbox
- Evaluation
- Infrastructure
website: https://www.archal.ai/
---
