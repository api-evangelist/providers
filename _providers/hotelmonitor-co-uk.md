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
  name: HotelMonitor Agentic Access
  operation_count: 3
  slug: hotelmonitor-co-uk-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://hotelmonitor.co.uk/api/agent/v1
  baseurl_source: declared
  description: The Deals API from HotelMonitor — 1 operation(s) for deals.
  name: HotelMonitor Deals API
  slug: hotelmonitor-co-uk-deals-api
- baseURL: https://hotelmonitor.co.uk/api/agent/v1
  baseurl_source: declared
  description: The Destination API from HotelMonitor — 1 operation(s) for destination.
  name: HotelMonitor Destination API
  slug: hotelmonitor-co-uk-destination-api
- baseURL: https://hotelmonitor.co.uk/api/agent/v1
  baseurl_source: declared
  description: The Price Check API from HotelMonitor — 1 operation(s) for price check.
  name: HotelMonitor Price Check API
  slug: hotelmonitor-co-uk-price-check-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/hotelmonitor-co-uk/capabilities/hotelmonitor-co-uk-capability-edges.yml
  title: HotelMonitor Business Capability Map
  type: CapabilityMap
  url: capabilities/hotelmonitor-co-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hotelmonitor-co-uk/agentic-access/hotelmonitor-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hotelmonitor-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hotelmonitor-co-uk/rules/hotelmonitor-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/hotelmonitor-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/hotelmonitor-co-uk/json-ld/hotelmonitor-co-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hotelmonitor-co-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/hotelmonitor-co-uk/vocabulary/hotelmonitor-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hotelmonitor-co-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hotelmonitor-co-uk/data-model/hotelmonitor-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hotelmonitor-co-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/hotelmonitor-co-uk/errors/hotelmonitor-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hotelmonitor-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hotelmonitor-co-uk/conformance/hotelmonitor-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hotelmonitor-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hotelmonitor-co-uk/llms/hotelmonitor-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hotelmonitor-co-uk-llms.txt
- group: build
  href: https://artifacts.apis.io/hotelmonitor-co-uk/mcp/hotelmonitor-co-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hotelmonitor-co-uk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hotelmonitor-co-uk/mcp/hotelmonitor-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hotelmonitor-co-uk-mcp.yml
- group: other
  href: https://artifacts.apis.io/hotelmonitor-co-uk/hosts/hotelmonitor-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hotelmonitor-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/hotelmonitor-co-uk/vendors/hotelmonitor-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hotelmonitor-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hotelmonitor-co-uk/security/hotelmonitor-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotelmonitor-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hotelmonitor.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://hotelmonitor.co.uk/developers
- group: company
  title: ''
  type: Blog
  url: https://hotelmonitor.co.uk/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hotelmonitor.co.uk/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hotelmonitor.co.uk/terms
created: '2026-11-11'
description: HotelMonitor is a UK‑based service that monitors hotel room prices and notifies users via email when a price drop occurs. It offers a free, no‑subscription platform that tracks any hotel, whether already booked or just being considered, providing round‑the‑clock price watching and alerts to help travelers secure the best rates.
image: https://hotelmonitor.co.uk/og-image.png
jsonld:
- class_count: 2
  name: Hotelmonitor Co Uk Context
  property_count: 5
  slug: hotelmonitor-co-uk-context
layout: provider
mcp_servers:
- description: Remote MCP server at hotelmonitor.co.uk.
  name: HotelMonitor MCP Server
  slug: hotelmonitor-co-uk-mcp-yml
modified: '2026-11-11'
name: HotelMonitor
nav: Providers
network: true
overview: 'HotelMonitor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Deals API, Destination API, and Price Check API. Tagged areas include Travel, Price Monitoring, Hotels, Alerts, and Free.


  The HotelMonitor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HotelMonitor''s developer surface includes documentation, engineering blog, and 17 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: HotelMonitor API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: hotelmonitor-co-uk-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 33.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.55
  coverage:
    artifact_dirs: 22
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 57.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hotelmonitor-co-uk/hotelmonitor-co-uk-2026-12-08T215114.png
security:
- kind: domain-security
  name: HotelMonitor Domain Security
  slug: hotelmonitor-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hotelmonitor-co-uk
tags:
- Travel
- Price Monitoring
- Hotels
- Alerts
- Free
website: https://hotelmonitor.co.uk/
---
