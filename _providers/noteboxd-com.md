---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public REST API providing fragrance, brand, note, perfumer and chart data. 19 paths documented in OpenAPI 3.2.0.
  name: Noteboxd Public API
  slug: noteboxd-public-api
- baseURL: https://api.noteboxd.com
  baseurl_source: declared
  description: 'Fragrance, brand, note, perfumer, and chart data from Noteboxd. Authenticate with a project API key (`Authorization: Bearer nb_live_...`). Calls are billed per-endpoint against your prepaid balance an'
  name: Noteboxd Public API V1 API
  slug: noteboxd-public-api-v1-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/noteboxd-com/rate-limits/noteboxd-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/noteboxd-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/noteboxd-com/plans/noteboxd-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noteboxd-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/noteboxd-com/rules/noteboxd-com-rules.yml
  title: ''
  type: Spectral
  url: rules/noteboxd-com-rules.yml
- group: design
  href: https://artifacts.apis.io/noteboxd-com/json-ld/noteboxd-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/noteboxd-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/noteboxd-com/vocabulary/noteboxd-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/noteboxd-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/noteboxd-com/data-model/noteboxd-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/noteboxd-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/noteboxd-com/changelog/noteboxd-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/noteboxd-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/noteboxd-com/authentication/noteboxd-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noteboxd-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/noteboxd-com/errors/noteboxd-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/noteboxd-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/noteboxd-com/conformance/noteboxd-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noteboxd-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/noteboxd-com/llms/noteboxd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noteboxd-com-llms.txt
- group: other
  href: https://artifacts.apis.io/noteboxd-com/a2a/noteboxd-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/noteboxd-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/noteboxd-com/mcp/noteboxd-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/noteboxd-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/noteboxd-com/well-known/noteboxd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noteboxd-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/noteboxd-com/hosts/noteboxd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noteboxd-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/noteboxd-com/vendors/noteboxd-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/noteboxd-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.noteboxd.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://developers.noteboxd.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Noteboxd
- group: auth
  href: https://artifacts.apis.io/noteboxd-com/security/noteboxd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noteboxd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.noteboxd.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.noteboxd.com/v1/openapi.json
created: '2026-12-07'
description: Noteboxd provides a public REST API for a massive social perfume encyclopedia, covering over 200,000 fragrances, 13,000 brands, and 3,500 perfumers. The API (api.noteboxd.com/v1) offers OpenAPI 3.2 documentation with 19 paths, enabling developers to search, retrieve, and explore detailed fragrance data. Additionally, a free MCP server (mcp.noteboxd.com/mcp) offers tool listings and a ChatGPT app integration.
jsonld:
- class_count: 1
  name: Noteboxd Com Context
  property_count: 1
  slug: noteboxd-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.noteboxd.com.
  name: Noteboxd MCP Server
  slug: noteboxd-com-mcp-yml
modified: '2026-12-07'
name: Noteboxd
nav: Providers
network: true
overview: 'Noteboxd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API V1 API, and 1 more. Tagged areas include Company, Fragrance, Data, and Perfume.


  The Noteboxd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Noteboxd''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, and 17 more developer resources.'
plans:
- name: Noteboxd Plans Pricing
  plan_count: 6
  slug: noteboxd-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 9
  name: Noteboxd Rate Limits
  slug: noteboxd-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Noteboxd API Rules
  rule_count: 75
  severity_counts:
    error: 73
    hint: 0
    info: 1
    warn: 1
  slug: noteboxd-com-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.31
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.8
    catalog_earned_first_party: 24.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 39.5
    discoverability: 73.3
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.3
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Noteboxd Authentication
  slug: noteboxd-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Noteboxd Domain Security
  slug: noteboxd-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: noteboxd-com
tags:
- Company
- Fragrance
- Data
- Perfume
website: https://www.noteboxd.com
---
