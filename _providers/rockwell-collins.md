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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Rockwell Collins Agentic Access
  operation_count: 58
  slug: rockwell-collins-agentic-access
  summary_line: 58 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Collins Digital Exchange is a developer portal operated by Collins Aerospace providing API products for aerospace integration. The portal provides quick-start guides and authenticated access to Co
  name: Collins Digital Exchange APIs
  slug: collins-digital-exchange-apis
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: The airports API from Rockwell Collins — 17 operation(s) for airports.
  name: Rockwell Collins Airports API
  slug: rockwell-collins-airports-api
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: AeroAPI alerting can be used to configure and receive real-time alerts on key flight events. With customizable alerting offered by our alert endpoints, AeroAPI empowers users to selectively pick vario
  name: Rockwell Collins Alerts API
  slug: rockwell-collins-alerts-api
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: The flights API from Rockwell Collins — 11 operation(s) for flights.
  name: Rockwell Collins Flights API
  slug: rockwell-collins-flights-api
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: 'Foresight endpoints provide access to FlightAware''s Foresight predictive models and predictions for key events. Our advanced machine learning (ML) models identify key influencing factors for a flight '
  name: Rockwell Collins Foresight API
  slug: rockwell-collins-foresight-api
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: The history API from Rockwell Collins — 5 operation(s) for history.
  name: Rockwell Collins History API
  slug: rockwell-collins-history-api
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: The miscellaneous API from Rockwell Collins — 6 operation(s) for miscellaneous.
  name: Rockwell Collins Miscellaneous API
  slug: rockwell-collins-miscellaneous-api
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: The operators API from Rockwell Collins — 8 operation(s) for operators.
  name: Rockwell Collins Operators API
  slug: rockwell-collins-operators-api
artifact_total: 28
collections:
- collection_type: open
  name: AeroAPI
  slug: open-flightaware-aeroapi
- collection_type: open
  name: Aero airports API
  slug: open-rockwell-collins-airports-api
- collection_type: open
  name: Aero airports alerts API
  slug: open-rockwell-collins-alerts-api
- collection_type: open
  name: Aero airports flights API
  slug: open-rockwell-collins-flights-api
- collection_type: open
  name: Aero airports foresight API
  slug: open-rockwell-collins-foresight-api
- collection_type: open
  name: Aero airports history API
  slug: open-rockwell-collins-history-api
- collection_type: open
  name: Aero airports miscellaneous API
  slug: open-rockwell-collins-miscellaneous-api
- collection_type: open
  name: Aero airports operators API
  slug: open-rockwell-collins-operators-api
common:
- group: commercial
  href: https://artifacts.apis.io/rockwell-collins/plans/rockwell-collins-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rockwell-collins-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rockwell-collins/rate-limits/rockwell-collins-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rockwell-collins-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rockwell-collins/finops/rockwell-collins-finops.yml
  title: ''
  type: FinOps
  url: finops/rockwell-collins-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.rtx.com/news/
- group: other
  title: United Technologies
  type: ParentCompany
  url: https://apis.io/providers/united-technologies/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/flightaware/aeroapps/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/flightaware/aeroapps/releases
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/flightaware/aeroapps/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/rockwell-collins/agentic-access/rockwell-collins-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rockwell-collins-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rockwell-collins/security/rockwell-collins-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rockwell-collins-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rockwell-collins/authentication/rockwell-collins-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rockwell-collins-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rockwell-collins
- group: company
  title: ''
  type: Website
  url: https://www.rockwellcollins.com
- group: company
  title: ''
  type: Website
  url: https://www.rtx.com/collinsaerospace/
- group: start
  title: ''
  type: Portal
  url: https://developer.collins.com/api-products
- group: start
  title: ''
  type: Portal
  url: https://portal.rockwellcollins.com/
- group: start
  title: ''
  type: Portal
  url: https://customers.collinsaerospace.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.flightaware.com/commercial/aeroapi/
- group: operate
  title: ''
  type: Support
  url: https://www.rtx.com/collinsaerospace/what-we-do/service-and-support/support/support-lookup
- group: docs
  href: https://artifacts.apis.io/rockwell-collins/openapi/_original/flightaware-aeroapi-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/flightaware-aeroapi-openapi.yml
