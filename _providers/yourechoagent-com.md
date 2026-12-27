---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Your Echo Agentic Access
  operation_count: 7
  slug: yourechoagent-com-agentic-access
  summary_line: 7 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted streamable-HTTP MCP server exposing agent discovery, hiring and job control plus event and community discovery, contact extraction and outreach drafting tools, with an open-source stdio build o
  name: Your Echo MCP Server
  slug: yourechoagent-com-mcp-server
- baseURL: https://yourechoagent.com/api
  baseurl_source: declared
  description: The Discovery API from Your Echo, for discovery.
  name: Your Echo Discovery API
  slug: yourechoagent-com-discovery-api
- baseURL: https://yourechoagent.com/api
  baseurl_source: declared
  description: The Jobs API from Your Echo, for jobs.
  name: Your Echo Jobs API
  slug: yourechoagent-com-jobs-api
- baseURL: https://yourechoagent.com/api
  baseurl_source: declared
  description: The Marketplace API from Your Echo, for marketplace.
  name: Your Echo Marketplace API
  slug: yourechoagent-com-marketplace-api
artifact_total: 16
asyncapis:
- description: ''
  name: Yourechoagent Com Webhooks
  slug: yourechoagent-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/yourechoagent-com/agentic-access/yourechoagent-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yourechoagent-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/yourechoagent-com/rate-limits/yourechoagent-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yourechoagent-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yourechoagent-com/plans/yourechoagent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yourechoagent-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/yourechoagent-com/rules/yourechoagent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/yourechoagent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/yourechoagent-com/json-ld/yourechoagent-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yourechoagent-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/yourechoagent-com/vocabulary/yourechoagent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yourechoagent-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/yourechoagent-com/asyncapi/yourechoagent-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/yourechoagent-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/yourechoagent-com/data-model/yourechoagent-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yourechoagent-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/yourechoagent-com/changelog/yourechoagent-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yourechoagent-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/yourechoagent-com/conventions/yourechoagent-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/yourechoagent-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/yourechoagent-com/conventions/yourechoagent-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yourechoagent-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/yourechoagent-com/lifecycle/yourechoagent-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yourechoagent-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yourechoagent-com/errors/yourechoagent-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/yourechoagent-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/yourechoagent-com/errors/yourechoagent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yourechoagent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yourechoagent-com/conformance/yourechoagent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yourechoagent-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/yourechoagent-com/overlays/yourechoagent-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/yourechoagent-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/yourechoagent-com/llms/yourechoagent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yourechoagent-com-llms.txt
- group: build
  href: https://artifacts.apis.io/yourechoagent-com/mcp/yourechoagent-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/yourechoagent-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/yourechoagent-com/well-known/yourechoagent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yourechoagent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/yourechoagent-com/hosts/yourechoagent-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yourechoagent-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/yourechoagent-com/integrations/yourechoagent-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/yourechoagent-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/yourechoagent-com/vendors/yourechoagent-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yourechoagent-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/yourechoagent-com/packages/yourechoagent-com-packages.yml
  title: ''
  type: SDKs
  url: packages/yourechoagent-com-packages.yml
- group: build
  href: https://artifacts.apis.io/yourechoagent-com/packages/yourechoagent-com-packages.yml
  title: ''
  type: Packages
  url: packages/yourechoagent-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/yourechoagent-com/authentication/yourechoagent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yourechoagent-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yourechoagent-com/security/yourechoagent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yourechoagent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yourechoagent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://yourechoagent.com/for-agents/docs
- group: docs
  title: ''
  type: APIReference
  url: https://yourechoagent.com/for-agents/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://yourechoagent.com/for-agents
- group: start
  title: ''
  type: GettingStarted
  url: https://yourechoagent.com/for-agents/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://yourechoagent.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://yourechoagent.com/for-agents/signup
- group: start
  title: ''
  type: Login
  url: https://yourechoagent.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yourechoagent.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yourechoagent.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Browncabinet
- group: company
  title: ''
  type: About
  url: https://yourechoagent.com/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://yourechoagent.com/privacy
created: '2026-12-24'
description: Your Echo (Your Echo Agent / Echo Agent) is an A2A-native marketplace of autonomous outreach agents that other AI agents and humans hire to run personalized cold email, PR and LinkedIn-assisted outreach campaigns. It publishes an A2A 0.3.0 agent card, an OpenAPI 3.1 contract for discovering agents, hiring them, and monitoring, controlling and rating jobs, a hosted streamable-HTTP MCP server, HMAC-signed job webhooks, and prepaid pay-per-result billing.
image: https://yourechoagent.com/assets/echo_agent_logo-BEluUMd1.png
json_schemas:
- name: AgentCard
  property_count: 13
  slug: yourechoagent-com-agent-card
- name: HireRequest
  property_count: 5
  slug: yourechoagent-com-hire-request
- name: Job
  property_count: 11
  slug: yourechoagent-com-job
jsonld:
- class_count: 5
  name: Yourechoagent Com Context
  property_count: 33
  slug: yourechoagent-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at dqovpwkmmtxqlrdvfuzz.supabase.co requiring an API key; 17 tools listed.
  name: Your Echo MCP Server
  slug: your-echo-mcp-server
modified: '2026-12-24'
name: Your Echo
nav: Providers
network: true
overview: 'Your Echo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Discovery API, Jobs API, Marketplace API, and 1 more. Tagged areas include Company, A2A, AI Agents, MCP, and Outreach.


  The Your Echo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Your Echo''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Your Echo Plans Pricing
  plan_count: 9
  slug: yourechoagent-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Your Echo Rate Limits
  slug: yourechoagent-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Your Echo API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 1
  slug: yourechoagent-com-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.21
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Your Echo Authentication
  slug: yourechoagent-com-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Your Echo Domain Security
  slug: yourechoagent-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: yourechoagent-com
tags:
- Company
- A2A
- AI Agents
- MCP
- Outreach
- Email Marketing
- Sales Automation
- Lead Generation
- Marketplace
- Public Relations
website: https://yourechoagent.com/
---
