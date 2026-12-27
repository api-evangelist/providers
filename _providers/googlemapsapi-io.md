---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PlacesData Agentic Access
  operation_count: 11
  slug: googlemapsapi-io-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- description: Remote MCP server documented in the PlacesData llms.txt at https://api.placesdataapi.com/mcp, exposing the same places, reviews, geocoding and enrichment capabilities as MCP tools; listed in the MCP r
  name: PlacesData MCP Server
  slug: placesdata-mcp-server
- baseURL: https://api.placesdataapi.com
  baseurl_source: declared
  description: Website email extraction, direct phone verification, and social profile discovery across 8 platforms.
  name: PlacesData B2B Contact Enrichment API
  slug: googlemapsapi-io-b2b-contact-enrichment-api
- baseURL: https://api.placesdataapi.com
  baseurl_source: declared
  description: Full Google Business Profile metadata, verified customer reviews, owner replies, and high-resolution storefront photos.
  name: PlacesData Business Details & Media API
  slug: googlemapsapi-io-business-details-media-api
- baseURL: https://api.placesdataapi.com
  baseurl_source: declared
  description: Real-time typeahead place predictions and reverse geocoding from GPS coordinates to street addresses.
  name: PlacesData Geocoding & Autocomplete API
  slug: googlemapsapi-io-geocoding-autocomplete-api
- baseURL: https://api.placesdataapi.com
  baseurl_source: declared
  description: Natural-language text search and geographic radius / bounding-box discovery across 200M+ Google Maps businesses.
  name: PlacesData Place Search & Discovery API
  slug: googlemapsapi-io-place-search-discovery-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/googlemapsapi-io/agentic-access/googlemapsapi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/googlemapsapi-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/googlemapsapi-io/rate-limits/googlemapsapi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/googlemapsapi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/googlemapsapi-io/plans/googlemapsapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/googlemapsapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/googlemapsapi-io/rules/googlemapsapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/googlemapsapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/googlemapsapi-io/json-ld/googlemapsapi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/googlemapsapi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/googlemapsapi-io/vocabulary/googlemapsapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/googlemapsapi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/googlemapsapi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/googlemapsapi-io/data-model/googlemapsapi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/googlemapsapi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/googlemapsapi-io/conventions/googlemapsapi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/googlemapsapi-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/googlemapsapi-io/sandbox/googlemapsapi-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/googlemapsapi-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/googlemapsapi-io/scopes/googlemapsapi-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/googlemapsapi-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/googlemapsapi-io/lifecycle/googlemapsapi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/googlemapsapi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/googlemapsapi-io/errors/googlemapsapi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/googlemapsapi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/googlemapsapi-io/conformance/googlemapsapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/googlemapsapi-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/googlemapsapi-io/overlays/googlemapsapi-io-placesdata-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/googlemapsapi-io-placesdata-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/googlemapsapi-io/llms/googlemapsapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/googlemapsapi-io-llms.txt
- group: other
  href: https://artifacts.apis.io/googlemapsapi-io/a2a/googlemapsapi-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/googlemapsapi-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/googlemapsapi-io/mcp/googlemapsapi-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/googlemapsapi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/googlemapsapi-io/mcp/googlemapsapi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/googlemapsapi-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/googlemapsapi-io/well-known/googlemapsapi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/googlemapsapi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/googlemapsapi-io/hosts/googlemapsapi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/googlemapsapi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/googlemapsapi-io/integrations/googlemapsapi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/googlemapsapi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/googlemapsapi-io/vendors/googlemapsapi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/googlemapsapi-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/googlemapsapi-io/authentication/googlemapsapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/googlemapsapi-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/googlemapsapi-io/security/googlemapsapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/googlemapsapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://placesdataapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://placesdataapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://placesdataapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://placesdataapi.com/signup
- group: start
  title: ''
  type: Login
  url: https://placesdataapi.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://placesdataapi.com/status
- group: company
  title: ''
  type: Blog
  url: https://placesdataapi.com/guides
