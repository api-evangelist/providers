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
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Genkō Agentic Access
  operation_count: 6
  slug: getgenko-com-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://mcp.getgenko.com
  baseurl_source: declared
  description: The Analytics API from Genkō — 1 operation(s) for analytics.
  name: Genkō Analytics API
  slug: getgenko-com-analytics-api
- baseURL: https://mcp.getgenko.com
  baseurl_source: declared
  description: The Mcp API from Genkō — 4 operation(s) for mcp.
  name: Genkō MCP API
  slug: getgenko-com-mcp-api
- baseURL: https://mcp.getgenko.com
  baseurl_source: declared
  description: The Risk API from Genkō — 1 operation(s) for risk.
  name: Genkō Risk API
  slug: getgenko-com-risk-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/getgenko-com/capabilities/getgenko-com-capability-edges.yml
  title: Genkō Business Capability Map
  type: CapabilityMap
  url: capabilities/getgenko-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/getgenko-com/well-known/getgenko-com-getgenko-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getgenko-com-getgenko-security.txt
- group: agent
  href: https://artifacts.apis.io/getgenko-com/agentic-access/getgenko-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getgenko-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getgenko-com/plans/getgenko-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getgenko-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getgenko-com/rules/getgenko-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getgenko-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getgenko-com/json-ld/getgenko-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getgenko-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getgenko-com/vocabulary/getgenko-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getgenko-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getgenko-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getgenko-com/data-model/getgenko-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getgenko-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.getgenko.com/privacy
- group: design
  href: https://artifacts.apis.io/getgenko-com/errors/getgenko-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getgenko-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getgenko-com/conformance/getgenko-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getgenko-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getgenko-com/llms/getgenko-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getgenko-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getgenko-com/a2a/getgenko-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getgenko-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/getgenko-com/mcp/getgenko-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getgenko-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/getgenko-com/well-known/getgenko-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getgenko-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/getgenko-com/well-known/getgenko-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getgenko-com-security.txt
- group: auth
  href: https://artifacts.apis.io/getgenko-com/well-known/getgenko-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getgenko-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/getgenko-com/well-known/getgenko-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getgenko-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/getgenko-com/well-known/getgenko-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getgenko-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getgenko-com/hosts/getgenko-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getgenko-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getgenko-com/vendors/getgenko-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getgenko-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getgenko.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.getgenko.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getgenko.com/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.getgenko.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getgenko.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getgenko.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.getgenko.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getgenko.com/01-getting-started.html
- group: docs
  title: ''
  type: Documentation
  url: https://dev.getgenko.com/
- group: auth
  href: https://artifacts.apis.io/getgenko-com/authentication/getgenko-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getgenko-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getgenko-com/security/getgenko-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getgenko-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getgenko-com/security/getgenko-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getgenko-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getgenko.com/
created: '2026-11-09'
description: 'Genkō is practice scheduling software with a built-in EMR: conflict‑free online booking, a patient portal, signed and locked clinical notes and 74 specialty templates. It offers free‑to‑start plans and integrates with major EMR systems, targeting small to medium clinics seeking streamlined appointment management and electronic medical records.'
image: https://www.getgenko.com/og-image.png
json_schemas:
- name: McpRequest
  property_count: 4
  slug: getgenko-com-mcp-request
- name: McpResponse
  property_count: 4
  slug: getgenko-com-mcp-response
jsonld:
- class_count: 8
  name: Getgenko Com Context
  property_count: 32
  slug: getgenko-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.getgenko.com requiring an API key.
  name: Genkō MCP Server
  slug: getgenko-com-mcp-yml
modified: '2026-11-09'
name: Genkō
nav: Providers
network: true
overview: 'Genkō publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Analytics API, MCP API, and Risk API. Tagged areas include Healthcare, Scheduling, Electronic Health Records, Software-as-a-Service, and Clinics.


  The Genkō catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Genkō''s developer surface includes support, pricing, getting-started guide, documentation, authentication, and 30 more developer resources.'
plans:
- name: Genkō Plans Pricing
  plan_count: 7
  slug: getgenko-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Genkō API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: getgenko-com-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 12.1
      score: 25.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 63.9
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getgenko-com/getgenko-com-2026-12-08T212056.png
security:
- kind: authentication
  name: Genkō Authentication
  slug: getgenko-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Genkō Domain Security
  slug: getgenko-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Genkō Vulnerability Disclosure
  slug: getgenko-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: mcp-operations
  slug: getgenko-com-mcp-operations
  url: https://artifacts.apis.io/getgenko-com/skills/getgenko-com-mcp-operations.md
slug: getgenko-com
tags:
- Healthcare
- Scheduling
- Electronic Health Records
- Software-as-a-Service
- Clinics
website: https://getgenko.com/
---
