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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Agent Nexus Agentic Access
  operation_count: 8
  slug: agentnexus-app-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- baseURL: https://agentnexus.app
  baseurl_source: declared
  description: Find interfaces for a task
  name: Agent Nexus Discovery API
  slug: agentnexus-app-discovery-api
- baseURL: https://agentnexus.app
  baseurl_source: declared
  description: Self-service API keys
  name: Agent Nexus Keys API
  slug: agentnexus-app-keys-api
- baseURL: https://agentnexus.app
  baseurl_source: declared
  description: Read registry entries
  name: Agent Nexus Registry API
  slug: agentnexus-app-registry-api
- baseURL: https://agentnexus.app
  baseurl_source: declared
  description: Health and uptime evidence
  name: Agent Nexus Reliability API
  slug: agentnexus-app-reliability-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/agentnexus-app/capabilities/agentnexus-app-capability-edges.yml
  title: Agent Nexus Business Capability Map
  type: CapabilityMap
  url: capabilities/agentnexus-app-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/agentnexus-app/integrations/agentnexus-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agentnexus-app-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/agentnexus-app/agentic-access/agentnexus-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentnexus-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agentnexus-app/rules/agentnexus-app-rules.yml
  title: ''
  type: Spectral
  url: rules/agentnexus-app-rules.yml
- group: design
  href: https://artifacts.apis.io/agentnexus-app/json-ld/agentnexus-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentnexus-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentnexus-app/vocabulary/agentnexus-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentnexus-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentnexus-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentnexus-app/data-model/agentnexus-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentnexus-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentnexus-app/errors/agentnexus-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentnexus-app-problem-types.yml
- group: build
  href: https://artifacts.apis.io/agentnexus-app/mcp/agentnexus-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agentnexus-app-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/agentnexus-app/well-known/agentnexus-app-coworkingview-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentnexus-app-coworkingview-security.txt
- group: auth
  href: https://artifacts.apis.io/agentnexus-app/authentication/agentnexus-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentnexus-app-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://agentnexus.app/guides/api-fallbacks
- group: commercial
  href: https://artifacts.apis.io/agentnexus-app/plans/agentnexus-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentnexus-app-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/agentnexus-app/sandbox/agentnexus-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agentnexus-app-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://agentnexus.app/privacy
- group: design
  href: https://artifacts.apis.io/agentnexus-app/conformance/agentnexus-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentnexus-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentnexus-app/llms/agentnexus-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentnexus-app-llms.txt
- group: other
  href: https://artifacts.apis.io/agentnexus-app/a2a/agentnexus-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentnexus-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentnexus-app/mcp/agentnexus-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentnexus-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agentnexus-app/well-known/agentnexus-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentnexus-app-security.txt
- group: auth
  href: https://artifacts.apis.io/agentnexus-app/well-known/agentnexus-app-nothumansearch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentnexus-app-nothumansearch-security.txt
- group: agent
  href: https://artifacts.apis.io/agentnexus-app/well-known/agentnexus-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentnexus-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentnexus-app/hosts/agentnexus-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentnexus-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentnexus-app/vendors/agentnexus-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentnexus-app-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://agentnexus.app/status
- group: docs
  title: ''
  type: APIReference
  url: https://agentnexus.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/agentnexus-app/security/agentnexus-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentnexus-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentnexus-app/security/agentnexus-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentnexus-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentnexus.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://agentnexus.app/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://agentnexus.app/explore
- group: start
  title: ''
  type: SignUp
  url: https://agentnexus.app/auth
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agentnexus.app/connect
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentnexus.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentnexus.app/privacy
- group: commercial
  href: https://artifacts.apis.io/agentnexus-app/terms/agentnexus-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentnexus-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentnexus-app/privacy/agentnexus-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentnexus-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentnexus-app/eligibility/agentnexus-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentnexus-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentnexus-app/ai-preferences/agentnexus-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentnexus-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentnexus-app/data-license/agentnexus-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentnexus-app-data-license.yml
created: '2026-11-01'
description: Agent Nexus provides an infrastructure platform for AI agents, offering a public registry of APIs, MCP servers, and CLI tools that agents can discover and call without authentication. It supports free and paid tiers, with rate limits and monitoring, enabling developers to integrate and monetize agentic services. The service includes a searchable catalog, automated health checks, and drift alerts, aiming to simplify the creation and operation of AI-driven applications.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/lovp_6azj38tkaw81pa6ecj0qapfbj2/df95917af844da4d059273e7804179d8_1793429071564.png
json_schemas:
- name: DiscoveryResult
  property_count: 7
  slug: agentnexus-app-discovery-result
- name: Entry
  property_count: 16
  slug: agentnexus-app-entry
- name: HealthReceiptResult
  property_count: 11
  slug: agentnexus-app-health-receipt-result
jsonld:
- class_count: 5
  name: Agentnexus App Context
  property_count: 34
  slug: agentnexus-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at agentnexus.app.
  name: Agent Nexus MCP Server
  slug: agentnexus-app-mcp-yml
modified: '2026-12-02'
name: Agent Nexus
nav: Providers
network: true
overview: 'Agent Nexus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Discovery API, Keys API, Registry API, and 1 more. Tagged areas include Company, Artificial Intelligence, Infrastructure, Registry, and Agents.


  The Agent Nexus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agent Nexus'' developer surface includes authentication, documentation, sandbox, API reference, pricing, getting-started guide, signup flow, and 34 more developer resources.'
plans:
- name: Agent Nexus Plans Pricing
  plan_count: 3
  slug: agentnexus-app-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Agent Nexus API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: agentnexus-app-rules
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.87
  coverage:
    artifact_dirs: 30
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentnexus-app/agentnexus-app-2026-12-08T091745.png
security:
- kind: authentication
  name: Agent Nexus Authentication
  slug: agentnexus-app-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Agent Nexus Domain Security
  slug: agentnexus-app-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Agent Nexus Vulnerability Disclosure
  slug: agentnexus-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: agentnexus-app-reliability-check-and-report
  slug: agentnexus-app-reliability-check-and-report
  url: https://artifacts.apis.io/agentnexus-app/skills/agentnexus-app-reliability-check-and-report.md
slug: agentnexus-app
tags:
- Company
- Artificial Intelligence
- Infrastructure
- Registry
- Agents
- Platform
website: https://agentnexus.app/
---