- group: docs
  href: https://artifacts.apis.io/rockwell-collins/json-schema/rockwell-collins-flight-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rockwell-collins-flight-schema.json
- group: design
  href: https://artifacts.apis.io/rockwell-collins/json-structure/rockwell-collins-flight-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/rockwell-collins-flight-structure.json
- group: design
  href: https://artifacts.apis.io/rockwell-collins/json-ld/rockwell-collins-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/rockwell-collins-context.jsonld
- group: design
  href: https://artifacts.apis.io/rockwell-collins/vocabulary/rockwell-collins-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rockwell-collins-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rockwell-collins/rules/rockwell-collins-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/rockwell-collins-rules.yml
created: '2026-03-24'
description: Rockwell Collins was a major American company providing avionics and information technology systems and services to government agencies and aircraft manufacturers. In 2018, Rockwell Collins was acquired by United Technologies and became part of Collins Aerospace, a subsidiary of RTX Corporation (formerly Raytheon Technologies). Collins Aerospace provides flight deck systems, cabin electronics, mission systems, communications, and advanced data services including FlightAware AeroAPI for aviation data. The Collins Digital Exchange offers API products for aerospace and defense integration.
examples:
- key_count: 5
  name: Aeroapi Get Flight Example
  slug: aeroapi-get-flight-example
finops:
- has_sources: false
  method: generated
  name: Rockwell Collins Finops
  primary_unit: request
  service_category: API
  slug: rockwell-collins-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rockwell-collins.png
json_schemas:
- name: FlightAware AeroAPI Flight
  property_count: 29
  slug: rockwell-collins-flight
json_structures:
- name: Rockwell Collins Flight Structure
  property_count: 0
  slug: rockwell-collins-flight-structure
jsonld:
- class_count: 3
  name: Rockwell Collins Context
  property_count: 31
  slug: rockwell-collins-context
layout: provider
modified: '2026-10-06'
name: Rockwell Collins
nav: Providers
network: true
overview: 'Rockwell Collins publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Airports API, Alerts API, Flights API, and 5 more. Tagged areas include Avionics, Aerospace, Defense, Aviation, and Flight Deck.


  The Rockwell Collins catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Rockwell Collins'' developer surface includes engineering blog, authentication, developer portal, documentation, support, and 20 more developer resources.'
plans:
- name: Rockwell Collins Plans Pricing
  plan_count: 3
  slug: rockwell-collins-plans-pricing
press:
- date: ''
  title: Pradeep Ramalingam - Rockwell Collins
  url: https://sg.linkedin.com/in/pradeep-ramalingam-43246965
- date: ''
  title: United Technologies acquires Rockwell Collins for $30 ...
  url: https://www.therobotreport.com/united-technologies-acquires-rockwell-collins-30-billion/
- date: ''
  title: Digital Careers | Collins Aerospace
  url: https://www.rtx.com/collinsaerospace/careers/digital-careers
- date: ''
  title: United Technologies Announces Intention to Separate Into ...
  url: https://www.prnewswire.com/news-releases/united-technologies-announces-intention-to-separate-into-three-independent-companies-completes-acquisition-of-rockwell-collins-300755507.html
- date: ''
  title: Rockwell Collins Airport Solutions Enhance Operations at ...
  url: https://www.airport-technology.com/contractors/consult/arinc-airports/pressreleases/terminal-operations-noi-bai/
random_paper: 28
rate_limits:
- limit_count: 5
  name: Rockwell Collins Rate Limits
  slug: rockwell-collins-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rockwell Collins — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: rockwell-collins-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Rockwell Collins API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 5
  slug: rockwell-collins-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: -1.29
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.34
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 63.6
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 25.0
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rockwell-collins/rockwell-collins-2026-06-20T193203.png
security:
- kind: authentication
  name: Rockwell Collins Authentication
  slug: rockwell-collins-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rockwell Collins Domain Security
  slug: rockwell-collins-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rockwell-collins
tags:
- Avionics
- Aerospace
- Defense
- Aviation
- Flight Deck
- Fortune 500
website: https://www.rockwellcollins.com
---
