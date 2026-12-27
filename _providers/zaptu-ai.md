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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Zaptu Agentic Access
  operation_count: 3
  slug: zaptu-ai-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.zaptu.ai
  baseurl_source: declared
  description: The Health API from Zaptu, for health.
  name: Zaptu Health API
  slug: zaptu-ai-health-api
- baseURL: https://api.zaptu.ai
  baseurl_source: declared
  description: The Intake API from Zaptu, for intake.
  name: Zaptu Intake API
  slug: zaptu-ai-intake-api
- baseURL: https://api.zaptu.ai
  baseurl_source: declared
  description: The Services API from Zaptu, for services.
  name: Zaptu Services API
  slug: zaptu-ai-services-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/zaptu-ai/capabilities/zaptu-ai-capability-edges.yml
  title: Zaptu Business Capability Map
  type: CapabilityMap
  url: capabilities/zaptu-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zaptu-ai/agentic-access/zaptu-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zaptu-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zaptu-ai/rules/zaptu-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/zaptu-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/zaptu-ai/json-ld/zaptu-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zaptu-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/zaptu-ai/vocabulary/zaptu-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zaptu-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zaptu-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zaptu-ai/data-model/zaptu-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zaptu-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/zaptu-ai/errors/zaptu-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zaptu-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zaptu-ai/conformance/zaptu-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zaptu-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zaptu-ai/llms/zaptu-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zaptu-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/zaptu-ai/mcp/zaptu-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zaptu-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zaptu-ai/well-known/zaptu-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zaptu-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zaptu-ai/hosts/zaptu-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zaptu-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/zaptu-ai/vendors/zaptu-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zaptu-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zaptu.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zaptu.ai/privacy/
- group: auth
  href: https://artifacts.apis.io/zaptu-ai/security/zaptu-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zaptu-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zaptu.ai/
created: '2026-11-29'
description: Zaptu is a platform that connects consumers with local home service professionals such as plumbers, cleaners, pest control, HVAC technicians, and handymen. Users submit service requests, which are then forwarded to independent contractors in the relevant area. Zaptu does not perform the work itself but facilitates introductions, allowing homeowners to receive quotes and arrange services directly with the providers. The service emphasizes convenience, a broad range of home maintenance categories, and integration with AI assistants for streamlined requests.
image: https://zaptu.ai/og-image.png
json_schemas:
- name: LeadResponse
  property_count: 6
  slug: zaptu-ai-lead-response
- name: ServiceRequest
  property_count: 19
  slug: zaptu-ai-service-request
jsonld:
- class_count: 4
  name: Zaptu Ai Context
  property_count: 27
  slug: zaptu-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.zaptu.ai.
  name: Zaptu MCP Server
  slug: zaptu-ai-mcp-yml
modified: '2026-11-29'
name: Zaptu
nav: Providers
network: true
overview: 'Zaptu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, Intake API, and Services API. Tagged areas include Home Services, Marketplace, Consumer Platform, Service Requests, and AI Integration.


  The Zaptu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Zaptu API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: zaptu-ai-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.39
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 6.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Zaptu Domain Security
  slug: zaptu-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: zaptu-ai-main
  slug: zaptu-ai-main
  url: https://artifacts.apis.io/zaptu-ai/skills/zaptu-ai-main.md
slug: zaptu-ai
tags:
- Home Services
- Marketplace
- Consumer Platform
- Service Requests
- AI Integration
website: https://zaptu.ai/
---
