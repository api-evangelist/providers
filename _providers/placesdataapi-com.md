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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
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
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PlacesData API Agentic Access
  operation_count: 11
  slug: placesdataapi-com-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- description: Remote Streamable HTTP Model Context Protocol server exposing the PlacesData API endpoints as read-only tools for Claude, Cursor, ChatGPT connectors and other MCP clients, authenticated with OAuth 2.1
  name: PlacesData API Remote MCP Server
  slug: placesdata-mcp-server
- baseURL: https://api.placesdataapi.com
  baseurl_source: declared
  description: Website email extraction, direct phone verification, and social profile discovery across 8 platforms.
  name: PlacesData API B2B Contact Enrichment API
  slug: placesdataapi-com-b2b-contact-enrichment-api
- baseURL: https://api.placesdataapi.com
  baseurl_source: declared
  description: Full Google Business Profile metadata, verified customer reviews, owner replies, and high-resolution storefront photos.
  name: PlacesData API Business Details & Media API
  slug: placesdataapi-com-business-details-media-api
- baseURL: https://api.placesdataapi.com
  baseurl_source: declared
  description: Real-time typeahead place predictions and reverse geocoding from GPS coordinates to street addresses.
  name: PlacesData API Geocoding & Autocomplete API
  slug: placesdataapi-com-geocoding-autocomplete-api
- baseURL: https://api.placesdataapi.com
  baseurl_source: declared
  description: Natural-language text search and geographic radius / bounding-box discovery across 200M+ Google Maps businesses.
  name: PlacesData API Place Search & Discovery API
  slug: placesdataapi-com-place-search-discovery-api
- baseURL: https://api.placesdataapi.com
  baseurl_source: declared
  description: The Places API from PlacesData API, for places.
  name: PlacesData API Places API
  slug: placesdataapi-com-places-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/placesdataapi-com/agentic-access/placesdataapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/placesdataapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/placesdataapi-com/rate-limits/placesdataapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/placesdataapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/placesdataapi-com/plans/placesdataapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/placesdataapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/placesdataapi-com/rules/placesdataapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/placesdataapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/placesdataapi-com/json-ld/placesdataapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/placesdataapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/placesdataapi-com/vocabulary/placesdataapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/placesdataapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/placesdataapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/placesdataapi-com/data-model/placesdataapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/placesdataapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/placesdataapi-com/conventions/placesdataapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/placesdataapi-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/placesdataapi-com/sandbox/placesdataapi-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/placesdataapi-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/placesdataapi-com/lifecycle/placesdataapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/placesdataapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/placesdataapi-com/errors/placesdataapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/placesdataapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/placesdataapi-com/conformance/placesdataapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/placesdataapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/placesdataapi-com/llms/placesdataapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/placesdataapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/placesdataapi-com/a2a/placesdataapi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/placesdataapi-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/placesdataapi-com/mcp/placesdataapi-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/placesdataapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/placesdataapi-com/well-known/placesdataapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/placesdataapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/placesdataapi-com/hosts/placesdataapi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/placesdataapi-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/placesdataapi-com/integrations/placesdataapi-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/placesdataapi-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/placesdataapi-com/vendors/placesdataapi-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/placesdataapi-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://placesdataapi.com/status
- group: auth
  href: https://artifacts.apis.io/placesdataapi-com/authentication/placesdataapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/placesdataapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/placesdataapi-com/security/placesdataapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/placesdataapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://placesdataapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://placesdataapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://placesdataapi.com/docs/places-search
- group: start
  title: ''
  type: GettingStarted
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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://placesdataapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://placesdataapi.com/privacy
- group: build
  title: ''
  type: Integrations
  url: https://placesdataapi.com/integrations
- group: docs
  title: ''
  type: Guides
  url: https://placesdataapi.com/guides
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://placesdataapi.com/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://placesdataapi.com/privacy
created: '2026-12-23'
description: 'PlacesData API is a pay-as-you-go REST API and remote MCP server for Google Maps local business data: natural-language place search, viewport and radius discovery, full business profiles with E.164 phone numbers and opening hours, verified customer reviews, storefront photos, autocomplete, reverse geocoding, website B2B email and social link enrichment, WhatsApp number and business account checks, and Overture Maps POI search. Access is by pd_live_ API key with free sign-up credits, OAuth 2.1 for MCP clients, or keyless Base Mainnet USDC x402 micropayments per call.'
image: https://placesdataapi.com/opengraph-image?22710ebc410fd647
json_schemas:
- name: LeadEnrichResponse
  property_count: 6
  slug: placesdataapi-com-lead-enrich-response
- name: PlaceDetailsResponse
  property_count: 6
  slug: placesdataapi-com-place-details-response
- name: PlacePhotosResponse
  property_count: 6
  slug: placesdataapi-com-place-photos-response
- name: PlaceReviewsResponse
  property_count: 13
  slug: placesdataapi-com-place-reviews-response
- name: PlaceSearchResponse
  property_count: 6
  slug: placesdataapi-com-place-search-response
- name: ReverseGeocodeResponse
  property_count: 4
  slug: placesdataapi-com-reverse-geocode-response
jsonld:
- class_count: 25
  name: Placesdataapi Com Context
  property_count: 125
  slug: placesdataapi-com-context
layout: provider
mcp_servers:
- description: Official remote Streamable HTTP MCP server for PlacesData API exposing Google Maps local business search, nearby discovery, place details, reviews, photos, autocomplete, reverse geocoding, website con
  name: PlacesData API Remote MCP Server
  slug: placesdata-api-remote-mcp-server
modified: '2026-12-23'
name: PlacesData API
nav: Providers
network: true
overview: 'PlacesData API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including B2B Contact Enrichment API, Business Details & Media API, Geocoding & Autocomplete API, and 3 more. Tagged areas include Company, Geocoding, Local Business Data, Maps, and Places.


  The PlacesData API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PlacesData API''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 29 more developer resources.'
plans:
- name: PlacesData API Plans Pricing
  plan_count: 13
  slug: placesdataapi-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 6
  name: PlacesData API Rate Limits
  slug: placesdataapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: PlacesData API API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 8
  slug: placesdataapi-com-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.35
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 83.4
    developer_ergonomics: 48.3
    discoverability: 91.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PlacesData API Authentication
  slug: placesdataapi-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: PlacesData API Domain Security
  slug: placesdataapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: geocode-and-verify-contact
  slug: placesdataapi-com-geocode-and-verify-contact
  url: https://artifacts.apis.io/placesdataapi-com/skills/placesdataapi-com-geocode-and-verify-contact.md
- name: local-business-lead-list
  slug: placesdataapi-com-local-business-lead-list
  url: https://artifacts.apis.io/placesdataapi-com/skills/placesdataapi-com-local-business-lead-list.md
- name: place-reviews-and-photos
  slug: placesdataapi-com-place-reviews-and-photos
  url: https://artifacts.apis.io/placesdataapi-com/skills/placesdataapi-com-place-reviews-and-photos.md
- name: placesdataapi
  slug: placesdataapi-com-provider-skill
  url: https://artifacts.apis.io/placesdataapi-com/skills/placesdataapi-com-provider-skill.md
slug: placesdataapi-com
tags:
- Company
- Geocoding
- Local Business Data
- Maps
- Places
- Reviews
- Lead Generation
- Data Enrichment
- MCP
- x402
website: https://placesdataapi.com/
---
