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
- description: Pure Report provides news aggregation and analysis; API details are not publicly documented.
  name: Pure Report API
  slug: pure-report-api-2
- description: 'pure-report API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: pure-report API
  slug: pure-report-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/pure-report/rules/pure-report-rules.yml
  title: ''
  type: Spectral
  url: rules/pure-report-rules.yml
- group: design
  href: https://artifacts.apis.io/pure-report/json-ld/pure-report-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pure-report-context.jsonld
- group: design
  href: https://artifacts.apis.io/pure-report/vocabulary/pure-report-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pure-report-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pure-report/data-model/pure-report-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pure-report-data-model.yml
- group: design
  href: https://artifacts.apis.io/pure-report/conformance/pure-report-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pure-report-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pure-report/llms/pure-report-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pure-report-llms.txt
- group: agent
  href: https://artifacts.apis.io/pure-report/mcp/pure-report-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pure-report-mcp.yml
- group: other
  href: https://artifacts.apis.io/pure-report/hosts/pure-report-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pure-report-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pure.report/terms
- group: operate
  title: ''
  type: Support
  url: https://pure.report/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pure.report/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://pure.report/topic/media
- group: start
  title: ''
  type: Login
  url: https://pure.report/auth/login
- group: auth
  href: https://artifacts.apis.io/pure-report/security/pure-report-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pure-report-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pure.report/
coverage:
  detail: The provider's documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://pure.report/about
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: 'pure-report is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: pure-report-post-mcp-request
jsonld:
- class_count: 1
  name: Pure Report Context
  property_count: 4
  slug: pure-report-context
layout: provider
mcp_servers:
- description: Remote MCP server at pure.report.
  name: pure-report MCP Server
  slug: pure-report-mcp-yml
modified: '2026-11-22'
name: pure-report
nav: Providers
network: true
overview: 'pure-report is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include News, Media, News Intelligence, and Daily Digest.


  The pure-report catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  pure-report''s developer surface includes support and 14 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: pure-report API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: pure-report-rules
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 18.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.73
  coverage:
    artifact_dirs: 17
    catalog_earned: 36.2
    catalog_earned_first_party: 0.0
    catalog_gap: 78.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 19.6
    developer_ergonomics: 4.7
    discoverability: 48.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: pure-report Domain Security
  slug: pure-report-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pure-report
tags:
- News
- Media
- News Intelligence
- Daily Digest
website: https://pure.report/
---
