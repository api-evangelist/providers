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
    agent_skills: false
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
  score: 17.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Static JSON feed of US sauna and cold plunge venues, providing venue data without authentication.
  name: FindSaunaPlunge API
  slug: findsaunaplunge-api
- description: 'FindSaunaPlunge API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FindSaunaPlunge API
  slug: findsaunaplunge-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/findsaunaplunge-com/rules/findsaunaplunge-com-rules.yml
  title: ''
  type: Spectral
  url: rules/findsaunaplunge-com-rules.yml
- group: design
  href: https://artifacts.apis.io/findsaunaplunge-com/json-ld/findsaunaplunge-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/findsaunaplunge-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/findsaunaplunge-com/vocabulary/findsaunaplunge-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/findsaunaplunge-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/findsaunaplunge-com/data-model/findsaunaplunge-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/findsaunaplunge-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/findsaunaplunge-com/conformance/findsaunaplunge-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/findsaunaplunge-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/findsaunaplunge-com/llms/findsaunaplunge-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findsaunaplunge-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/findsaunaplunge-com/mcp/findsaunaplunge-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/findsaunaplunge-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/findsaunaplunge-com/hosts/findsaunaplunge-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findsaunaplunge-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/findsaunaplunge-com/vendors/findsaunaplunge-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findsaunaplunge-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findsaunaplunge.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://findsaunaplunge.com/press/
- group: auth
  href: https://artifacts.apis.io/findsaunaplunge-com/security/findsaunaplunge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findsaunaplunge-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findsaunaplunge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://findsaunaplunge.com/guides/
- group: company
  title: ''
  type: About
  url: https://findsaunaplunge.com/about/
- group: docs
  title: ''
  type: Documentation
  url: https://findsaunaplunge.com/guides/
- group: company
  title: ''
  type: About
  url: https://findsaunaplunge.com/about/
created: '2026-11-08'
description: FindSaunaPlunge aggregates data on cold plunge and sauna studios across the United States, providing up‑to‑date temperatures, pricing, access models and location details for 546 venues in 23 cities. The platform helps users discover recovery and wellness studios, compare offerings, and plan visits with reliable, timestamped information sourced directly from each studio’s public data.
image: https://findsaunaplunge.com/apple-touch-icon.png
json_schemas:
- name: GetApiV1VenuesJsonResponse
  property_count: 18
  slug: findsaunaplunge-com-get-api-v1-venues-json-response
jsonld:
- class_count: 1
  name: Findsaunaplunge Com Context
  property_count: 18
  slug: findsaunaplunge-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at findsaunaplunge.com.
  name: FindSaunaPlunge MCP Server
  slug: findsaunaplunge-com-mcp-yml
modified: '2026-11-08'
name: FindSaunaPlunge
nav: Providers
network: true
overview: 'FindSaunaPlunge is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Wellness, Cold Plunge, Sauna, and Data.


  The FindSaunaPlunge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FindSaunaPlunge''s developer surface includes documentation and 16 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: FindSaunaPlunge API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: findsaunaplunge-com-rules
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 12.1
      score: 8.5
      weight: 0.15
    base: 18.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.94
  coverage:
    artifact_dirs: 15
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 21.8
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 17.9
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FindSaunaPlunge Domain Security
  slug: findsaunaplunge-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: findsaunaplunge-com
tags:
- Health
- Wellness
- Cold Plunge
- Sauna
- Data
website: https://findsaunaplunge.com/
---
