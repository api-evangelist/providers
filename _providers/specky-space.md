---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public HTTP surface for AI agents and integrations.
  name: Specky API
  slug: specky-api
- baseURL: https://www.specky.space
  baseurl_source: declared
  description: Specky is an AI-native product workspace. The v1 REST surface mirrors the core workspace operations exposed through the Specky MCP server (https://www.specky.space/api/mcp). Authenticate with a worksp
  name: Specky API API
  slug: specky-api-api
artifact_total: 17
asyncapis:
- description: ''
  name: Specky Space Webhooks
  slug: specky-space-webhooks
common:
- group: design
  href: https://artifacts.apis.io/specky-space/rules/specky-space-rules.yml
  title: ''
  type: Spectral
  url: rules/specky-space-rules.yml
- group: design
  href: https://artifacts.apis.io/specky-space/json-ld/specky-space-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/specky-space-context.jsonld
- group: design
  href: https://artifacts.apis.io/specky-space/vocabulary/specky-space-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/specky-space-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/specky-space/asyncapi/specky-space-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/specky-space-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/specky-space/plans/specky-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/specky-space-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/specky-space/data-model/specky-space-data-model.yml
  title: ''
  type: DataModel
  url: data-model/specky-space-data-model.yml
- group: build
  href: https://artifacts.apis.io/specky-space/cli/specky-space-cli.yml
  title: ''
  type: CLI
  url: cli/specky-space-cli.yml
- group: operate
  href: https://artifacts.apis.io/specky-space/changelog/specky-space-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/specky-space-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.specky.space/security
- group: auth
  href: https://artifacts.apis.io/specky-space/authentication/specky-space-authentication.yml
  title: ''
  type: Authentication
  url: authentication/specky-space-authentication.yml
- group: operate
  href: https://artifacts.apis.io/specky-space/lifecycle/specky-space-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/specky-space-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/specky-space/lifecycle/specky-space-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/specky-space-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/specky-space/errors/specky-space-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/specky-space-problem-types.yml
- group: design
  href: https://artifacts.apis.io/specky-space/conformance/specky-space-conformance.yml
  title: ''
  type: Conformance
  url: conformance/specky-space-conformance.yml
- group: agent
  href: https://artifacts.apis.io/specky-space/llms/specky-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/specky-space-llms.txt
- group: agent
  href: https://artifacts.apis.io/specky-space/mcp/specky-space-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/specky-space-mcp.yml
- group: agent
  href: https://artifacts.apis.io/specky-space/well-known/specky-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/specky-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/specky-space/hosts/specky-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/specky-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/specky-space/vendors/specky-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/specky-space-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.specky.space/help
- group: auth
  title: ''
  type: Security
  url: https://www.specky.space/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.specky.space/tutorials/roadmap
- group: start
  title: ''
  type: Login
  url: https://www.specky.space/login
- group: other
  title: ''
  type: Leadership
  url: https://www.specky.space/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.specky.space/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.specky.space/for-agents/providers/chatgpt
- group: docs
  title: ''
  type: APIReference
  url: https://www.specky.space/llms.txt
- group: auth
  href: https://artifacts.apis.io/specky-space/security/specky-space-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/specky-space-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/specky-space/security/specky-space-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/specky-space-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/specky-space/security/specky-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/specky-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.specky.space/
- group: docs
  title: ''
  type: Documentation
  url: https://www.specky.space/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.specky.space/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.specky.space/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.specky.space/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.specky.space/blog
created: '2026-11-25'
description: Specky provides an AI‑native product system that helps teams make, track, and validate product bets. By ingesting customer calls, feedback, and product data, it drafts specifications with attached evidence and evaluates outcomes after launch. The platform offers features like market‑research insights, ICP positioning, idea validation, feature‑marketing, product‑intelligence, validation pages, and planning tools, all aimed at improving decision‑making and reducing risk for founders, CPOs, and product teams.
image: https://www.specky.space/opengraph-image-pwu6ef?a39cc37d4b269226
json_schemas:
- name: AgentManifest
  property_count: 9
  slug: specky-space-agent-manifest
- name: CodingBriefResponse
  property_count: 8
  slug: specky-space-coding-brief-response
- name: EngineeringRuleRequest
  property_count: 11
  slug: specky-space-engineering-rule-request
- name: EngineeringRuleUpdateRequest
  property_count: 11
  slug: specky-space-engineering-rule-update-request
- name: SignalCreateRequest
  property_count: 8
  slug: specky-space-signal-create-request
- name: SignalCreateResponse
  property_count: 4
  slug: specky-space-signal-create-response
jsonld:
- class_count: 62
  name: Specky Space Context
  property_count: 151
  slug: specky-space-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.specky.space requiring OAuth.
  name: Specky MCP Server
  slug: specky-space-mcp-yml
modified: '2026-11-25'
name: Specky
nav: Providers
network: true
overview: 'Specky publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Artificial Intelligence, Product Management, Software-as-a-Service, Startups, and Collaboration.


  The Specky catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Specky''s developer surface includes CLI, changelog, authentication, support, getting-started guide, API reference, documentation, and 29 more developer resources.'
plans:
- name: Specky Plans Pricing
  plan_count: 3
  slug: specky-space-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Specky API Rules
  rule_count: 69
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 8
  slug: specky-space-rules
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.8
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 64.9
    developer_ergonomics: 55.8
    discoverability: 76.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Specky Authentication
  slug: specky-space-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Specky Domain Security
  slug: specky-space-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Specky Vulnerability Disclosure
  slug: specky-space-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Specky Trust Center
  slug: specky-space-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: specky-space
tags:
- Artificial Intelligence
- Product Management
- Software-as-a-Service
- Startups
- Collaboration
website: https://www.specky.space/
---
