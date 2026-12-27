---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://handflow.io/api
  baseurl_source: declared
  description: JSON HTTP API for submitting a real-world work request (email, city, details, who, language) or signing a person up to earn as a Handflow worker. Both submissions return 201 with an id and status; Han
  name: Handflow Requests API
  slug: handflow-requests-api
- description: Remote streamable-HTTP MCP server that lets an AI agent request real-world work (request_early_access) or sign a person up to earn (sign_up_to_earn). No authentication is documented; replies arrive by
  name: Handflow MCP Server
  slug: handflow-mcp-server
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/handflow-io/rate-limits/handflow-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/handflow-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/handflow-io/rules/handflow-io-rules.yml
  title: ''
  type: Spectral
  url: rules/handflow-io-rules.yml
- group: design
  href: https://artifacts.apis.io/handflow-io/json-ld/handflow-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/handflow-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/handflow-io/vocabulary/handflow-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/handflow-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/handflow-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/handflow-io/data-model/handflow-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/handflow-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/handflow-io/conventions/handflow-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/handflow-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/handflow-io/authentication/handflow-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/handflow-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/handflow-io/errors/handflow-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/handflow-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/handflow-io/conformance/handflow-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/handflow-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/handflow-io/overlays/handflow-io-requests-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/handflow-io-requests-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/handflow-io/llms/handflow-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/handflow-io-llms.txt
- group: build
  href: https://artifacts.apis.io/handflow-io/mcp/handflow-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/handflow-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/handflow-io/mcp/handflow-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/handflow-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/handflow-io/hosts/handflow-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/handflow-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/handflow-io/vendors/handflow-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/handflow-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/handflow-io/security/handflow-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handflow-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://handflow.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://handflow.io/#agents
- group: docs
  title: ''
  type: Documentation
  url: https://handflow.io/llms.txt
- group: start
  title: ''
  type: SignUp
  url: https://handflow.io/earn
- group: commercial
  title: ''
  type: TermsOfService
  url: https://handflow.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://handflow.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://handflow.io/privacy
created: '2026-12-25'
description: 'Handflow is a New York City-based service that gets real-world tasks done by identity-verified independent people, ordered by a person or by their AI agent: visits and photos at businesses open to the public, pickups and deliveries between businesses, USPS-tracked shipping, and small multi-skill teams. Agents submit work requests through a remote MCP server, a JSON HTTP API or email; Handflow replies by email with up to three priced options and a Stripe payment link, delivers proof of every task, and refunds work that is not completed. Workers can also be signed up to earn through the same surfaces.'
image: https://handflow.io/favicon.svg
json_schemas:
- name: PostApiRequestsRequest
  property_count: 5
  slug: handflow-io-post-api-requests-request
- name: PostApiRequestsResponse
  property_count: 3
  slug: handflow-io-post-api-requests-response
- name: PostApiWorkersRequest
  property_count: 5
  slug: handflow-io-post-api-workers-request
- name: PostApiWorkersResponse
  property_count: 3
  slug: handflow-io-post-api-workers-response
jsonld:
- class_count: 4
  name: Handflow Io Context
  property_count: 9
  slug: handflow-io-context
layout: provider
mcp_servers:
- description: Remote streamable-HTTP MCP server documented in llms.txt and on the homepage "For agents" section. initialize and tools/list answered anonymously on 2026-12-25 (HTTP 200, text/event-stream); tools wer
  name: Handflow MCP Server
  slug: handflow
modified: '2026-12-25'
name: Handflow
nav: Providers
network: true
overview: 'Handflow is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Requests API, and 1 more. Tagged areas include Company, Gig Economy, Task Marketplace, Local Services, and AI Agents.


  The Handflow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Handflow''s developer surface includes authentication, documentation, signup flow, and 21 more developer resources.'
plans:
- name: Handflow Plans Pricing
  plan_count: 0
  slug: handflow-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Handflow Rate Limits
  slug: handflow-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Handflow API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: handflow-io-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 31.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.93
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 22.6
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Handflow Authentication
  slug: handflow-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Handflow Domain Security
  slug: handflow-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: request-real-world-task
  slug: handflow-io-request-real-world-task
  url: https://artifacts.apis.io/handflow-io/skills/handflow-io-request-real-world-task.md
- name: sign-up-worker
  slug: handflow-io-sign-up-worker
  url: https://artifacts.apis.io/handflow-io/skills/handflow-io-sign-up-worker.md
slug: handflow-io
tags:
- Company
- Gig Economy
- Task Marketplace
- Local Services
- AI Agents
- MCP
- Errands
- Delivery
website: https://handflow.io/
---
