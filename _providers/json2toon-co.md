---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides endpoints for converting JSON to TOON format and related data transformations. Documented at https://json2toon.co/docs/toon-api.
  name: JSON to TOON API
  slug: json-to-toon
- description: 'JSON to TOON Converter API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: JSON to TOON Converter API
  slug: json2toon-co-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/json2toon-co/plans/json2toon-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/json2toon-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/json2toon-co/rules/json2toon-co-rules.yml
  title: ''
  type: Spectral
  url: rules/json2toon-co-rules.yml
- group: design
  href: https://artifacts.apis.io/json2toon-co/json-ld/json2toon-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/json2toon-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/json2toon-co/vocabulary/json2toon-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/json2toon-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/json2toon-co/data-model/json2toon-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/json2toon-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/json2toon-co/conformance/json2toon-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/json2toon-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/json2toon-co/llms/json2toon-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/json2toon-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/json2toon-co/mcp/json2toon-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/json2toon-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/json2toon-co/well-known/json2toon-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/json2toon-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/json2toon-co/hosts/json2toon-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/json2toon-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/json2toon-co/vendors/json2toon-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/json2toon-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://json2toon.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://json2toon.co/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://json2toon.co/changelog
- group: company
  title: ''
  type: Blog
  url: https://json2toon.co/blog
- group: auth
  href: https://artifacts.apis.io/json2toon-co/security/json2toon-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/json2toon-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://json2toon.co/
- group: docs
  title: ''
  type: Documentation
  url: https://json2toon.co/api/doc
- group: docs
  title: ''
  type: APIReference
  url: https://json2toon.co/api-docs
- group: agent
  title: ''
  type: llms.txt
  url: https://json2toon.co/llms.txt
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://json2toon.co/.well-known/agent-skills/index.json
created: '2026-11-13'
description: JSON to TOON Converter provides a free online tool that transforms JSON data into the TOON format, a compact representation designed to reduce large language model token usage by about 43%. The service runs entirely in the browser, ensuring user data never leaves the client, and also supports CSV, YAML, XML, and TONL inputs. It targets developers and AI practitioners seeking efficient data handling for LLM prompts.
image: https://json2toon.co/og-image.png
json_schemas:
- name: PostApiV1ToonRequest
  property_count: 2
  slug: json2toon-co-post-api-v1-toon-request
jsonld:
- class_count: 1
  name: Json2Toon Co Context
  property_count: 2
  slug: json2toon-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at json2toon.co.
  name: JSON to TOON Converter MCP Server
  slug: json2toon-co-mcp-yml
modified: '2026-11-13'
name: JSON to TOON Converter
nav: Providers
network: true
overview: 'JSON to TOON Converter is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Conversion, JSON, and LLM Optimization.


  The JSON to TOON Converter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JSON to TOON Converter''s developer surface includes changelog, engineering blog, documentation, API reference, and 17 more developer resources.'
plans:
- name: JSON to TOON Converter Plans Pricing
  plan_count: 3
  slug: json2toon-co-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: JSON to TOON Converter API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: json2toon-co-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 29.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.47
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.2
    catalog_earned_first_party: 12.0
    catalog_gap: 59.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 24.9
    discoverability: 68.3
    operational_transparency: 14.3
  previous_composite: 29.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/json2toon-co/json2toon-co-2026-12-08T222043.png
security:
- kind: domain-security
  name: JSON to TOON Converter Domain Security
  slug: json2toon-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: json2toon-co
tags:
- Company
- Data Conversion
- JSON
- LLM Optimization
website: https://json2toon.co/
---
