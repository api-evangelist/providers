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
  - scopes
  - rate-limits
  - security
  - sandbox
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: CyberForward Agentic Access
  operation_count: 23
  slug: cyberforward-us-agentic-access
  summary_line: 23 operations · 14 acting
api_count: 2
apis:
- baseURL: https://cyberforward.us/agents
  baseurl_source: declared
  description: The Account API from CyberForward, for account.
  name: CyberForward Account API
  slug: cyberforward-us-account-api
- baseURL: https://cyberforward.us/agents
  baseurl_source: declared
  description: The Receipts API from CyberForward, for receipts.
  name: CyberForward Receipts API
  slug: cyberforward-us-receipts-api
- baseURL: https://cyberforward.us/agents
  baseurl_source: declared
  description: The Tools API from CyberForward, for tools.
  name: CyberForward Tools API
  slug: cyberforward-us-tools-api
- baseURL: https://cyberforward.us/agents
  baseurl_source: declared
  description: The Top Up API from CyberForward, for top up.
  name: CyberForward Top Up API
  slug: cyberforward-us-top-up-api
artifact_total: 17
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://cyberforward.us/agents/mcp
- group: agent
  href: https://artifacts.apis.io/cyberforward-us/agentic-access/cyberforward-us-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cyberforward-us-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cyberforward-us/rate-limits/cyberforward-us-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cyberforward-us-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cyberforward-us/plans/cyberforward-us-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cyberforward-us-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cyberforward-us/rules/cyberforward-us-rules.yml
  title: ''
  type: Spectral
  url: rules/cyberforward-us-rules.yml
- group: design
  href: https://artifacts.apis.io/cyberforward-us/json-ld/cyberforward-us-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cyberforward-us-context.jsonld
- group: design
  href: https://artifacts.apis.io/cyberforward-us/vocabulary/cyberforward-us-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cyberforward-us-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cyberforward-us/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cyberforward-us/data-model/cyberforward-us-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cyberforward-us-data-model.yml
- group: design
  href: https://artifacts.apis.io/cyberforward-us/conventions/cyberforward-us-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cyberforward-us-conventions.yml
- group: design
  href: https://artifacts.apis.io/cyberforward-us/conventions/cyberforward-us-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cyberforward-us-conventions.yml
- group: start
  href: https://artifacts.apis.io/cyberforward-us/sandbox/cyberforward-us-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cyberforward-us-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/cyberforward-us/scopes/cyberforward-us-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cyberforward-us-scopes.yml
- group: design
  href: https://artifacts.apis.io/cyberforward-us/errors/cyberforward-us-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cyberforward-us-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cyberforward-us/errors/cyberforward-us-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cyberforward-us-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cyberforward-us/conformance/cyberforward-us-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cyberforward-us-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cyberforward-us/llms/cyberforward-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyberforward-us-llms.txt
- group: agent
  href: https://artifacts.apis.io/cyberforward-us/llms/cyberforward-us-agent-desk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyberforward-us-agent-desk-llms.txt
- group: build
  href: https://artifacts.apis.io/cyberforward-us/mcp/cyberforward-us-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cyberforward-us-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/cyberforward-us/hosts/cyberforward-us-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cyberforward-us-hosts.yml
- group: build
  href: https://artifacts.apis.io/cyberforward-us/integrations/cyberforward-us-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cyberforward-us-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/cyberforward-us/authentication/cyberforward-us-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cyberforward-us-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cyberforward-us/security/cyberforward-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyberforward-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cyberforward.us/
- group: docs
  title: ''
  type: Documentation
  url: https://cyberforward.us/agents/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://cyberforward.us/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.cyberforward.us/login
- group: start
  title: ''
  type: SignUp
  url: https://app.cyberforward.us/start?plan=core
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cyberforward.us/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cyberforward.us/terms.html
- group: auth
  title: ''
  type: Security
  url: https://cyberforward.us/security/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cyberforward.us/agents/
- group: docs
  title: ''
  type: APIReference
  url: https://cyberforward.us/agents/docs
- group: operate
  title: ''
  type: Support
  url: https://cyberforward.us/contact.html
- group: company
  title: ''
  type: Blog
  url: https://cyberforward.us/articles.html
- group: build
  title: ''
  type: Integrations
  url: https://cyberforward.us/integrations/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://cyberforward.us/privacy.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cyberforward.us/privacy.html
- group: other
  title: ''
  type: DataResidency
  url: https://cyberforward.us/security/
- group: other
  title: ''
  type: AITransparency
  url: https://cyberforward.us/privacy.html
created: '2026-12-24'
description: 'CyberForward (sold by WebPOS LLC, Colorado) is a freight-forwarding platform for independent freight forwarders and NVOCCs covering CRM, quotes, shipments, documents, a customer portal and cartage, with the CapacitySim warehouse digital twin. Its Agent Desk product exposes shipping and trade tools to AI agents over a remote MCP server and a REST API described in OpenAPI 3.1: US domestic parcel rates and labels, US Consolidated Screening List denied-party screening, freight quote requests, a warehouse capacity check, and read access to a customer''s own CyberForward workspace, paid for with prepaid US dollar credits.'
image: https://cyberforward.us/agents/assets/favicon.svg
jsonld:
- class_count: 1
  name: Cyberforward Us Context
  property_count: 2
  slug: cyberforward-us-context
layout: provider
mcp_servers:
- description: ''
  name: CyberForward MCP Server
  slug: mcp
modified: '2026-12-24'
name: CyberForward
nav: Providers
network: true
overview: 'CyberForward publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Receipts API, Tools API, and 1 more. Tagged areas include Company, Freight Forwarding, Logistics, Shipping, and Sanctions Screening.


  The CyberForward catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CyberForward''s developer surface includes sandbox, authentication, documentation, pricing, signup flow, API reference, support, and 33 more developer resources.'
plans:
- name: CyberForward Plans Pricing
  plan_count: 4
  slug: cyberforward-us-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 6
  name: CyberForward Rate Limits
  slug: cyberforward-us-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: CyberForward API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 5
    warn: 5
  slug: cyberforward-us-rules
scopes:
- name: CyberForward Scopes
  scope_count: 5
  slug: cyberforward-us-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.59
      facet: regulatory
      mean: 15.1
      score: 45.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.37
  coverage:
    artifact_dirs: 24
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 38.1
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
    score: 45.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CyberForward Authentication
  slug: cyberforward-us-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CyberForward Domain Security
  slug: cyberforward-us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: request-freight-quote
  slug: cyberforward-us-request-freight-quote
  url: https://artifacts.apis.io/cyberforward-us/skills/cyberforward-us-request-freight-quote.md
- name: screen-denied-party
  slug: cyberforward-us-screen-denied-party
  url: https://artifacts.apis.io/cyberforward-us/skills/cyberforward-us-screen-denied-party.md
- name: ship-a-us-parcel
  slug: cyberforward-us-ship-a-us-parcel
  url: https://artifacts.apis.io/cyberforward-us/skills/cyberforward-us-ship-a-us-parcel.md
- name: workspace-quote-requests
  slug: cyberforward-us-workspace-quote-requests
  url: https://artifacts.apis.io/cyberforward-us/skills/cyberforward-us-workspace-quote-requests.md
slug: cyberforward-us
tags:
- Company
- Freight Forwarding
- Logistics
- Shipping
- Sanctions Screening
- MCP
- AI Agents
- Warehousing
website: https://cyberforward.us/
---
