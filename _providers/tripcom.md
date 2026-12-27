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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Trip.com Agentic Access
  operation_count: 4
  slug: tripcom-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.trip.com/ai-resource
  baseurl_source: declared
  description: The SearchAttractionAndActivity API from Trip.com — 1 operation(s) for searchattractionandactivity.
  name: Trip.com SearchAttractionAndActivity API
  slug: tripcom-searchattractionandactivity-api
- baseURL: https://www.trip.com/ai-resource
  baseurl_source: declared
  description: The SearchCars API from Trip.com — 1 operation(s) for searchcars.
  name: Trip.com SearchCars API
  slug: tripcom-searchcars-api
- baseURL: https://www.trip.com/ai-resource
  baseurl_source: declared
  description: The SearchFlightTicket API from Trip.com — 1 operation(s) for searchflightticket.
  name: Trip.com SearchFlightTicket API
  slug: tripcom-searchflightticket-api
- baseURL: https://www.trip.com/ai-resource
  baseurl_source: declared
  description: The SearchHotel API from Trip.com — 1 operation(s) for searchhotel.
  name: Trip.com SearchHotel API
  slug: tripcom-searchhotel-api
artifact_total: 16
collections:
- collection_type: open
  name: Trip.com Plugin- Personal Travel Assistant. SearchAttractionAndActivity API
  slug: open-tripcom-searchattractionandactivity-api
- collection_type: open
  name: Trip.com Plugin- Personal Travel Assistant. SearchAttractionAndActivity SearchCars API
  slug: open-tripcom-searchcars-api
- collection_type: open
  name: Trip.com Plugin- Personal Travel Assistant. SearchAttractionAndActivity SearchFlightTicket API
  slug: open-tripcom-searchflightticket-api
- collection_type: open
  name: Trip.com Plugin- Personal Travel Assistant. SearchAttractionAndActivity SearchHotel API
  slug: open-tripcom-searchhotel-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.trip.com/
- group: other
  href: https://artifacts.apis.io/tripcom/overlays/tripcom-plugin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tripcom-plugin-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/tripcom/security/tripcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripcom-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tripcom/agentic-access/tripcom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tripcom-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/tripcom/llms/tripcom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tripcom-llms.txt
- group: agent
  href: https://artifacts.apis.io/tripcom/well-known/tripcom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tripcom-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tripcom/mcp/tripcom-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tripcom-mcp.yml
- group: design
  href: https://artifacts.apis.io/tripcom/conformance/tripcom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tripcom-conformance.yml
- group: design
  href: https://artifacts.apis.io/tripcom/lifecycle/tripcom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tripcom-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tripcom/conventions/tripcom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tripcom-conventions.yml
- group: agent
  href: https://artifacts.apis.io/tripcom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.trip.com
- group: company
  title: ''
  type: Blog
  url: https://www.trip.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.trip.com/ask/questions/trip.com-customer-service.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pages.trip.com/service-guideline/terms-en-xx.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pages.trip.com/service-guideline/privacy-policy-en-xx.html
created: '2026-07-17'
description: Trip.com is a leading global online travel agency and part of Trip.com Group, offering one-stop travel booking for flights, hotels, trains, car rentals, airport transfers, attraction tickets, tours, and vacation packages across 39 countries and regions in 24 languages. Trip.com publishes a public AI travel-assistant plugin API (an OpenAI-plugin-style OpenAPI at www.trip.com/ai-resource) that lets assistants search flights, hotels, car hire, and attractions/activities and return deep booking links, alongside a published llms.txt describing its site structure for AI agents.
image: https://ak-d.tripcdn.com/images/1o14712000bc9tm39E62A.jpg
layout: provider
modified: '2026-07-21'
name: Trip.com
nav: Providers
network: true
overview: 'Trip.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including SearchAttractionAndActivity API, SearchCars API, SearchFlightTicket API, and 1 more. Tagged areas include Company, Travel, Hotels, Flights, and Car Rental.


  The Trip.com catalog on APIs.io includes 1 Spectral governance ruleset.


  Trip.com''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Trip.com API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: tripcom-rules
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.25
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 47.3
    developer_ergonomics: 18.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 25.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tripcom/tripcom-2026-09-02T164241.png
security:
- kind: domain-security
  name: Trip.com Domain Security
  slug: tripcom-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: Plan a trip (flights + hotels + things to do)
  slug: tripcom-plan-trip
  url: https://artifacts.apis.io/tripcom/skills/tripcom-plan-trip.md
- name: Search attractions and activities on Trip.com
  slug: tripcom-search-attractions
  url: https://artifacts.apis.io/tripcom/skills/tripcom-search-attractions.md
- name: Search rental cars on Trip.com
  slug: tripcom-search-cars
  url: https://artifacts.apis.io/tripcom/skills/tripcom-search-cars.md
- name: Search flights on Trip.com
  slug: tripcom-search-flights
  url: https://artifacts.apis.io/tripcom/skills/tripcom-search-flights.md
- name: Search hotels on Trip.com
  slug: tripcom-search-hotels
  url: https://artifacts.apis.io/tripcom/skills/tripcom-search-hotels.md
slug: tripcom
tags:
- Company
- Travel
- Hotels
- Flights
- Car Rental
- Attractions
- Trains
- Booking
- Itinerary
- AI Plugin
website: https://www.trip.com/
---
