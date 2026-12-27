---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Auto.dev Agentic Access
  operation_count: 5
  slug: auto-dev-agentic-access
  summary_line: 5 operations
api_count: 3
apis:
- description: The primary Auto.dev REST API providing vehicle data, VIN decoding, listings, market value, and recalls.
  name: Auto.dev API
  slug: auto-dev-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: Calculate vehicle-related costs including payments, interest rates, taxes, fees, and total cost of ownership
  name: Auto.dev Financial Calculations API
  slug: auto-dev-financial-calculations-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: A vehicle's current market values, and the manufacturer incentives offered on new vehicles
  name: Auto.dev Pricing & Incentives API
  slug: auto-dev-pricing-incentives-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: Access vehicle safety information including recall history and active recall alerts
  name: Auto.dev Safety & Recalls API
  slug: auto-dev-safety-recalls-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: Retrieve comprehensive vehicle data including VIN decoding, specifications, photos, and OEM build information
  name: Auto.dev Vehicle Information API
  slug: auto-dev-vehicle-information-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: Search and retrieve vehicle listings from dealers across the United States
  name: Auto.dev Vehicle Listings API
  slug: auto-dev-vehicle-listings-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: Convert license plates to VIN numbers and perform reverse vehicle lookups
  name: Auto.dev Vehicle Lookup API
  slug: auto-dev-vehicle-lookup-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: Find dealers, and read their contact details and inventory statistics
  name: Auto.dev Dealers API
  slug: auto-dev-dealers-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: The Listings API from Auto.dev, for listings.
  name: Auto.dev Listings API
  slug: auto-dev-listings-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: The Market Value API from Auto.dev, for market value.
  name: Auto.dev Market Value API
  slug: auto-dev-market-value-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: The Recalls API from Auto.dev, for recalls.
  name: Auto.dev Recalls API
  slug: auto-dev-recalls-api
- baseURL: https://api.auto.dev
  baseurl_source: declared
  description: The VIN Decoding API from Auto.dev, for vin decoding.
  name: Auto.dev VIN Decoding API
  slug: auto-dev-vin-decoding-api
artifact_total: 49
collections:
- collection_type: open
  name: Auto.dev Dealers API
  slug: open-auto-dev-dealers-api
- collection_type: open
  name: Auto.dev Dealers Listings API
  slug: open-auto-dev-listings-api
- collection_type: open
  name: Auto.dev Dealers Market Value API
  slug: open-auto-dev-market-value-api
- collection_type: open
  name: Auto.dev Dealers Recalls API
  slug: open-auto-dev-recalls-api
- collection_type: open
  name: Auto.dev Dealers VIN Decoding API
  slug: open-auto-dev-vin-decoding-api
- collection_type: open
  name: Auto.dev API
  slug: open-auto-dev
common:
- group: design
  href: https://artifacts.apis.io/auto-dev/rules/auto-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/auto-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/auto-dev/json-ld/auto-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/auto-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/auto-dev/vocabulary/auto-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/auto-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/auto-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/auto-dev/data-model/auto-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/auto-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/auto-dev/cli/auto-dev-cli.yml
  title: ''
  type: CLI
  url: cli/auto-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/auto-dev/security/auto-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/auto-dev-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/auto-dev/errors/auto-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/auto-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/auto-dev/conformance/auto-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/auto-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/auto-dev/llms/auto-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auto-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/auto-dev/mcp/auto-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/auto-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/auto-dev/mcp/auto-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/auto-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/auto-dev/well-known/auto-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auto-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/auto-dev/hosts/auto-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auto-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/auto-dev/vendors/auto-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auto-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.auto.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://support.auto.dev/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.auto.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.auto.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://www.auto.dev/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.auto.dev/v2/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.auto.dev\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.auto.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/auto-dev/security/auto-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/auto-dev-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/auto-dev/capabilities/auto-dev-capability-edges.yml
  title: Auto.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/auto-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/auto-dev/agentic-access/auto-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/auto-dev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/auto-dev/security/auto-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auto-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/auto-dev/authentication/auto-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/auto-dev-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/drivly
- group: company
  title: ''
  type: Website
  url: https://www.auto.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.auto.dev
- group: commercial
  href: https://artifacts.apis.io/auto-dev/plans/auto-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/auto-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/auto-dev/rate-limits/auto-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/auto-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/auto-dev/finops/auto-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/auto-dev-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.auto.dev/blog/rss.xml
