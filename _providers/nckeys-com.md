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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NC Keys Agentic Access
  operation_count: 4
  slug: nckeys-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://nckeys.com
  baseurl_source: declared
  description: The listings API from NC Keys — 4 operation(s) for listings.
  name: NC Keys Listings API
  slug: nckeys-com-listings-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/nckeys-com/capabilities/nckeys-com-capability-edges.yml
  title: NC Keys Business Capability Map
  type: CapabilityMap
  url: capabilities/nckeys-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nckeys-com/agentic-access/nckeys-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nckeys-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nckeys-com/rules/nckeys-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nckeys-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nckeys-com/json-ld/nckeys-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nckeys-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nckeys-com/vocabulary/nckeys-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nckeys-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nckeys-com/data-model/nckeys-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nckeys-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nckeys-com/errors/nckeys-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nckeys-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nckeys-com/conformance/nckeys-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nckeys-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nckeys-com/llms/nckeys-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nckeys-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nckeys-com/hosts/nckeys-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nckeys-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nckeys.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nckeys.com/developers
- group: auth
  href: https://artifacts.apis.io/nckeys-com/security/nckeys-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nckeys-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nckeys.com/
- group: docs
  title: ''
  type: APIReference
  url: https://nckeys.com/api/v1/listings
- group: docs
  title: ''
  type: Documentation
  url: https://nckeys.com/en
- group: agent
  title: ''
  type: llms.txt
  url: https://nckeys.com/llms.txt
created: '2026-11-19'
description: NC Keys is a real-estate platform focused on properties in Northern Cyprus. It offers a comprehensive listing of apartments and villas for sale and rent across regions such as Iskele, Long Beach, Kyrenia, and Famagusta. With over a thousand current listings, the site provides photos, prices, and direct contact options via Telegram, enabling users to connect straight with property owners or agents. The service aims to simplify property searching by aggregating listings from local sources, ensuring up-to-date information and facilitating transactions for both buyers and renters in the region.
json_schemas:
- name: Listing
  property_count: 36
  slug: nckeys-com-listing
- name: SearchResponse
  property_count: 8
  slug: nckeys-com-search-response
jsonld:
- class_count: 9
  name: Nckeys Com Context
  property_count: 60
  slug: nckeys-com-context
layout: provider
modified: '2026-11-19'
name: NC Keys
nav: Providers
network: true
overview: 'NC Keys publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Listings API. Tagged areas include Real Estate, Property Listings, Northern Cyprus, Apartments, and Villas.


  The NC Keys catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NC Keys'' developer surface includes API reference, documentation, and 15 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: NC Keys API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 2
  slug: nckeys-com-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 34.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.73
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 39.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 25.6
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: NC Keys Domain Security
  slug: nckeys-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: nckeys-com
tags:
- Real Estate
- Property Listings
- Northern Cyprus
- Apartments
- Villas
website: https://nckeys.com/
---
