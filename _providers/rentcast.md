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
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: RentCast Agentic Access
  operation_count: 10
  slug: rentcast-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://api.rentcast.io/v1
  baseurl_source: declared
  description: The Avm API from RentCast — 2 operation(s) for avm.
  name: RentCast Avm API
  slug: rentcast-avm-api
- baseURL: https://api.rentcast.io/v1
  baseurl_source: declared
  description: The Listings API from RentCast — 4 operation(s) for listings.
  name: RentCast Listings API
  slug: rentcast-listings-api
- baseURL: https://api.rentcast.io/v1
  baseurl_source: declared
  description: The Markets API from RentCast — 1 operation(s) for markets.
  name: RentCast Markets API
  slug: rentcast-markets-api
- baseURL: https://api.rentcast.io/v1
  baseurl_source: declared
  description: The Properties API from RentCast — 3 operation(s) for properties.
  name: RentCast Properties API
  slug: rentcast-properties-api
artifact_total: 24
collections:
- collection_type: open
  name: RentCast Avm API
  slug: open-rentcast-avm-api
- collection_type: open
  name: RentCast Avm Listings API
  slug: open-rentcast-listings-api
- collection_type: open
  name: RentCast Avm Markets API
  slug: open-rentcast-markets-api
- collection_type: open
  name: RentCast Avm Properties API
  slug: open-rentcast-properties-api
- collection_type: open
  name: RentCast API
  slug: open-rentcast
common:
- group: build
  href: https://artifacts.apis.io/rentcast/mcp/rentcast-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rentcast-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/rentcast/rules/rentcast-rules.yml
  title: ''
  type: Spectral
  url: rules/rentcast-rules.yml
- group: design
  href: https://artifacts.apis.io/rentcast/rules/rentcast-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/rentcast-jsonschema-spectral-rules.yml
- group: operate
  href: https://artifacts.apis.io/rentcast/changelog/rentcast-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rentcast-changelog.yml
- group: design
  href: https://artifacts.apis.io/rentcast/conventions/rentcast-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rentcast-conventions.yml
- group: design
  href: https://artifacts.apis.io/rentcast/errors/rentcast-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rentcast-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rentcast/conformance/rentcast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rentcast-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rentcast/llms/rentcast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rentcast-llms.txt
- group: agent
  href: https://artifacts.apis.io/rentcast/mcp/rentcast-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rentcast-mcp.yml
- group: auth
  href: https://artifacts.apis.io/rentcast/well-known/rentcast-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rentcast-help-security.txt
- group: agent
  href: https://artifacts.apis.io/rentcast/well-known/rentcast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rentcast-well-known.yml
- group: other
  href: https://artifacts.apis.io/rentcast/hosts/rentcast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rentcast-hosts.yml
- group: build
  href: https://artifacts.apis.io/rentcast/integrations/rentcast-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rentcast-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rentcast/vendors/rentcast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rentcast-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rentcast.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rentcast.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rentcast.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.rentcast.io/reference/getting-started-guide
- group: docs
  title: ''
  type: APIReference
  url: https://developers.rentcast.io/reference/introduction
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.rentcast.io/changelog
- group: commercial
  href: https://artifacts.apis.io/rentcast/plans/rentcast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rentcast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rentcast/rate-limits/rentcast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rentcast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rentcast/finops/rentcast-finops.yml
  title: ''
  type: FinOps
  url: finops/rentcast-finops.yml
- group: other
  href: https://artifacts.apis.io/rentcast/capabilities/rentcast-capability-edges.yml
  title: RentCast Business Capability Map
  type: CapabilityMap
  url: capabilities/rentcast-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rentcast/agentic-access/rentcast-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rentcast-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rentcast/security/rentcast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentcast-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rentcast/authentication/rentcast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rentcast-authentication.yml
- group: company
  title: RentCast
  type: Website
  url: https://www.rentcast.io
- group: start
  title: RentCast Developer Portal
  type: Portal
  url: https://developers.rentcast.io
- group: start
  title: RentCast API Dashboard
  type: Portal
  url: https://app.rentcast.io/app/api
- group: docs
  title: RentCast API
  type: Documentation
  url: https://www.rentcast.io/api
- group: operate
  title: RentCast Help Center
  type: Support
  url: https://help.rentcast.io
- group: company
  title: RentCast Blog
  type: Blog
  url: https://www.rentcast.io/blog
- group: build
  title: RentCast GitHub
  type: GitHubOrganization
  url: https://github.com/RentCast
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.rentcast.io/llms.txt
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developers.rentcast.io/openapi/rentcast-api.json
- group: docs
  title: AI Tools and MCP
  type: Documentation
  url: https://developers.rentcast.io/reference/ai-tools
created: '2025-03-01'
description: RentCast provides a real estate data API with instant access to over 150 million property records, automated valuation models (AVM) for home value and rent estimates, active and historical sale and rental listings, and aggregate real estate market statistics for US zip codes. The API enables real estate investors, property managers, landlords, and proptech applications to programmatically access comprehensive residential and commercial property data across all 50 US states.
examples:
- key_count: 4
  name: RentCast Property Search Example
  slug: rentcast-property-search-example
- key_count: 4
  name: RentCast Rent Estimate Example
  slug: rentcast-rent-estimate-example
finops:
- has_sources: false
  method: generated
  name: RentCast Finops
  primary_unit: request
  service_category: API
  slug: rentcast-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rentcast.png
json_schemas:
- name: RentCast Property Estimate
  property_count: 6
  slug: rentcast-estimate
- name: RentCast Property Record
  property_count: 21
  slug: rentcast-property
json_structures:
- name: RentCast Property Structure
  property_count: 0
  slug: rentcast-property-structure
jsonld:
- class_count: 22
  name: Rentcast Context
  property_count: 9
  slug: rentcast-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.rentcast.io requiring an API key; 6 tools listed.
  name: RentCast API MCP Server
  slug: rentcast-api-mcp-server
modified: '2026-12-03'
name: RentCast
nav: Providers
network: true
overview: 'RentCast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Avm API, Listings API, Markets API, and 1 more. Tagged areas include Real Estate, Property Data, Valuation, Rental Market, and AVM.


  The RentCast catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  RentCast''s developer surface includes changelog, pricing, getting-started guide, API reference, authentication, developer portal, documentation, and 30 more developer resources.'
plans:
- name: RentCast Plans Pricing
  plan_count: 3
  slug: rentcast-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: RentCast Rate Limits
  slug: rentcast-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RentCast — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rentcast-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: RentCast API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 2
    info: 0
    warn: 3
  slug: rentcast-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 49.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.68
  coverage:
    artifact_dirs: 31
    catalog_earned: 62.2
    catalog_earned_first_party: 0.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 46.5
    discoverability: 85.0
    operational_transparency: 28.6
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rentcast/rentcast-2026-06-20T192855.png
security:
- kind: authentication
  name: RentCast Authentication
  slug: rentcast-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RentCast Domain Security
  slug: rentcast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rentcast
tags:
- Real Estate
- Property Data
- Valuation
- Rental Market
- AVM
website: https://www.rentcast.io
---
