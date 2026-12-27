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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: RealPing Agentic Access
  operation_count: 19
  slug: realping-tw-agentic-access
  summary_line: 19 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Account API from RealPing — 3 operation(s) for account.
  name: RealPing Account API
  slug: realping-tw-account-api
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Address API from RealPing — 1 operation(s) for address.
  name: RealPing Address API
  slug: realping-tw-address-api
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Area Stats API from RealPing — 1 operation(s) for area stats.
  name: RealPing Area Stats API
  slug: realping-tw-area-stats-api
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Billing API from RealPing — 3 operation(s) for billing.
  name: RealPing Billing API
  slug: realping-tw-billing-api
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Building API from RealPing — 1 operation(s) for building.
  name: RealPing Building API
  slug: realping-tw-building-api
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Comps Estimate API from RealPing — 1 operation(s) for comps estimate.
  name: RealPing Comps Estimate API
  slug: realping-tw-comps-estimate-api
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Health API from RealPing — 1 operation(s) for health.
  name: RealPing Health API
  slug: realping-tw-health-api
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Listings API from RealPing — 1 operation(s) for listings.
  name: RealPing Listings API
  slug: realping-tw-listings-api
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Parking API from RealPing — 1 operation(s) for parking.
  name: RealPing Parking API
  slug: realping-tw-parking-api
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Rent Yield API from RealPing — 1 operation(s) for rent yield.
  name: RealPing Rent Yield API
  slug: realping-tw-rent-yield-api
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Signup API from RealPing — 1 operation(s) for signup.
  name: RealPing Signup API
  slug: realping-tw-signup-api
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Transactions API from RealPing — 1 operation(s) for transactions.
  name: RealPing Transactions API
  slug: realping-tw-transactions-api
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Usage API from RealPing — 1 operation(s) for usage.
  name: RealPing Usage API
  slug: realping-tw-usage-api
- baseURL: https://api.realping.tw
  baseurl_source: declared
  description: The Value Check API from RealPing — 1 operation(s) for value check.
  name: RealPing Value Check API
  slug: realping-tw-value-check-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/realping-tw/capabilities/realping-tw-capability-edges.yml
  title: RealPing Business Capability Map
  type: CapabilityMap
  url: capabilities/realping-tw-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/realping-tw/agentic-access/realping-tw-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/realping-tw-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/realping-tw/rules/realping-tw-rules.yml
  title: ''
  type: Spectral
  url: rules/realping-tw-rules.yml
- group: design
  href: https://artifacts.apis.io/realping-tw/json-ld/realping-tw-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/realping-tw-context.jsonld
- group: design
  href: https://artifacts.apis.io/realping-tw/vocabulary/realping-tw-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/realping-tw-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/realping-tw/data-model/realping-tw-data-model.yml
  title: ''
  type: DataModel
  url: data-model/realping-tw-data-model.yml
- group: design
  href: https://artifacts.apis.io/realping-tw/errors/realping-tw-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/realping-tw-problem-types.yml
- group: design
  href: https://artifacts.apis.io/realping-tw/conformance/realping-tw-conformance.yml
  title: ''
  type: Conformance
  url: conformance/realping-tw-conformance.yml
- group: agent
  href: https://artifacts.apis.io/realping-tw/llms/realping-tw-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realping-tw-llms.txt
- group: agent
  href: https://artifacts.apis.io/realping-tw/mcp/realping-tw-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/realping-tw-mcp.yml
- group: agent
  href: https://artifacts.apis.io/realping-tw/well-known/realping-tw-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/realping-tw-well-known.yml
- group: other
  href: https://artifacts.apis.io/realping-tw/hosts/realping-tw-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realping-tw-hosts.yml
- group: other
  href: https://artifacts.apis.io/realping-tw/vendors/realping-tw-vendors.yml
  title: ''
  type: Vendors
  url: vendors/realping-tw-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/myps6415
- group: docs
  title: ''
  type: APIReference
  url: https://api.realping.tw/docs
- group: auth
  href: https://artifacts.apis.io/realping-tw/security/realping-tw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realping-tw-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realping.tw/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://realping.tw/developers
- group: docs
  title: ''
  type: Documentation
  url: https://realping.tw/methodology
- group: start
  title: ''
  type: GettingStarted
  url: https://realping.tw/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://realping.tw/terms
created: '2026-11-22'
description: RealPing provides Taiwan real‑estate transaction data cleaned to show true usable floor area (實坪) by removing parking and common areas. It offers a REST API and MCP interface for developers and AI agents, delivering audited, reproducible calculations based on government data. The service includes free API keys, tiered plans, and detailed methodology, enabling accurate price comparisons across regions.
json_schemas:
- name: CheckoutBody
  property_count: 2
  slug: realping-tw-checkout-body
- name: SignupBody
  property_count: 2
  slug: realping-tw-signup-body
jsonld:
- class_count: 4
  name: Realping Tw Context
  property_count: 10
  slug: realping-tw-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.realping.tw.
  name: RealPing MCP Server
  slug: realping-tw-mcp-yml
modified: '2026-11-22'
name: RealPing
nav: Providers
network: true
overview: 'RealPing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Address API, Area Stats API, and 11 more. Tagged areas include Real Estate, Data, Taiwan, and Open Data.


  The RealPing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RealPing''s developer surface includes API reference, documentation, getting-started guide, and 18 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: RealPing API Rules
  rule_count: 39
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 4
  slug: realping-tw-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 13.3
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.2
    catalog_earned_first_party: 0.0
    catalog_gap: 65.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 37.2
    discoverability: 63.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: RealPing Domain Security
  slug: realping-tw-domain-security
  summary_line: TLSv1.3
slug: realping-tw
tags:
- Real Estate
- Data
- Taiwan
- Open Data
website: https://realping.tw/
---
