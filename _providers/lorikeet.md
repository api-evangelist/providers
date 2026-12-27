---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Lorikeet AI Agentic Access
  operation_count: 32
  slug: lorikeet-agentic-access
  summary_line: 32 operations · 24 acting
api_count: 2
apis:
- baseURL: https://www.lorikeet.tools
  baseurl_source: declared
  conformant_ops: 1
  description: The Tools API from Lorikeet, for tools.
  name: Lorikeet Tools API
  slug: lorikeet-tools-api
artifact_total: 22
collections:
- collection_type: open
  name: Lorikeet Conversations API
  slug: open-lorikeet-conversations-api
- collection_type: open
  name: Lorikeet Conversations Knowledge API
  slug: open-lorikeet-knowledge-api
- collection_type: open
  name: Lorikeet Conversations Messages API
  slug: open-lorikeet-messages-api
- collection_type: open
  name: Lorikeet Conversations Webhooks API
  slug: open-lorikeet-webhooks-api
- collection_type: open
  name: Lorikeet API
  slug: open-lorikeet
common:
- group: build
  href: https://artifacts.apis.io/lorikeet/packages/lorikeet-packages.yml
  title: ''
  type: SDKs
  url: packages/lorikeet-packages.yml
- group: build
  href: https://artifacts.apis.io/lorikeet/packages/lorikeet-packages.yml
  title: ''
  type: Packages
  url: packages/lorikeet-packages.yml
- group: design
  href: https://artifacts.apis.io/lorikeet/rules/lorikeet-rules.yml
  title: ''
  type: Spectral
  url: rules/lorikeet-rules.yml
- group: design
  href: https://artifacts.apis.io/lorikeet/json-ld/lorikeet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lorikeet-context.jsonld
- group: design
  href: https://artifacts.apis.io/lorikeet/vocabulary/lorikeet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lorikeet-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lorikeet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lorikeet/data-model/lorikeet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lorikeet-data-model.yml
- group: design
  href: https://artifacts.apis.io/lorikeet/errors/lorikeet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lorikeet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lorikeet/conformance/lorikeet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lorikeet-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lorikeet/mcp/lorikeet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lorikeet-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lorikeet/well-known/lorikeet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lorikeet-well-known.yml
- group: other
  href: https://artifacts.apis.io/lorikeet/hosts/lorikeet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lorikeet-hosts.yml
- group: other
  href: https://artifacts.apis.io/lorikeet/vendors/lorikeet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lorikeet-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lorikeet.ai/privacy-pollicy
- group: company
  title: ''
  type: Website
  url: https://lorikeet.ai
- group: other
  href: https://artifacts.apis.io/lorikeet/capabilities/lorikeet-capability-edges.yml
  title: Lorikeet Business Capability Map
  type: CapabilityMap
  url: capabilities/lorikeet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lorikeet/agentic-access/lorikeet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lorikeet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lorikeet/security/lorikeet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lorikeet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lorikeet/authentication/lorikeet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lorikeet-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lorikeetcx
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lorikeetcx.ai/guides/quickstart
- group: commercial
  href: https://artifacts.apis.io/lorikeet/plans/lorikeet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lorikeet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lorikeet/rate-limits/lorikeet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lorikeet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lorikeet/finops/lorikeet-finops.yml
  title: ''
  type: FinOps
  url: finops/lorikeet-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.lorikeetcx.ai/articles
created: '2026-07-01'
description: Lorikeet (Lorikeet CX) is an AI customer support agent built for complex and regulated businesses across chat, email, and voice. Rather than a single chatbot, it uses a workflow / "skills"-based orchestration layer that follows a company's standard operating procedures, calls into helpdesks (Zendesk, Intercom, Front) and internal systems through typed, no-code tools, and produces a per-step audit trail. Its programmatic surface centers on conversations, inbound and outbound webhooks / events, actions/tools, and knowledge ingestion, secured with scoped Bearer/API-key credentials. Full API reference is gated behind an access code, so endpoint detail below is modeled from Lorikeet's public integration and security materials and marked where unconfirmed.
finops:
- has_sources: true
  method: generated
  name: Lorikeet AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: lorikeet-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lorikeet.png
json_schemas:
- name: ChangeCommsInput
  property_count: 8
  slug: lorikeet-change-comms-input
- name: CoverageGapInput
  property_count: 3
  slug: lorikeet-coverage-gap-input
- name: ErlangCInput
  property_count: 12
  slug: lorikeet-erlang-cinput
- name: KbEvaluatorInput
  property_count: 3
  slug: lorikeet-kb-evaluator-input
- name: ResolutionTimeInput
  property_count: 9
  slug: lorikeet-resolution-time-input
- name: ShowTheValueInput
  property_count: 6
  slug: lorikeet-show-the-value-input
jsonld:
- class_count: 76
  name: Lorikeet Context
  property_count: 271
  slug: lorikeet-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lorikeetcx.ai over HTTP.
  name: Lorikeet AI MCP Server
  slug: lorikeet
modified: '2026-07-01'
name: Lorikeet AI
nav: Providers
network: true
overview: 'Lorikeet AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Lorikeet Tools API. Tagged areas include Artificial Intelligence, Customer Service, AI Agents, Support Automation, and Workflows.


  The Lorikeet AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lorikeet AI''s developer surface includes authentication, documentation, engineering blog, and 22 more developer resources.'
plans:
- name: Lorikeet AI Plans Pricing
  plan_count: 1
  slug: lorikeet-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: Lorikeet AI Rate Limits
  slug: lorikeet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Lorikeet AI API Rules
  rule_count: 51
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 5
  slug: lorikeet-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 15.1
      score: 15.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.31
  coverage:
    artifact_dirs: 29
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 12.8
    contract_governance: 35.6
    contract_quality: 79.0
    developer_ergonomics: 33.1
    discoverability: 68.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lorikeet/lorikeet-2026-07-25T225543.png
security:
- kind: authentication
  name: Lorikeet AI Authentication
  slug: lorikeet-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lorikeet AI Domain Security
  slug: lorikeet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: list-tools
  slug: lorikeet-list-tools
  url: https://artifacts.apis.io/lorikeet/skills/lorikeet-list-tools.md
slug: lorikeet
tags:
- Artificial Intelligence
- Customer Service
- AI Agents
- Support Automation
- Workflows
- Help Desk
website: https://lorikeet.ai
---
