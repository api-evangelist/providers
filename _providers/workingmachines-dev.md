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
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Working Machines Agentic Access
  operation_count: 7
  slug: workingmachines-dev-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.workingmachines.dev
  baseurl_source: declared
  description: Action contracts and execution
  name: Working Machines Actions API
  slug: workingmachines-dev-actions-api
- baseURL: https://app.workingmachines.dev
  baseurl_source: declared
  description: Provider and action discovery
  name: Working Machines Catalog API
  slug: workingmachines-dev-catalog-api
- baseURL: https://app.workingmachines.dev
  baseurl_source: declared
  description: Runtime availability
  name: Working Machines Health API
  slug: workingmachines-dev-health-api
- baseURL: https://app.workingmachines.dev
  baseurl_source: declared
  description: Model Context Protocol transport
  name: Working Machines MCP API
  slug: workingmachines-dev-mcp-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/workingmachines-dev/capabilities/workingmachines-dev-capability-edges.yml
  title: Working Machines Business Capability Map
  type: CapabilityMap
  url: capabilities/workingmachines-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workingmachines-dev/agentic-access/workingmachines-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workingmachines-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/workingmachines-dev/plans/workingmachines-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workingmachines-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/workingmachines-dev/rules/workingmachines-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/workingmachines-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/workingmachines-dev/json-ld/workingmachines-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workingmachines-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/workingmachines-dev/vocabulary/workingmachines-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workingmachines-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/workingmachines-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/workingmachines-dev/data-model/workingmachines-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workingmachines-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/workingmachines-dev/conventions/workingmachines-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/workingmachines-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/workingmachines-dev/conventions/workingmachines-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workingmachines-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/workingmachines-dev/errors/workingmachines-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workingmachines-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workingmachines-dev/conformance/workingmachines-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workingmachines-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/workingmachines-dev/llms/workingmachines-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workingmachines-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/workingmachines-dev/well-known/workingmachines-dev-workingmachines-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workingmachines-dev-workingmachines-security.txt
- group: auth
  href: https://artifacts.apis.io/workingmachines-dev/well-known/workingmachines-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workingmachines-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/workingmachines-dev/well-known/workingmachines-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workingmachines-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/workingmachines-dev/hosts/workingmachines-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workingmachines-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/workingmachines-dev/vendors/workingmachines-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workingmachines-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.workingmachines.dev/status
- group: auth
  title: ''
  type: Security
  url: https://www.workingmachines.dev/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.workingmachines.dev/agent-apps/category/media
- group: auth
  href: https://artifacts.apis.io/workingmachines-dev/scopes/workingmachines-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/workingmachines-dev-scopes.yml
- group: auth
  href: https://artifacts.apis.io/workingmachines-dev/authentication/workingmachines-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workingmachines-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/workingmachines-dev/security/workingmachines-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workingmachines-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workingmachines-dev/security/workingmachines-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/workingmachines-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/workingmachines-dev/security/workingmachines-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workingmachines-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://workingmachines.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.workingmachines.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.workingmachines.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.workingmachines.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.workingmachines.dev/docs/sdk
- group: operate
  title: ''
  type: Support
  url: https://www.workingmachines.dev/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/klei30/working-machines
- group: commercial
  title: ''
  type: Pricing
  url: https://www.workingmachines.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workingmachines.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workingmachines.dev/privacy
created: '2026-11-28'
description: Working Machines provides an AI agent integration platform that connects large language model agents to over 1,400 applications and 15,000 structured actions. Through a single Managed Connection Point (MCP) URL, developers can securely invoke actions across services such as Slack, Gmail, GitHub, and many more, without exposing provider credentials. The platform offers a hosted runtime, policy enforcement, logging, and scalable pricing based on successful actions, enabling both experimentation and production workloads for AI‑driven automation.
image: https://www.workingmachines.dev/opengraph-image?312c9e2bcd9410b0
json_schemas:
- name: ActionListResponse
  property_count: 4
  slug: workingmachines-dev-action-list-response
- name: ActionResponse
  property_count: 4
  slug: workingmachines-dev-action-response
- name: ExecutionResponse
  property_count: 4
  slug: workingmachines-dev-execution-response
- name: JsonRpcRequest
  property_count: 4
  slug: workingmachines-dev-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: workingmachines-dev-json-rpc-response
- name: ProviderListResponse
  property_count: 4
  slug: workingmachines-dev-provider-list-response
jsonld:
- class_count: 12
  name: Workingmachines Dev Context
  property_count: 31
  slug: workingmachines-dev-context
layout: provider
modified: '2026-11-28'
name: Working Machines
nav: Providers
network: true
overview: 'Working Machines publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Actions API, Catalog API, Health API, and 1 more. Tagged areas include Artificial Intelligence, Integration, Platform, Agents, and Automation.


  The Working Machines catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Working Machines'' developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 30 more developer resources.'
plans:
- name: Working Machines Plans Pricing
  plan_count: 5
  slug: workingmachines-dev-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Working Machines API Rules
  rule_count: 70
  severity_counts:
    error: 64
    hint: 0
    info: 3
    warn: 3
  slug: workingmachines-dev-rules
scopes:
- name: Working Machines Scopes
  scope_count: 4
  slug: workingmachines-dev-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.98
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 55.2
    discoverability: 85.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Working Machines Authentication
  slug: workingmachines-dev-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Working Machines Domain Security
  slug: workingmachines-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Working Machines Vulnerability Disclosure
  slug: workingmachines-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Working Machines Trust Center
  slug: workingmachines-dev-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: workingmachines-dev-action-execute
  slug: workingmachines-dev-action-execute
  url: https://artifacts.apis.io/workingmachines-dev/skills/workingmachines-dev-action-execute.md
slug: workingmachines-dev
tags:
- Artificial Intelligence
- Integration
- Platform
- Agents
- Automation
- Company
website: https://workingmachines.dev/
---
