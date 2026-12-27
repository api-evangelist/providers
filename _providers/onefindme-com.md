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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OneFindMe Agentic Access
  operation_count: 1
  slug: onefindme-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://onefindme.com
  baseurl_source: declared
  description: The Search API from OneFindMe — 1 operation(s) for search.
  name: OneFindMe Search API
  slug: onefindme-com-search-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/onefindme-com/agentic-access/onefindme-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onefindme-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/onefindme-com/rules/onefindme-com-rules.yml
  title: ''
  type: Spectral
  url: rules/onefindme-com-rules.yml
- group: design
  href: https://artifacts.apis.io/onefindme-com/json-ld/onefindme-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onefindme-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/onefindme-com/vocabulary/onefindme-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onefindme-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/onefindme-com/data-model/onefindme-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onefindme-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/onefindme-com/errors/onefindme-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onefindme-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onefindme-com/conformance/onefindme-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onefindme-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onefindme-com/llms/onefindme-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onefindme-com-llms.txt
- group: build
  href: https://artifacts.apis.io/onefindme-com/mcp/onefindme-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/onefindme-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/onefindme-com/mcp/onefindme-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onefindme-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onefindme-com/well-known/onefindme-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onefindme-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/onefindme-com/hosts/onefindme-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onefindme-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/onefindme-com/vendors/onefindme-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onefindme-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://onefindme.com/ar/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onefindme.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onefindme.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://onefindme.com/guides/
- group: company
  title: ''
  type: Blog
  url: https://onefindme.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://onefindme.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/onefindme-com/security/onefindme-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onefindme-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onefindme.com/
created: '2026-11-19'
description: OneFindMe is an independent content site and product search tool that helps users find and compare items on AliExpress and eBay across multiple languages. It offers free tools such as currency conversion, size tables, customs calculators, package tracking, image search, and a Chrome extension, all without registration or payment. The service earns affiliate commissions from partner stores.
image: https://onefindme.com/icons/og-onefindme-1200x630.png
json_schemas:
- name: SearchResult
  property_count: 8
  slug: onefindme-com-search-result
jsonld:
- class_count: 1
  name: Onefindme Com Context
  property_count: 8
  slug: onefindme-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at onefindme.com.
  name: OneFindMe MCP Server
  slug: onefindme-com-mcp-yml
modified: '2026-11-19'
name: OneFindMe
nav: Providers
network: true
overview: 'OneFindMe publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Search API. Tagged areas include Search, E-Commerce, Affiliates, Multilingual, and Tools.


  The OneFindMe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OneFindMe''s developer surface includes documentation, engineering blog, API reference, and 18 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: OneFindMe API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: onefindme-com-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 39.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.08
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 46.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.8
    contract_governance: 22.0
    contract_quality: 61.0
    developer_ergonomics: 18.6
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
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
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: OneFindMe Domain Security
  slug: onefindme-com-domain-security
  summary_line: TLSv1.3
slug: onefindme-com
tags:
- Search
- E-Commerce
- Affiliates
- Multilingual
- Tools
website: https://onefindme.com/
---
