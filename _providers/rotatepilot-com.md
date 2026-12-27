---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Rotate Agentic Access
  operation_count: 9
  slug: rotatepilot-com-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://rotatepilot.com
  baseurl_source: declared
  description: Platform info and stats
  name: Rotate Meta API
  slug: rotatepilot-com-meta-api
- baseURL: https://rotatepilot.com
  baseurl_source: declared
  description: Airports, aircraft, and glossary data
  name: Rotate Reference API
  slug: rotatepilot-com-reference-api
- baseURL: https://rotatepilot.com
  baseurl_source: declared
  description: Practice questions and quizzes
  name: Rotate Training API
  slug: rotatepilot-com-training-api
- baseURL: https://rotatepilot.com
  baseurl_source: declared
  description: Live aviation weather
  name: Rotate Weather API
  slug: rotatepilot-com-weather-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/rotatepilot-com/capabilities/rotatepilot-com-capability-edges.yml
  title: Rotate Business Capability Map
  type: CapabilityMap
  url: capabilities/rotatepilot-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rotatepilot-com/agentic-access/rotatepilot-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rotatepilot-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rotatepilot-com/plans/rotatepilot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rotatepilot-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rotatepilot-com/rules/rotatepilot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rotatepilot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rotatepilot-com/json-ld/rotatepilot-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rotatepilot-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rotatepilot-com/vocabulary/rotatepilot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rotatepilot-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rotatepilot-com/data-model/rotatepilot-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rotatepilot-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/rotatepilot-com/errors/rotatepilot-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rotatepilot-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rotatepilot-com/conformance/rotatepilot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rotatepilot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rotatepilot-com/llms/rotatepilot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rotatepilot-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rotatepilot-com/mcp/rotatepilot-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rotatepilot-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/rotatepilot-com/hosts/rotatepilot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rotatepilot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rotatepilot-com/vendors/rotatepilot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rotatepilot-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://rotatepilot.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rotatepilot.com/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://rotatepilot.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rotatepilot.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://rotatepilot.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://rotatepilot.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://rotatepilot.com/guides
- group: company
  title: ''
  type: Blog
  url: https://rotatepilot.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://rotatepilot.com/developers
- group: auth
  href: https://artifacts.apis.io/rotatepilot-com/security/rotatepilot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rotatepilot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rotatepilot.com/
created: '2026-11-23'
description: Rotate is a pilot career platform offering training resources, exam preparation, salary data, and airline recruitment tools. Built by a real airline pilot, it provides comprehensive guides for private, commercial, and airline transport pilot licenses, as well as drone pilot certification across global regions.
image: https://rotatepilot.com/opengraph-image?4b5f618edbb0fad0
json_schemas:
- name: Airport
  property_count: 9
  slug: rotatepilot-com-airport
- name: GlossaryTerm
  property_count: 6
  slug: rotatepilot-com-glossary-term
- name: Metar
  property_count: 9
  slug: rotatepilot-com-metar
jsonld:
- class_count: 3
  name: Rotatepilot Com Context
  property_count: 22
  slug: rotatepilot-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at rotatepilot.com.
  name: Rotate MCP Server
  slug: rotatepilot-com-mcp-yml
modified: '2026-11-23'
name: Rotate
nav: Providers
network: true
overview: 'Rotate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Meta API, Reference API, Training API, and 1 more. Tagged areas include Aviation, Education, Training, Careers, and Pilot.


  The Rotate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rotate''s developer surface includes pricing, documentation, engineering blog, API reference, and 20 more developer resources.'
plans:
- name: Rotate Plans Pricing
  plan_count: 9
  slug: rotatepilot-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Rotate API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: rotatepilot-com-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 18.4
      score: 18.9
      weight: 0.15
    base: 41.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.68
  coverage:
    artifact_dirs: 22
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 4.8
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Rotate Domain Security
  slug: rotatepilot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rotatepilot-com
tags:
- Aviation
- Education
- Training
- Careers
- Pilot
website: https://rotatepilot.com/
---
