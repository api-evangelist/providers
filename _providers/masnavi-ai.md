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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Masnavi.ai Agentic Access
  operation_count: 17
  slug: masnavi-ai-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- baseURL: https://masnavi.ai
  baseurl_source: declared
  description: The rest API from Masnavi.ai — 17 operation(s) for rest.
  name: Masnavi.ai Rest API
  slug: masnavi-ai-rest-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/masnavi-ai/capabilities/masnavi-ai-capability-edges.yml
  title: Masnavi.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/masnavi-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/masnavi-ai/agentic-access/masnavi-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/masnavi-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/masnavi-ai/rules/masnavi-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/masnavi-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/masnavi-ai/json-ld/masnavi-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/masnavi-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/masnavi-ai/vocabulary/masnavi-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/masnavi-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/masnavi-ai/data-model/masnavi-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/masnavi-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/masnavi-ai/errors/masnavi-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/masnavi-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/masnavi-ai/conformance/masnavi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/masnavi-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/masnavi-ai/llms/masnavi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/masnavi-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/masnavi-ai/mcp/masnavi-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/masnavi-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/masnavi-ai/mcp/masnavi-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/masnavi-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/masnavi-ai/hosts/masnavi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/masnavi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/masnavi-ai/vendors/masnavi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/masnavi-ai-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://masnavi.ai/docs
- group: auth
  href: https://artifacts.apis.io/masnavi-ai/security/masnavi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/masnavi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://masnavi.ai/
created: '2026-11-18'
description: Masnavi.ai provides a multilingual AI-powered platform that reads, translates, and explains the poetry of Rumi’s Masnavi. Users can search the complete text, ask questions in many languages, and receive contextual answers drawn directly from the verses. The service offers both a public web interface and machine-accessible APIs (MCP and REST) for integration into AI assistants, enabling automated retrieval, citation, and interpretation of the Masnavi across languages.
jsonld:
- class_count: 24
  name: Masnavi Ai Context
  property_count: 59
  slug: masnavi-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at masnavi.ai.
  name: Masnavi.ai MCP Server
  slug: masnavi-ai-mcp-yml
modified: '2026-11-18'
name: Masnavi.ai
nav: Providers
network: true
overview: 'Masnavi.ai publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Rest API. Tagged areas include Company, Artificial Intelligence, Poetry, Multilingual, and OpenAPI.


  The Masnavi.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Masnavi.ai''s developer surface includes API reference and 15 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Masnavi.ai API Rules
  rule_count: 56
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 5
  slug: masnavi-ai-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 26.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.08
  coverage:
    artifact_dirs: 20
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 7.0
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/masnavi-ai/masnavi-ai-2026-12-08T230447.png
security:
- kind: domain-security
  name: Masnavi.ai Domain Security
  slug: masnavi-ai-domain-security
  summary_line: TLSv1.3
slug: masnavi-ai
tags:
- Company
- Artificial Intelligence
- Poetry
- Multilingual
- OpenAPI
website: https://masnavi.ai/
---
