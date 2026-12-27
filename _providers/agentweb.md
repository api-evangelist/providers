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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Agent Web Labs, Inc. Agentic Access
  operation_count: 36
  slug: agentweb-agentic-access
  summary_line: 36 operations · 17 acting
api_count: 1
apis:
- baseURL: https://mcp.agentweb.us
  baseurl_source: declared
  description: Privacy-preserving attribution for agent-originated discovery and conversion events.
  name: Agent Web Labs, Inc. Agent Traffic API
  slug: agentweb-agent-traffic-api
- baseURL: https://mcp.agentweb.us
  baseurl_source: declared
  description: Hosted checkout, signed fulfillment, customer billing, credit balances, and execution-credit contracts.
  name: Agent Web Labs, Inc. Billing API
  slug: agentweb-billing-api
- baseURL: https://mcp.agentweb.us
  baseurl_source: declared
  description: Unauthenticated metadata for agents and integration scanners.
  name: Agent Web Labs, Inc. Discovery API
  slug: agentweb-discovery-api
- baseURL: https://mcp.agentweb.us
  baseurl_source: declared
  description: MCP Streamable HTTP transport and public tool metadata.
  name: Agent Web Labs, Inc. MCP API
  slug: agentweb-mcp-api
- baseURL: https://mcp.agentweb.us
  baseurl_source: declared
  description: Agent-native registration and API key bootstrap.
  name: Agent Web Labs, Inc. Onboarding API
  slug: agentweb-onboarding-api
- baseURL: https://mcp.agentweb.us
  baseurl_source: declared
  description: Policy, sandbox, action catalog, and schema map metadata for agents.
  name: Agent Web Labs, Inc. Policy API
  slug: agentweb-policy-api
- baseURL: https://mcp.agentweb.us
  baseurl_source: declared
  description: Runtime endpoints for reading pages and discovering mapped workflows.
  name: Agent Web Labs, Inc. Runtime API
  slug: agentweb-runtime-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/agentweb/capabilities/agentweb-capability-edges.yml
  title: Agent Web Labs, Inc. Business Capability Map
  type: CapabilityMap
  url: capabilities/agentweb-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agentweb/agentic-access/agentweb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentweb-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agentweb/rules/agentweb-rules.yml
  title: ''
  type: Spectral
  url: rules/agentweb-rules.yml
- group: design
  href: https://artifacts.apis.io/agentweb/json-ld/agentweb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentweb-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentweb/vocabulary/agentweb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentweb-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentweb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentweb/data-model/agentweb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentweb-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentweb/conventions/agentweb-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentweb-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentweb/conventions/agentweb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentweb-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentweb/authentication/agentweb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentweb-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentweb/errors/agentweb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentweb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentweb/conformance/agentweb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentweb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentweb/llms/agentweb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentweb-llms.txt
- group: other
  href: https://artifacts.apis.io/agentweb/a2a/agentweb-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentweb-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentweb/well-known/agentweb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentweb-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentweb/hosts/agentweb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentweb-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentweb/vendors/agentweb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentweb-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agentweb.us/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.agentweb.us/status
- group: start
  title: ''
  type: SignUp
  url: https://www.agentweb.us/signup
- group: auth
  title: ''
  type: Security
  url: https://www.agentweb.us/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agentweb.us/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agentweb.us/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgentWeb-Labs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.agentweb.us/developers
- group: company
  title: ''
  type: Blog
  url: https://www.agentweb.us/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.agentweb.us/for/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agentweb.us/
- group: docs
  title: ''
  type: APIReference
  url: https://www.agentweb.us/api-reference
- group: auth
  href: https://artifacts.apis.io/agentweb/security/agentweb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentweb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agentweb.us
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentweb-labs/agentweb-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentweb.us/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.agentweb.us/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.agentweb.us/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.agentweb.us/.well-known/agent-skills/index.json
created: '2026-12-06'
description: Agent Web Labs, Inc. provides reliable web infrastructure that enables AI agents to perform verified actions on real websites, including sites that require authentication, 2FA, or bot protection. Their platform offers a Managed Control Plane (MCP) server and REST APIs that abstract complex web interactions, allowing developers to integrate web‑based tasks into AI workflows without building custom scrapers. Founded in 2026, AgentWeb serves use‑cases such as automated LinkedIn outreach, Amazon purchasing, and other signed‑in web operations, emphasizing security, compliance, and ease of integration.
image: https://www.agentweb.us/agentweb-social-card-2026-10.jpg
json_schemas:
- name: BillingAccount
  property_count: 15
  slug: agentweb-billing-account
- name: BillingAutoTopupState
  property_count: 11
  slug: agentweb-billing-auto-topup-state
- name: BillingPublicCatalog
  property_count: 5
  slug: agentweb-billing-public-catalog
- name: ExecuteResponse
  property_count: 10
  slug: agentweb-execute-response
- name: SiteDirectoryPage
  property_count: 7
  slug: agentweb-site-directory-page
- name: UsageResponse
  property_count: 9
  slug: agentweb-usage-response
jsonld:
- class_count: 49
  name: Agentweb Context
  property_count: 202
  slug: agentweb-context
layout: provider
modified: '2026-12-06'
name: Agent Web Labs, Inc.
nav: Providers
network: true
overview: 'Agent Web Labs, Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agent Traffic API, Billing API, Discovery API, and 4 more. Tagged areas include Browser Automation, AI Agent Tools, MCP API, Signed‑in Site Actions, and Task Execution.


  The Agent Web Labs, Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agent Web Labs, Inc.''s developer surface includes authentication, signup flow, pricing, engineering blog, getting-started guide, documentation, API reference, and 29 more developer resources.'
plans:
- name: Agent Web Labs, Inc. Plans Pricing
  plan_count: 0
  slug: agentweb-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Agent Web Labs, Inc. API Rules
  rule_count: 63
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 10
  slug: agentweb-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.98
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentweb/agentweb-2026-12-08T091911.png
security:
- kind: authentication
  name: Agent Web Labs, Inc. Authentication
  slug: agentweb-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Agent Web Labs, Inc. Domain Security
  slug: agentweb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: agentweb-billing-purchase
  slug: agentweb-billing-purchase
  url: https://artifacts.apis.io/agentweb/skills/agentweb-billing-purchase.md
- name: agentweb-execute-action-workflow
  slug: agentweb-execute-action-workflow
  url: https://artifacts.apis.io/agentweb/skills/agentweb-execute-action-workflow.md
- name: agentweb-onboarding
  slug: agentweb-onboarding
  url: https://artifacts.apis.io/agentweb/skills/agentweb-onboarding.md
slug: agentweb
tags:
- Browser Automation
- AI Agent Tools
- MCP API
- Signed‑in Site Actions
- Task Execution
- Developer Platform
website: https://www.agentweb.us
---
