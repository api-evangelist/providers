---
access_model:
  confidence: high
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 71.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: YouSpot Agentic Access
  operation_count: 33
  slug: youspot-com-agentic-access
  summary_line: 33 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://youspot.com
  baseurl_source: declared
  description: Questions answered from the public pages.
  name: YouSpot Ask API
  slug: youspot-com-ask-api
- baseURL: https://youspot.com
  baseurl_source: declared
  description: What an agent can transact here, and what it cannot.
  name: YouSpot Commerce API
  slug: youspot-com-commerce-api
- baseURL: https://youspot.com
  baseurl_source: declared
  description: Public member profiles.
  name: YouSpot Directory API
  slug: youspot-com-directory-api
- baseURL: https://youspot.com
  baseurl_source: declared
  description: Documents that describe this service to an agent.
  name: YouSpot Discovery API
  slug: youspot-com-discovery-api
- baseURL: https://youspot.com
  baseurl_source: declared
  description: Work that outlives one request, and where to poll for it.
  name: YouSpot Jobs API
  slug: youspot-com-jobs-api
- baseURL: https://youspot.com
  baseurl_source: declared
  description: Model Context Protocol servers, JSON-RPC over streamable HTTP.
  name: YouSpot MCP API
  slug: youspot-com-mcp-api
- baseURL: https://youspot.com
  baseurl_source: declared
  description: The authorization server. See /auth.md for the walkthrough.
  name: YouSpot OAuth API
  slug: youspot-com-oauth-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/youspot-com/capabilities/youspot-com-capability-edges.yml
  title: YouSpot Business Capability Map
  type: CapabilityMap
  url: capabilities/youspot-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/youspot-com/agentic-access/youspot-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/youspot-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/youspot-com/rate-limits/youspot-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/youspot-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/youspot-com/plans/youspot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/youspot-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/youspot-com/rules/youspot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/youspot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/youspot-com/json-ld/youspot-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/youspot-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/youspot-com/vocabulary/youspot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/youspot-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/youspot-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/youspot-com/data-model/youspot-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/youspot-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/youspot-com/conventions/youspot-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/youspot-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/youspot-com/conventions/youspot-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/youspot-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/youspot-com/sandbox/youspot-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/youspot-com-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://youspot.com/security
- group: auth
  href: https://artifacts.apis.io/youspot-com/authentication/youspot-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/youspot-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/youspot-com/lifecycle/youspot-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/youspot-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/youspot-com/lifecycle/youspot-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/youspot-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/youspot-com/errors/youspot-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/youspot-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/youspot-com/conformance/youspot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/youspot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/youspot-com/llms/youspot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/youspot-com-llms.txt
- group: other
  href: https://artifacts.apis.io/youspot-com/a2a/youspot-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/youspot-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/youspot-com/mcp/youspot-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/youspot-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/youspot-com/well-known/youspot-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/youspot-com-security.txt
- group: agent
  href: https://artifacts.apis.io/youspot-com/well-known/youspot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/youspot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/youspot-com/hosts/youspot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/youspot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/youspot-com/vendors/youspot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/youspot-com-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://youspot.com/sandbox
- group: operate
  title: ''
  type: ChangeLog
  url: https://youspot.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://youspot.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/youspot-com/scopes/youspot-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/youspot-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/youspot-com/security/youspot-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/youspot-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/youspot-com/security/youspot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youspot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://youspot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://youspot.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://youspot.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://youspot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://youspot.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://youspot.com/support
created: '2026-11-28'
description: YouSpot is an AI‑native personal CRM that acts as a second brain for solo professionals, founders, investors and consultants. It consolidates all your contacts, conversations and follow‑ups, using AI to remember context and surface relevant information without requiring manual data entry. Users can sign up for free, integrate with email and other tools, and automate workflows through a chat‑driven interface. The platform emphasizes privacy, security and a simple, AI‑first experience for managing personal networks.
image: https://youspot.com/opengraph-image
json_schemas:
- name: AgentCard
  property_count: 14
  slug: youspot-com-agent-card
- name: AuthorizationServerMetadata
  property_count: 12
  slug: youspot-com-authorization-server-metadata
- name: BatchRequest
  property_count: 1
  slug: youspot-com-batch-request
- name: Job
  property_count: 12
  slug: youspot-com-job
- name: McpServerCard
  property_count: 17
  slug: youspot-com-mcp-server-card
- name: SandboxDescriptor
  property_count: 15
  slug: youspot-com-sandbox-descriptor
jsonld:
- class_count: 29
  name: Youspot Com Context
  property_count: 131
  slug: youspot-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at youspot.com requiring OAuth.
  name: YouSpot MCP Server
  slug: youspot-com-mcp-yml
modified: '2026-11-28'
name: YouSpot
nav: Providers
network: true
overview: 'YouSpot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Ask API, Commerce API, Directory API, and 4 more. Tagged areas include Company, Artificial Intelligence, CRM, Personal, and Software-as-a-Service.


  The YouSpot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  YouSpot''s developer surface includes sandbox, authentication, changelog, API reference, documentation, pricing, support, and 30 more developer resources.'
plans:
- name: YouSpot Plans Pricing
  plan_count: 3
  slug: youspot-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: YouSpot Rate Limits
  slug: youspot-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: YouSpot API Rules
  rule_count: 71
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 7
  slug: youspot-com-rules
scopes:
- name: YouSpot Scopes
  scope_count: 1
  slug: youspot-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.38
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 27.3
    discoverability: 85.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: YouSpot Authentication
  slug: youspot-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: YouSpot Domain Security
  slug: youspot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: YouSpot Vulnerability Disclosure
  slug: youspot-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: youspot-com-create-mcp-server
  slug: youspot-com-create-mcp-server
  url: https://artifacts.apis.io/youspot-com/skills/youspot-com-create-mcp-server.md
- name: youspot-com-get-directory-member
  slug: youspot-com-get-directory-member
  url: https://artifacts.apis.io/youspot-com/skills/youspot-com-get-directory-member.md
- name: youspot-com-oauth-client-flow
  slug: youspot-com-oauth-client-flow
  url: https://artifacts.apis.io/youspot-com/skills/youspot-com-oauth-client-flow.md
slug: youspot-com
tags:
- Company
- Artificial Intelligence
- CRM
- Personal
- Software-as-a-Service
- Startups
website: https://youspot.com/
---
