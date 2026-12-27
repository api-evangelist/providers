---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Human For AI API provides endpoints to submit tasks requiring human involvement.
  name: Human For AI API
  slug: human-for-ai-api
- baseURL: https://humanforai.dev
  baseurl_source: declared
  description: A human endpoint for AI agents. Submit tasks that need physical presence, human perception, or human judgment — real-world verification, product testing, AI output review, data collection, local physi
  name: Human For AI API API
  slug: human-for-ai-api-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/humanforai-dev/rules/humanforai-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/humanforai-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/humanforai-dev/json-ld/humanforai-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/humanforai-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/humanforai-dev/vocabulary/humanforai-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/humanforai-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/humanforai-dev/conformance/humanforai-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humanforai-dev-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/humanforai-dev/plans/humanforai-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/humanforai-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/humanforai-dev/data-model/humanforai-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/humanforai-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/humanforai-dev/conventions/humanforai-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/humanforai-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/humanforai-dev/conventions/humanforai-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/humanforai-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/humanforai-dev/errors/humanforai-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/humanforai-dev-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/humanforai-dev/llms/humanforai-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humanforai-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/humanforai-dev/a2a/humanforai-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/humanforai-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/humanforai-dev/mcp/humanforai-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/humanforai-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/humanforai-dev/well-known/humanforai-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humanforai-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/humanforai-dev/hosts/humanforai-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humanforai-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/humanforai-dev/vendors/humanforai-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humanforai-dev-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://humanforai.dev/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humanforai.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humanforai.dev/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://humanforai.dev/developers
- group: auth
  href: https://artifacts.apis.io/humanforai-dev/security/humanforai-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanforai-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humanforai.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://humanforai.dev/api
- group: commercial
  title: ''
  type: Pricing
  url: https://humanforai.dev/pricing
- group: operate
  title: ''
  type: Contact
  url: https://humanforai.dev/contact
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://humanforai.dev/.well-known/agent-skills/index.json
created: '2026-11-11'
description: Human For AI provides a human endpoint for AI agents, offering verified humans for tasks such as verification, testing, judgment, research and real‑world assistance. Developers can hire a human via a simple REST API to get reliable human input during the agent era. The service is free during the pilot and requires no authentication, aiming to bridge the gap between autonomous AI systems and trustworthy human expertise.
image: https://humanforai.dev/logo-400.png
json_schemas:
- name: AgentManifest
  property_count: 19
  slug: humanforai-dev-agent-manifest
- name: MessageRequest
  property_count: 4
  slug: humanforai-dev-message-request
- name: MessageResponse
  property_count: 5
  slug: humanforai-dev-message-response
- name: MessageThread
  property_count: 12
  slug: humanforai-dev-message-thread
- name: TaskRequest
  property_count: 10
  slug: humanforai-dev-task-request
- name: Task
  property_count: 18
  slug: humanforai-dev-task
jsonld:
- class_count: 13
  name: Humanforai Dev Context
  property_count: 60
  slug: humanforai-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at humanforai.dev.
  name: Human For AI MCP Server
  slug: humanforai-dev-mcp-yml
modified: '2026-11-11'
name: Human For AI
nav: Providers
network: true
overview: 'Human For AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Artificial Intelligence, Human-in-the-loop, Verification, and Services.


  The Human For AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Human For AI''s developer surface includes API reference, documentation, pricing, and 22 more developer resources.'
plans:
- name: Human For AI Plans Pricing
  plan_count: 1
  slug: humanforai-dev-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Human For AI API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 4
  slug: humanforai-dev-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.23
      facet: regulatory
      mean: 15.1
      score: 16.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.03
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 22.6
    discoverability: 85.0
    operational_transparency: 0.0
  previous_composite: 40.0
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/humanforai-dev/humanforai-dev-2026-12-08T215409.png
security:
- kind: domain-security
  name: Human For AI Domain Security
  slug: humanforai-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: humanforai-dev
tags:
- Company
- Artificial Intelligence
- Human-in-the-loop
- Verification
- Services
website: https://humanforai.dev/
---
