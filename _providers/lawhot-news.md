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
  band: agent-native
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: LAWHOT Agentic Access
  operation_count: 25
  slug: lawhot-news-agentic-access
  summary_line: 25 operations
api_count: 1
apis:
- baseURL: https://lawhot.news
  baseurl_source: declared
  description: The Agent API from LAWHOT — 11 operation(s) for agent.
  name: LAWHOT Agent API
  slug: lawhot-news-agent-api
- baseURL: https://lawhot.news
  baseurl_source: declared
  description: The Dailies API from LAWHOT — 3 operation(s) for dailies.
  name: LAWHOT Dailies API
  slug: lawhot-news-dailies-api
- baseURL: https://lawhot.news
  baseurl_source: declared
  description: The Hot Topics API from LAWHOT — 1 operation(s) for hot topics.
  name: LAWHOT Hot Topics API
  slug: lawhot-news-hot-topics-api
- baseURL: https://lawhot.news
  baseurl_source: declared
  description: The Items API from LAWHOT — 1 operation(s) for items.
  name: LAWHOT Items API
  slug: lawhot-news-items-api
- baseURL: https://lawhot.news
  baseurl_source: declared
  description: The Monthlies API from LAWHOT — 3 operation(s) for monthlies.
  name: LAWHOT Monthlies API
  slug: lawhot-news-monthlies-api
- baseURL: https://lawhot.news
  baseurl_source: declared
  description: The Selected API from LAWHOT — 2 operation(s) for selected.
  name: LAWHOT Selected API
  slug: lawhot-news-selected-api
- baseURL: https://lawhot.news
  baseurl_source: declared
  description: The Stories API from LAWHOT — 1 operation(s) for stories.
  name: LAWHOT Stories API
  slug: lawhot-news-stories-api
- baseURL: https://lawhot.news
  baseurl_source: declared
  description: The Weeklies API from LAWHOT — 3 operation(s) for weeklies.
  name: LAWHOT Weeklies API
  slug: lawhot-news-weeklies-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/lawhot-news/capabilities/lawhot-news-capability-edges.yml
  title: LAWHOT Business Capability Map
  type: CapabilityMap
  url: capabilities/lawhot-news-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lawhot-news/agentic-access/lawhot-news-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lawhot-news-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lawhot-news/rules/lawhot-news-rules.yml
  title: ''
  type: Spectral
  url: rules/lawhot-news-rules.yml
- group: design
  href: https://artifacts.apis.io/lawhot-news/json-ld/lawhot-news-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lawhot-news-context.jsonld
- group: design
  href: https://artifacts.apis.io/lawhot-news/vocabulary/lawhot-news-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lawhot-news-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lawhot-news/data-model/lawhot-news-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lawhot-news-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lawhot-news/changelog/lawhot-news-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lawhot-news-changelog.yml
- group: design
  href: https://artifacts.apis.io/lawhot-news/errors/lawhot-news-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lawhot-news-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lawhot-news/conformance/lawhot-news-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lawhot-news-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lawhot-news/llms/lawhot-news-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lawhot-news-llms.txt
- group: agent
  href: https://artifacts.apis.io/lawhot-news/mcp/lawhot-news-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lawhot-news-mcp.yml
- group: other
  href: https://artifacts.apis.io/lawhot-news/hosts/lawhot-news-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lawhot-news-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lawhot.news/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lawhot.news/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://lawhot.news/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://lawhot.news/llms.txt
- group: auth
  href: https://artifacts.apis.io/lawhot-news/security/lawhot-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lawhot-news-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lawhot.news/
created: '2026-11-14'
description: LAWHOT aggregates legal news and daily digests from 53 sources, providing curated summaries, rankings, and a free daily legal newspaper. It offers RSS, API, and MCP subscription options, with no registration required.
image: https://lawhot.news/og/site.png
json_schemas:
- name: DailiesResponse
  property_count: 3
  slug: lawhot-news-dailies-response
- name: ItemsResponse
  property_count: 4
  slug: lawhot-news-items-response
- name: MonthliesResponse
  property_count: 3
  slug: lawhot-news-monthlies-response
- name: SelectedChanges
  property_count: 6
  slug: lawhot-news-selected-changes
- name: SelectedSnapshot
  property_count: 8
  slug: lawhot-news-selected-snapshot
- name: WeekliesResponse
  property_count: 3
  slug: lawhot-news-weeklies-response
jsonld:
- class_count: 28
  name: Lawhot News Context
  property_count: 68
  slug: lawhot-news-context
layout: provider
mcp_servers:
- description: Remote MCP server at lawhot.news.
  name: LAWHOT MCP Server
  slug: lawhot-news-mcp-yml
modified: '2026-11-14'
name: LAWHOT
nav: Providers
network: true
overview: 'LAWHOT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agent API, Dailies API, Hot Topics API, and 5 more. Tagged areas include Legal, News, Aggregation, and Daily Digest.


  The LAWHOT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LAWHOT''s developer surface includes changelog, API reference, and 16 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: LAWHOT API Rules
  rule_count: 48
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 5
  slug: lawhot-news-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 31.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.79
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 42.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 3.5
    discoverability: 66.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lawhot-news/lawhot-news-2026-12-08T224043.png
security:
- kind: domain-security
  name: LAWHOT Domain Security
  slug: lawhot-news-domain-security
  summary_line: no transport/DNS hardening detected
slug: lawhot-news
tags:
- Legal
- News
- Aggregation
- Daily Digest
website: https://lawhot.news/
---
