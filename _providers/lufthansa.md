---
access_model:
  confidence: medium
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Lufthansa Agentic Access
  operation_count: 15
  slug: lufthansa-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- description: 'The Lufthansa Partner API exposes deeplinks, fares, pricing offers, and seat details for integration partners. NDC capabilities including Smart Offer, NDC Bonus, Servicing, and Technology are part of '
  name: Lufthansa Partner API
  slug: partner-api
- description: The FlightOps and Crew API provides crew-specific services including check-in times, duty events, and weather information for operational use cases.
  name: Lufthansa FlightOps and Crew API
  slug: flightops-crew
- description: The Lufthansa Cargo API provides shipment tracking and LH CARGO flight routings.
  name: Lufthansa Cargo API
  slug: cargo
- description: The Notifications API delivers FlightUpdate notifications and JWT-based authentication tokens for streaming flight events.
  name: Lufthansa Notifications API
  slug: notifications
- baseURL: https://api.lufthansa.com/v1
  baseurl_source: declared
  description: The Cargo API from Lufthansa — 2 operation(s) for cargo.
  name: Lufthansa Cargo API
  slug: lufthansa-cargo-api
- baseURL: https://api.lufthansa.com/v1
  baseurl_source: declared
  description: The Offers API from Lufthansa — 2 operation(s) for offers.
  name: Lufthansa Offers API
  slug: lufthansa-offers-api
- baseURL: https://api.lufthansa.com/v1
  baseurl_source: declared
  description: The Operations API from Lufthansa — 5 operation(s) for operations.
  name: Lufthansa Operations API
  slug: lufthansa-operations-api
- baseURL: https://api.lufthansa.com/v1
  baseurl_source: declared
  description: The Reference Data API from Lufthansa — 6 operation(s) for reference data.
  name: Lufthansa Reference Data API
  slug: lufthansa-reference-data-api
artifact_total: 28
collections:
- collection_type: open
  name: Lufthansa LH Public Cargo API
  slug: open-lufthansa-cargo-api
- collection_type: open
  name: Lufthansa LH Public Cargo Offers API
  slug: open-lufthansa-offers-api
- collection_type: open
  name: Lufthansa LH Public Cargo Operations API
  slug: open-lufthansa-operations-api
- collection_type: open
  name: Lufthansa LH Public Cargo Reference Data API
  slug: open-lufthansa-reference-data-api
- collection_type: open
  name: Lufthansa LH Public API
  slug: open-lufthansa
common:
- group: commercial
  href: https://artifacts.apis.io/lufthansa/plans/lufthansa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lufthansa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lufthansa/rate-limits/lufthansa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lufthansa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lufthansa/finops/lufthansa-finops.yml
  title: ''
  type: FinOps
  url: finops/lufthansa-finops.yml
- group: other
  href: https://artifacts.apis.io/lufthansa/capabilities/lufthansa-capability-edges.yml
  title: Lufthansa Business Capability Map
  type: CapabilityMap
  url: capabilities/lufthansa-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lufthansa/agentic-access/lufthansa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lufthansa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lufthansa/security/lufthansa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lufthansa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lufthansa/authentication/lufthansa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lufthansa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lufthansa/scopes/lufthansa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lufthansa-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lufthansa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lufthansa
- group: company
  title: ''
  type: Website
  url: https://www.lufthansagroup.com
- group: start
  title: ''
  type: Portal
  url: https://developer.lufthansa.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lufthansa.com/docs/read/api_details
- group: auth
  title: ''
  type: Authentication
  url: https://developer.lufthansa.com/docs/read/Authentication
- group: start
  title: ''
  type: Signup
  url: https://developer.lufthansa.com/user/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.lufthansa.com/docs/read/General_Terms_and_Conditions
created: '2024-07-02'
description: The Lufthansa Group is a global aviation group that plays a leading role in its European home market. The Lufthansa Open API developer portal exposes reference data, flight operations, offers, notifications, and cargo APIs secured with OAuth2 for partner and public consumers.
finops:
- has_sources: true
  method: generated
  name: Lufthansa Finops
  primary_unit: ''
  service_category: Travel
  slug: lufthansa-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lufthansa.png
json_schemas:
- name: Airport
  property_count: 8
  slug: lufthansa-airport
- name: AirportResource
  property_count: 2
  slug: lufthansa-airportresource
- name: AirportResponse
  property_count: 1
  slug: lufthansa-airportresponse
- name: Coordinate
  property_count: 2
  slug: lufthansa-coordinate
- name: Link
  property_count: 2
  slug: lufthansa-link
- name: Name
  property_count: 2
  slug: lufthansa-name
json_structures:
- name: Lufthansa Structure
  property_count: 0
  slug: lufthansa-structure
layout: provider
modified: '2026-05-19'
name: Lufthansa
nav: Providers
network: true
overview: 'Lufthansa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Cargo API, Offers API, Operations API, and 5 more. Tagged areas include Airlines, Travel, Aviation, and Flights.


  The Lufthansa catalog on APIs.io includes 1 Spectral governance ruleset.


  Lufthansa''s developer surface includes authentication, developer portal, documentation, signup flow, and 12 more developer resources.'
plans:
- name: Lufthansa Plans Pricing
  plan_count: 2
  slug: lufthansa-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Lufthansa Rate Limits
  slug: lufthansa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Lufthansa — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: lufthansa-jsonschema-spectral-rules
scopes:
- name: Lufthansa Scopes
  scope_count: 1
  slug: lufthansa-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 27.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 39.3
    catalog_earned_first_party: 0.0
    catalog_gap: 75.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 49.8
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 27.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lufthansa/lufthansa-2026-06-20T184749.png
security:
- kind: authentication
  name: Lufthansa Authentication
  slug: lufthansa-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Lufthansa Domain Security
  slug: lufthansa-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: lufthansa
tags:
- Airlines
- Travel
- Aviation
- Flights
website: https://www.lufthansagroup.com
---
