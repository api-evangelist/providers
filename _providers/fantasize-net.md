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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Fantasize Agentic Access
  operation_count: 10
  slug: fantasize-net-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://fantasize.net
  baseurl_source: declared
  description: The Check Price API from Fantasize — 1 operation(s) for check price.
  name: Fantasize Check Price API
  slug: fantasize-net-check-price-api
- baseURL: https://fantasize.net
  baseurl_source: declared
  description: The Compare Cruise Lines API from Fantasize — 1 operation(s) for compare cruise lines.
  name: Fantasize Compare Cruise Lines API
  slug: fantasize-net-compare-cruise-lines-api
- baseURL: https://fantasize.net
  baseurl_source: declared
  description: The Cruise Options API from Fantasize — 1 operation(s) for cruise options.
  name: Fantasize Cruise Options API
  slug: fantasize-net-cruise-options-api
- baseURL: https://fantasize.net
  baseurl_source: declared
  description: The Fare Index API from Fantasize — 1 operation(s) for fare index.
  name: Fantasize Fare Index API
  slug: fantasize-net-fare-index-api
- baseURL: https://fantasize.net
  baseurl_source: declared
  description: The Get Cruise API from Fantasize — 1 operation(s) for get cruise.
  name: Fantasize Get Cruise API
  slug: fantasize-net-get-cruise-api
- baseURL: https://fantasize.net
  baseurl_source: declared
  description: The Last Minute Cruise Deals API from Fantasize — 1 operation(s) for last minute cruise deals.
  name: Fantasize Last Minute Cruise Deals API
  slug: fantasize-net-last-minute-cruise-deals-api
- baseURL: https://fantasize.net
  baseurl_source: declared
  description: The Port Guide API from Fantasize — 1 operation(s) for port guide.
  name: Fantasize Port Guide API
  slug: fantasize-net-port-guide-api
- baseURL: https://fantasize.net
  baseurl_source: declared
  description: The Report Problem API from Fantasize — 1 operation(s) for report problem.
  name: Fantasize Report Problem API
  slug: fantasize-net-report-problem-api
- baseURL: https://fantasize.net
  baseurl_source: declared
  description: The Request Trip Help API from Fantasize — 1 operation(s) for request trip help.
  name: Fantasize Request Trip Help API
  slug: fantasize-net-request-trip-help-api
- baseURL: https://fantasize.net
  baseurl_source: declared
  description: The Search Cruises API from Fantasize — 1 operation(s) for search cruises.
  name: Fantasize Search Cruises API
  slug: fantasize-net-search-cruises-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/fantasize-net/capabilities/fantasize-net-capability-edges.yml
  title: Fantasize Business Capability Map
  type: CapabilityMap
  url: capabilities/fantasize-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fantasize-net/agentic-access/fantasize-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fantasize-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fantasize-net/rules/fantasize-net-rules.yml
  title: ''
  type: Spectral
  url: rules/fantasize-net-rules.yml
- group: design
  href: https://artifacts.apis.io/fantasize-net/errors/fantasize-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fantasize-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fantasize-net/conformance/fantasize-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fantasize-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fantasize-net/llms/fantasize-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fantasize-net-llms.txt
- group: build
  href: https://artifacts.apis.io/fantasize-net/mcp/fantasize-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fantasize-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fantasize-net/mcp/fantasize-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fantasize-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fantasize-net/well-known/fantasize-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fantasize-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/fantasize-net/hosts/fantasize-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fantasize-net-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fantasize.net/terms.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fantasize.net/privacy.php
- group: auth
  href: https://artifacts.apis.io/fantasize-net/security/fantasize-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fantasize-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fantasize.net/
created: '2026-11-07'
description: Fantasize provides a cruise search platform that aggregates prices and itineraries from major cruise lines. Users can compare cruises across regions, view detailed trip information, and access real-time pricing. The service offers an API for developers to integrate cruise data into applications, supporting search, pricing, and booking assistance.
image: https://fantasize.net/images/cruise/hero.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at fantasize.net.
  name: Fantasize MCP Server
  slug: fantasize-net-mcp-yml
modified: '2026-11-07'
name: Fantasize
nav: Providers
network: true
overview: 'Fantasize publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Check Price API, Compare Cruise Lines API, Cruise Options API, and 7 more. Tagged areas include Cruises, Last-Minute Deals, and Travel Intelligence.


  The Fantasize catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Fantasize API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: fantasize-net-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 28.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.53
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Fantasize Domain Security
  slug: fantasize-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fantasize-net
tags:
- Cruises
- Last-Minute Deals
- Travel Intelligence
website: https://fantasize.net/
---
