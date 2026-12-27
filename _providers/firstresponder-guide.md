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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read‑only control‑plane API for the guide registry, providing taxonomy and capability spine data.
  name: Guide Registry API
  slug: guide-registry-api
- description: 'First Responder Guide API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: First Responder Guide API
  slug: firstresponder-guide-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/firstresponder-guide/rules/firstresponder-guide-rules.yml
  title: ''
  type: Spectral
  url: rules/firstresponder-guide-rules.yml
- group: design
  href: https://artifacts.apis.io/firstresponder-guide/json-ld/firstresponder-guide-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/firstresponder-guide-context.jsonld
- group: design
  href: https://artifacts.apis.io/firstresponder-guide/vocabulary/firstresponder-guide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/firstresponder-guide-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/firstresponder-guide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/firstresponder-guide/data-model/firstresponder-guide-data-model.yml
  title: ''
  type: DataModel
  url: data-model/firstresponder-guide-data-model.yml
- group: design
  href: https://artifacts.apis.io/firstresponder-guide/conformance/firstresponder-guide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firstresponder-guide-conformance.yml
- group: agent
  href: https://artifacts.apis.io/firstresponder-guide/llms/firstresponder-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firstresponder-guide-llms.txt
- group: agent
  href: https://artifacts.apis.io/firstresponder-guide/mcp/firstresponder-guide-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/firstresponder-guide-mcp.yml
- group: other
  href: https://artifacts.apis.io/firstresponder-guide/hosts/firstresponder-guide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firstresponder-guide-hosts.yml
- group: other
  href: https://artifacts.apis.io/firstresponder-guide/vendors/firstresponder-guide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firstresponder-guide-vendors.yml
- group: auth
  href: https://artifacts.apis.io/firstresponder-guide/security/firstresponder-guide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firstresponder-guide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firstresponder.guide/
- group: docs
  title: ''
  type: Documentation
  url: https://firstresponder.guide/guides
- group: docs
  title: ''
  type: APIReference
  url: https://firstresponder.guide/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://firstresponder.guide/about
- group: operate
  title: ''
  type: Support
  url: https://firstresponder.guide/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firstresponder.guide/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firstresponder.guide/privacy
- group: start
  title: ''
  type: SignUp
  url: https://firstresponder.guide/account?next=%2F
coverage:
  detail: OpenAPI spec is hosted on bicycle.guide, not on firstresponder.guide, so no owned contract was found.
  evidence:
  - status: 200
    url: https://firstresponder.guide/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: First Responder Guide provides a comprehensive, publicly accessible resource for public‑safety professionals, offering curated guides, best‑practice articles, and tools to improve resilience, decision‑making, and community health. The site aggregates expertise across emergency response, health, and safety, delivering actionable insights for first responders and their organizations.
image: https://firstresponder.guide/opengraph-image-1oy18k?29435694197f5727
json_schemas:
- name: GetApiV1GuidesResponse
  property_count: 3
  slug: firstresponder-guide-get-api-v1-guides-response
jsonld:
- class_count: 1
  name: Firstresponder Guide Context
  property_count: 0
  slug: firstresponder-guide-context
layout: provider
mcp_servers:
- description: Remote MCP server at firstresponder.guide.
  name: First Responder Guide MCP Server
  slug: firstresponder-guide-mcp-yml
modified: '2026-11-08'
name: First Responder Guide
nav: Providers
network: true
overview: 'First Responder Guide is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Public Safety, Guides, Education, Resilience, and Community.


  The First Responder Guide catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  First Responder Guide''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, and 14 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: First Responder Guide API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: firstresponder-guide-rules
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 18.4
      score: 10.6
      weight: 0.15
    base: 22.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.0
  coverage:
    artifact_dirs: 16
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 13.8
    contract_governance: 22.0
    contract_quality: 19.6
    developer_ergonomics: 26.0
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 21.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: First Responder Guide Domain Security
  slug: firstresponder-guide-domain-security
  summary_line: TLSv1.3 · HSTS
slug: firstresponder-guide
tags:
- Public Safety
- Guides
- Education
- Resilience
- Community
website: https://firstresponder.guide/
---
