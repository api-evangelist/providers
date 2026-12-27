---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Callable API as described in OpenAPI spec.
  name: Callable API
  slug: callable-api
- baseURL: https://getcallable.dev
  baseurl_source: declared
  description: Humans as a function for AI agents. Submit real-world tasks (phone calls, UGC video, form filling, account verification, authentic posting) to vetted human operators and receive structured results.
  name: Callable API API
  slug: callable-api-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/getcallable-dev/rules/getcallable-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/getcallable-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/getcallable-dev/json-ld/getcallable-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getcallable-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/getcallable-dev/vocabulary/getcallable-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getcallable-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getcallable-dev/conformance/getcallable-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getcallable-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getcallable-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getcallable-dev/data-model/getcallable-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getcallable-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/getcallable-dev/errors/getcallable-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getcallable-dev-problem-types.yml
- group: build
  href: https://artifacts.apis.io/getcallable-dev/mcp/getcallable-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/getcallable-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getcallable-dev/mcp/getcallable-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getcallable-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getcallable-dev/well-known/getcallable-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getcallable-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/getcallable-dev/hosts/getcallable-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcallable-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/getcallable-dev/vendors/getcallable-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getcallable-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getcallable-dev/security/getcallable-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcallable-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcallable.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://getcallable.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://getcallable.dev/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcallable.dev/privacy
- group: start
  title: ''
  type: SignUp
  url: https://getcallable.dev/signup
created: '2026-11-09'
description: Callable provides an API that enables AI agents to outsource verification tasks to human operators. Agents can submit tasks such as account verification, KYC checks, or platform sign‑ins, and receive structured JSON results with optional screenshots. The service supports Stripe’s Machine Payments Protocol for seamless, no‑redirect payments, and offers a public registration endpoint without prior API keys. Pricing is pay‑as‑you‑go at $39 per verification.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/ODHq5tr1q4TbpoO03xBSfc6Ceuo1/social-images/social-1777810084917-Callable.webp
json_schemas:
- name: TaskRequest
  property_count: 9
  slug: getcallable-dev-task-request
- name: TaskResponse
  property_count: 6
  slug: getcallable-dev-task-response
jsonld:
- class_count: 3
  name: Getcallable Dev Context
  property_count: 17
  slug: getcallable-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at getcallable.dev.
  name: Callable MCP Server
  slug: getcallable-dev-mcp-yml
modified: '2026-11-09'
name: Callable
nav: Providers
network: true
overview: 'Callable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Account Verification, KYC, AI Agents, Identity Verification, and Stripe MPP.


  The Callable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Callable''s developer surface includes documentation, getting-started guide, signup flow, and 15 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Callable API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: getcallable-dev-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.15
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 58.8
    developer_ergonomics: 22.7
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 31.1
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getcallable-dev/getcallable-dev-2026-12-08T212010.png
security:
- kind: domain-security
  name: Callable Domain Security
  slug: getcallable-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-task
  slug: getcallable-dev-createTask
  url: https://artifacts.apis.io/getcallable-dev/skills/getcallable-dev-createTask.md
slug: getcallable-dev
tags:
- Account Verification
- KYC
- AI Agents
- Identity Verification
- Stripe MPP
website: https://getcallable.dev/
---
