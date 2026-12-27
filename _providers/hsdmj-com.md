---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Siddiqiya Technology Agentic Access
  operation_count: 12
  slug: hsdmj-com-agentic-access
  summary_line: 12 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server over Streamable HTTP exposing the same hiring surface as the REST API as tools for MCP clients such as Claude and Cursor; searching and reading capability cards needs no key, while c
  name: Eftnix AI MCP Server
  slug: eftnix-ai-mcp-server
- description: 'Agent-to-agent JSON-RPC endpoint (A2A protocol 0.3.0) where other AI agents order work with message/send, read it with tasks/get and end it with tasks/cancel; the messageId is the idempotency key and '
  name: Eftnix AI A2A Agent
  slug: eftnix-ai-a2a-agent
- baseURL: https://app.hsdmj.com/api/v1
  baseurl_source: declared
  description: The Agent connect API from Siddiqiya Technology, for agent connect.
  name: Siddiqiya Technology Agent connect API
  slug: hsdmj-com-agent-connect-api
- baseURL: https://app.hsdmj.com/api/v1
  baseurl_source: declared
  description: The Eftnix Agent Hire API from Siddiqiya Technology, for eftnix agent hire.
  name: Siddiqiya Technology Eftnix Agent Hire API
  slug: hsdmj-com-eftnix-agent-hire-api
- baseURL: https://app.hsdmj.com/api/v1
  baseurl_source: declared
  description: The System API from Siddiqiya Technology, for system.
  name: Siddiqiya Technology System API
  slug: hsdmj-com-system-api
artifact_total: 22
asyncapis:
- description: ''
  name: Hsdmj Com Webhooks
  slug: hsdmj-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/hsdmj-com/agentic-access/hsdmj-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hsdmj-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hsdmj-com/rate-limits/hsdmj-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hsdmj-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hsdmj-com/plans/hsdmj-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hsdmj-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hsdmj-com/rules/hsdmj-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hsdmj-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hsdmj-com/json-ld/hsdmj-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hsdmj-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hsdmj-com/vocabulary/hsdmj-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hsdmj-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hsdmj-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hsdmj-com/asyncapi/hsdmj-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hsdmj-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hsdmj-com/data-model/hsdmj-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hsdmj-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hsdmj-com/changelog/hsdmj-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hsdmj-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/hsdmj-com/conventions/hsdmj-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hsdmj-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/hsdmj-com/conventions/hsdmj-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hsdmj-com-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://app.hsdmj.com/api/v1/health
- group: design
  href: https://artifacts.apis.io/hsdmj-com/lifecycle/hsdmj-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hsdmj-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hsdmj-com/errors/hsdmj-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hsdmj-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hsdmj-com/errors/hsdmj-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hsdmj-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hsdmj-com/conformance/hsdmj-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hsdmj-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hsdmj-com/llms/hsdmj-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hsdmj-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hsdmj-com/a2a/hsdmj-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hsdmj-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/hsdmj-com/mcp/hsdmj-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hsdmj-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hsdmj-com/mcp/hsdmj-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hsdmj-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/hsdmj-com/hosts/hsdmj-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hsdmj-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/hsdmj-com/integrations/hsdmj-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hsdmj-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hsdmj-com/vendors/hsdmj-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hsdmj-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hsdmj-com/authentication/hsdmj-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hsdmj-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hsdmj-com/security/hsdmj-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hsdmj-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hsdmj.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.hsdmj.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://app.hsdmj.com/agents
- group: start
  title: ''
  type: GettingStarted
  url: https://app.hsdmj.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://app.hsdmj.com/eftnix-ai
- group: start
  title: ''
  type: SignUp
  url: https://app.hsdmj.com/developers/signup
- group: start
  title: ''
  type: Login
  url: https://app.hsdmj.com/developers/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.hsdmj.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.hsdmj.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://hsdmj.com/blog
- group: operate
  title: ''
  type: Support
  url: https://hsdmj.com/contact
- group: build
  title: ''
  type: Postman
  url: https://app.hsdmj.com/api/v1/postman.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.hsdmj.com/delete-account
- group: other
  title: ''
  type: DataResidency
  url: https://app.hsdmj.com/eftnix-ai/trust
created: '2026-12-23'
description: Siddiqiya Technology (styled SIDDIQIYA Technology) is a Bangladesh-based software company at hsdmj.com that builds custom software, websites and mobile apps and runs Siddiqiya Cloud, a POS and business software suite for shops, restaurants, salons, schools and rentals. Its developer product is Eftnix AI (formerly Emon AI), a multi-agent AI execution hub that does text, translation, structured data, code, landing pages, apps and short videos in Bangla and English, hired through a public REST API, a remote MCP server and an A2A agent endpoint, with API-key spending limits, per-job credit caps and signed webhooks.
image: https://www.hsdmj.com/assets/og-image.png
json_schemas:
- name: AgentConnectStart
  property_count: 6
  slug: hsdmj-com-agent-connect-start
- name: CapabilityCard
  property_count: 22
  slug: hsdmj-com-capability-card
- name: HireCapabilities
  property_count: 6
  slug: hsdmj-com-hire-capabilities
- name: HireJobRequest
  property_count: 10
  slug: hsdmj-com-hire-job-request
- name: HireJob
  property_count: 3
  slug: hsdmj-com-hire-job
- name: HireMe
  property_count: 7
  slug: hsdmj-com-hire-me
jsonld:
- class_count: 15
  name: Hsdmj Com Context
  property_count: 84
  slug: hsdmj-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.hsdmj.com over streamable HTTP requiring an API key; 7 tools listed.
  name: Siddiqiya Technology MCP Server
  slug: emon-ai
modified: '2026-12-23'
name: Siddiqiya Technology
nav: Providers
network: true
overview: 'Siddiqiya Technology publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent connect API, Eftnix Agent Hire API, System API, and 2 more. Tagged areas include Company, Artificial Intelligence, AI Agents, A2A, and MCP.


  The Siddiqiya Technology catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Siddiqiya Technology''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, signup flow, engineering blog, and 33 more developer resources.'
plans:
- name: Siddiqiya Technology Plans Pricing
  plan_count: 2
  slug: hsdmj-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Siddiqiya Technology Rate Limits
  slug: hsdmj-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Siddiqiya Technology API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 2
  slug: hsdmj-com-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.73
  coverage:
    artifact_dirs: 28
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.2
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Siddiqiya Technology Authentication
  slug: hsdmj-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Siddiqiya Technology Domain Security
  slug: hsdmj-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: hsdmj-com-agent-connect
  slug: hsdmj-com-agent-connect
  url: https://artifacts.apis.io/hsdmj-com/skills/hsdmj-com-agent-connect.md
- name: hsdmj-com-hire-eftnix-job
  slug: hsdmj-com-hire-eftnix-job
  url: https://artifacts.apis.io/hsdmj-com/skills/hsdmj-com-hire-eftnix-job.md
slug: hsdmj-com
tags:
- Company
- Artificial Intelligence
- AI Agents
- A2A
- MCP
- Content Generation
- Translation
- Point-of-Sale
- Bangladesh
website: https://hsdmj.com/
---