created: '2026-06-21'
description: Auto.dev provides automotive data APIs for developers and AI agents, including global VIN decoding, used-car vehicle listings with real-time market pricing and dealer data, vehicle specifications, photos, and NHTSA safety recalls. The REST API is served from https://api.auto.dev with API key authentication.
finops:
- has_sources: true
  method: generated
  name: Auto.dev Finops
  primary_unit: ''
  service_category: Web and Data
  slug: auto-dev-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/auto-dev.png
json_schemas:
- name: IncentivesResponse
  property_count: 3
  slug: auto-dev-incentives-response
- name: InterestRatesResponse
  property_count: 6
  slug: auto-dev-interest-rates-response
- name: Listing
  property_count: 10
  slug: auto-dev-listing
- name: ListingsResponse
  property_count: 3
  slug: auto-dev-listings-response
- name: OemBuildDataResponse
  property_count: 2
  slug: auto-dev-oem-build-data-response
- name: OemBuildPartialResponse
  property_count: 6
  slug: auto-dev-oem-build-partial-response
- name: OpenRecallsResponse
  property_count: 5
  slug: auto-dev-open-recalls-response
- name: PlateToVinResponse
  property_count: 10
  slug: auto-dev-plate-to-vin-response
- name: PriceResponse
  property_count: 11
  slug: auto-dev-price-response
- name: SingleListingResponse
  property_count: 1
  slug: auto-dev-single-listing-response
- name: SpecsResponse
  property_count: 2
  slug: auto-dev-specs-response
- name: TaxesFeesResponse
  property_count: 9
  slug: auto-dev-taxes-fees-response
- name: TotalCostOwnershipResponse
  property_count: 3
  slug: auto-dev-total-cost-ownership-response
- name: VehiclePaymentsResponse
  property_count: 7
  slug: auto-dev-vehicle-payments-response
- name: VehicleRecallsPartialResponse
  property_count: 6
  slug: auto-dev-vehicle-recalls-partial-response
- name: VehicleRecallsResponse
  property_count: 4
  slug: auto-dev-vehicle-recalls-response
- name: VehicleSpecsPartialResponse
  property_count: 8
  slug: auto-dev-vehicle-specs-partial-response
- name: VehicleSpecsResponse
  property_count: 6
  slug: auto-dev-vehicle-specs-response
- name: VinDecodePartialResponse
  property_count: 7
  slug: auto-dev-vin-decode-partial-response
- name: VinDecodeResponse
  property_count: 14
  slug: auto-dev-vin-decode-response
jsonld:
- class_count: 53
  name: Auto Dev Context
  property_count: 206
  slug: auto-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.auto.dev over HTTP.
  name: Auto.dev MCP Server
  slug: auto-dev
modified: '2026-06-21'
name: Auto.dev
nav: Providers
network: true
overview: 'Auto.dev publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Financial Calculations API, Pricing & Incentives API, Safety & Recalls API, and 9 more. Tagged areas include Automotive, Vehicle Data, VIN Decoding, Vehicle Listings, and Recalls.


  The Auto.dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Auto.dev''s developer surface includes CLI, support, pricing, getting-started guide, API reference, authentication, documentation, and 28 more developer resources.'
plans:
- name: Auto.dev Plans Pricing
  plan_count: 3
  slug: auto-dev-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Auto.dev Rate Limits
  slug: auto-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Auto.dev API Rules
  rule_count: 74
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 12
  slug: auto-dev-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.3
  coverage:
    artifact_dirs: 32
    catalog_earned: 71.8
    catalog_earned_first_party: 0.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 66.9
    discoverability: 80.0
    operational_transparency: 21.4
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/auto-dev/auto-dev-2026-07-25T201815.png
security:
- kind: authentication
  name: Auto.dev Authentication
  slug: auto-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Auto.dev Domain Security
  slug: auto-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Auto.dev Vulnerability Disclosure
  slug: auto-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: auto-dev-vehicle-information
  slug: auto-dev-vehicle-information
  url: https://artifacts.apis.io/auto-dev/skills/auto-dev-vehicle-information.md
slug: auto-dev
tags:
- Automotive
- Vehicle Data
- VIN Decoding
- Vehicle Listings
- Recalls
website: https://www.auto.dev
---
