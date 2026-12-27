---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    event_surface_described: documented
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
  score: 18.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MCP server registry providing status and tool listings for AI agents. No OpenAPI spec is published; only MCP endpoints are available.
  name: Agora MCP Registry
  slug: agora-mcp-registry
- description: 'OpenForAllOfUs API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: OpenForAllOfUs API
  slug: openforallofus-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/openforallofus-com/rules/openforallofus-com-rules.yml
  title: ''
  type: Spectral
  url: rules/openforallofus-com-rules.yml
- group: design
  href: https://artifacts.apis.io/openforallofus-com/json-ld/openforallofus-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openforallofus-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/openforallofus-com/vocabulary/openforallofus-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openforallofus-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openforallofus-com/data-model/openforallofus-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openforallofus-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/openforallofus-com/conformance/openforallofus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openforallofus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openforallofus-com/llms/openforallofus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openforallofus-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/openforallofus-com/mcp/openforallofus-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openforallofus-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/openforallofus-com/hosts/openforallofus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openforallofus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openforallofus-com/vendors/openforallofus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openforallofus-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://openforallofus.com/tools/ai.wakeshift/webhooks
- group: auth
  title: ''
  type: Security
  url: https://openforallofus.com/topics/security
- group: start
  title: ''
  type: Sandbox
  url: https://openforallofus.com/tools/app.buildbase/console
- group: commercial
  title: ''
  type: Pricing
  url: https://openforallofus.com/tools/ai.last-price/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://openforallofus.com/tools/ai.stablenews/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openforallofus.com/tools/ai.storerouter/developer
- group: company
  title: ''
  type: Blog
  url: https://openforallofus.com/tools/ai.radixia/blog
- group: docs
  title: ''
  type: APIReference
  url: https://openforallofus.com/tools/ai.beexcellent/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://openforallofus.com/tools/io.github.smarterweather/onboarding
- group: auth
  href: https://artifacts.apis.io/openforallofus-com/security/openforallofus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openforallofus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openforallofus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://openforallofus.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openforallofus.com/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dogrucanemek-alt/agora
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC spec is published; only MCP endpoints are listed.
  evidence:
  - status: 405
    url: https://openforallofus.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OpenForAllOfUs operates the Agora platform, a search engine for MCP servers and tools used by AI agents. Founded by the team behind Verax and run by VERAX Teknoloji Limited Şirketi, the project provides open data on tool availability, ranking servers by reliability, and offers transparent privacy with no accounts or cookies. The service is open‑source under Apache‑2.0 and invites contributions via its GitHub repository. Contact is hello@openforallofus.com.
image: https://openforallofus.com/opengraph-image?49e4ea8bcd2703ab
json_schemas:
- name: PostApiReportRequest
  property_count: 7
  slug: openforallofus-com-post-api-report-request
jsonld:
- class_count: 1
  name: Openforallofus Com Context
  property_count: 7
  slug: openforallofus-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at openforallofus.com.
  name: OpenForAllOfUs MCP Server
  slug: openforallofus-com-mcp-yml
modified: '2026-11-19'
name: OpenForAllOfUs
nav: Providers
network: true
overview: 'OpenForAllOfUs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Search, Open Data, Privacy, and Open Source.


  The OpenForAllOfUs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenForAllOfUs'' developer surface includes sandbox, pricing, engineering blog, API reference, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: OpenForAllOfUs API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: openforallofus-com-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.25
      facet: regulatory
      mean: 13.3
      score: 15.0
      weight: 0.15
    base: 29.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.38
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 16.7
    developer_ergonomics: 46.5
    discoverability: 68.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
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
    regime: Government & Public Sector
    regime_id: government
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenForAllOfUs Domain Security
  slug: openforallofus-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openforallofus-com
tags:
- Artificial Intelligence
- Search
- Open Data
- Privacy
- Open Source
website: https://openforallofus.com/
---