- group: operate
  title: ''
  type: Support
  url: mailto:support@placesdataapi.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://placesdataapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://placesdataapi.com/privacy
created: '2026-12-25'
description: 'PlacesData (PlacesData API, placesdataapi.com) publishes a real-time REST and MCP API for Google Maps local business data: local business search, nearby bounding-box discovery, full place details, customer reviews, photos, autocomplete, reverse geocoding, and website B2B email and social profile enrichment for lead generation. Its MCP server is listed in the MCP registry as "Google Maps Places, Reviews & Local Leads API MCP Server", and the googlemapsapi.io domain redirects to placesdataapi.com. Access is by API key with prepaid credits and monthly plans, plus keyless pay-per-call USDC x402 micropayments.'
image: https://placesdataapi.com/apple-icon.png
json_schemas:
- name: LeadEnrichResponse
  property_count: 6
  slug: googlemapsapi-io-lead-enrich-response
- name: PlaceDetailsResponse
  property_count: 6
  slug: googlemapsapi-io-place-details-response
- name: PlacePhotosResponse
  property_count: 6
  slug: googlemapsapi-io-place-photos-response
- name: PlaceReviewsResponse
  property_count: 13
  slug: googlemapsapi-io-place-reviews-response
- name: PlaceSearchResponse
  property_count: 6
  slug: googlemapsapi-io-place-search-response
- name: ReverseGeocodeResponse
  property_count: 4
  slug: googlemapsapi-io-reverse-geocode-response
jsonld:
- class_count: 25
  name: Googlemapsapi Io Context
  property_count: 125
  slug: googlemapsapi-io-context
layout: provider
mcp_servers:
- description: Official remote Streamable HTTP MCP server for PlacesData API (placesdataapi.com), listed in the MCP registry as "Google Maps Places, Reviews & Local Leads API MCP Server". Discovery (initialize, tool
  name: PlacesData MCP Server
  slug: placesdata-mcp-server
modified: '2026-12-25'
name: PlacesData
nav: Providers
network: true
overview: 'PlacesData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including B2B Contact Enrichment API, Business Details & Media API, Geocoding & Autocomplete API, and 2 more. Tagged areas include Company, Google Maps, Places, Local Business Data, and Reviews.


  The PlacesData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PlacesData''s developer surface includes sandbox, authentication, documentation, pricing, signup flow, engineering blog, support, and 28 more developer resources.'
plans:
- name: PlacesData Plans Pricing
  plan_count: 8
  slug: googlemapsapi-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 6
  name: PlacesData Rate Limits
  slug: googlemapsapi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: PlacesData API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 6
  slug: googlemapsapi-io-rules
scopes:
- name: PlacesData Scopes
  scope_count: 1
  slug: googlemapsapi-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.12
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 84.2
    developer_ergonomics: 36.6
    discoverability: 91.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PlacesData Authentication
  slug: googlemapsapi-io-authentication
  summary_line: apiKey/http/oauth2/x402 · 5 schemes
- kind: domain-security
  name: PlacesData Domain Security
  slug: googlemapsapi-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: find-local-business-leads
  slug: googlemapsapi-io-find-local-business-leads
  url: https://artifacts.apis.io/googlemapsapi-io/skills/googlemapsapi-io-find-local-business-leads.md
- name: research-a-place
  slug: googlemapsapi-io-research-a-place
  url: https://artifacts.apis.io/googlemapsapi-io/skills/googlemapsapi-io-research-a-place.md
- name: search-overture-places
  slug: googlemapsapi-io-search-overture-places
  url: https://artifacts.apis.io/googlemapsapi-io/skills/googlemapsapi-io-search-overture-places.md
- name: verify-contact-and-location
  slug: googlemapsapi-io-verify-contact-and-location
  url: https://artifacts.apis.io/googlemapsapi-io/skills/googlemapsapi-io-verify-contact-and-location.md
slug: googlemapsapi-io
tags:
- Company
- Google Maps
- Places
- Local Business Data
- Reviews
- Lead Generation
- Geocoding
- MCP
website: https://placesdataapi.com/
---
