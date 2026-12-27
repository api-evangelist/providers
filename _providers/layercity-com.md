---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Layercity Agentic Access
  operation_count: 39
  slug: layercity-com-agentic-access
  summary_line: 39 operations
api_count: 3
apis:
- baseURL: https://data.layercity.com/rc
  baseurl_source: declared
  description: The Changes API from Layercity, for changes.
  name: Layercity Changes API
  slug: layercity-com-changes-api
- baseURL: https://data.layercity.com/cx
  baseurl_source: declared
  description: The Filters API from Layercity, for filters.
  name: Layercity Filters API
  slug: layercity-com-filters-api
- baseURL: https://data.layercity.com/cx
  baseurl_source: declared
  description: The History API from Layercity, for history.
  name: Layercity History API
  slug: layercity-com-history-api
- baseURL: https://data.layercity.com/rc
  baseurl_source: declared
  description: The first version's endpoints, for sale listings only.
  name: Layercity Legacy API
  slug: layercity-com-legacy-api
- baseURL: https://data.layercity.com/cx
  baseurl_source: declared
  description: The Listings API from Layercity, for listings.
  name: Layercity Listings API
  slug: layercity-com-listings-api
- baseURL: https://data.layercity.com/rentals
  baseurl_source: declared
  description: Rent statistics from every floor plan on the market in an area.
  name: Layercity Market Rents API
  slug: layercity-com-market-rents-api
- baseURL: https://data.layercity.com/rc
  baseurl_source: declared
  description: A property is one home, across the MLS numbers it has been listed under, for sale and for rent.
  name: Layercity Properties API
  slug: layercity-com-properties-api
- baseURL: https://data.layercity.com/rc
  baseurl_source: declared
  description: The Reference API from Layercity, for reference.
  name: Layercity Reference API
  slug: layercity-com-reference-api
- baseURL: https://data.layercity.com/rc
  baseurl_source: declared
  description: What a home would rent for per month, from a model of the rents asked on realtor.ca.
  name: Layercity Rent Estimates API
  slug: layercity-com-rent-estimates-api
artifact_total: 26
asyncapis:
- description: ''
  name: Layercity Com Webhooks
  slug: layercity-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/layercity-com/agentic-access/layercity-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/layercity-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/layercity-com/plans/layercity-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/layercity-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/layercity-com/rules/layercity-com-rules.yml
  title: ''
  type: Spectral
  url: rules/layercity-com-rules.yml
- group: design
  href: https://artifacts.apis.io/layercity-com/json-ld/layercity-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/layercity-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/layercity-com/vocabulary/layercity-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/layercity-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/layercity-com/asyncapi/layercity-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/layercity-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/layercity-com/data-model/layercity-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/layercity-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/layercity-com/errors/layercity-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/layercity-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/layercity-com/conformance/layercity-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/layercity-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/layercity-com/llms/layercity-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/layercity-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/layercity-com/mcp/layercity-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/layercity-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/layercity-com/well-known/layercity-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/layercity-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/layercity-com/hosts/layercity-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/layercity-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/layercity-com/vendors/layercity-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/layercity-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://layercity.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/layercity-com/authentication/layercity-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/layercity-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/layercity-com/security/layercity-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layercity-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layercity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://layercity.com/docs
created: '2026-12-21'
description: Layercity provides curated real‑estate listing datasets via a single API key. It aggregates data from StreetEasy (NYC), Realtor.ca (Canada), Rentals.ca (Canadian rentals) and Crexi (US commercial) and offers price history, relist tracking, rent estimates and custom data collection. Users get up to 1,000 free requests per month per dataset, with paid plans for higher volume.
image: https://layercity.com/opengraph-image?a1e57f041abc78a9
json_schemas:
- name: Change
  property_count: 29
  slug: layercity-com-change
- name: HistoryEntry
  property_count: 6
  slug: layercity-com-history-entry
- name: Listing
  property_count: 70
  slug: layercity-com-listing
- name: PropertyChange
  property_count: 33
  slug: layercity-com-property-change
- name: PropertyListing
  property_count: 14
  slug: layercity-com-property-listing
- name: Property
  property_count: 21
  slug: layercity-com-property
- name: RentEstimate
  property_count: 20
  slug: layercity-com-rent-estimate
- name: RentStats
  property_count: 15
  slug: layercity-com-rent-stats
- name: TimelineEntry
  property_count: 16
  slug: layercity-com-timeline-entry
jsonld:
- class_count: 10
  name: Layercity Com Context
  property_count: 139
  slug: layercity-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at data.layercity.com requiring OAuth.
  name: Layercity MCP Server
  slug: layercity-com-mcp-yml
modified: '2026-12-21'
name: Layercity
nav: Providers
network: true
overview: 'Layercity publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Changes API, Filters API, History API, and 6 more. Tagged areas include Real Estate, Data API, MCP, Datasets, and Company.


  The Layercity catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Layercity''s developer surface includes API reference, authentication, documentation, and 16 more developer resources.'
plans:
- name: Layercity Plans Pricing
  plan_count: 2
  slug: layercity-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Layercity API Rules
  rule_count: 54
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 6
  slug: layercity-com-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 39.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.96
  coverage:
    artifact_dirs: 21
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 27.9
    discoverability: 86.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Layercity Authentication
  slug: layercity-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Layercity Domain Security
  slug: layercity-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: layercity-com
tags:
- Real Estate
- Data API
- MCP
- Datasets
- Company
website: https://layercity.com/
---
