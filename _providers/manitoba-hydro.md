---
access_model:
  confidence: high
  label: Free · Anonymous, no registration, no documentation
  onboarding: self-serve
  pricing: free
  public: true
  source:
  - documentation
  - probes
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: A hosted Esri feature service published by Manitoba Hydro's ArcGIS Online organization (org id QoeQkfdOG126FqSi, org name "Manitoba Hydro", item owner dcarpenter@hydro.mb.ca) carrying live unplanned p
  name: Manitoba Hydro Current Power Outages
  slug: manitoba-hydro-current-power-outages
- description: A hosted Esri feature service published by the same Manitoba Hydro ArcGIS Online organization carrying planned outage areas. The item description states the layer "contains planned power outages and t
  name: Manitoba Hydro Planned Power Outages
  slug: manitoba-hydro-planned-power-outages
- description: An ArcGIS Server 10.91 REST services directory hosted on Manitoba Hydro's own domain at maps.hydro.mb.ca, readable anonymously. The root listing returned nine folders (ARL, ConTrack, DISTAPPS, GDS, JU
  name: Manitoba Hydro ArcGIS Server Reference Data
  slug: manitoba-hydro-arcgis-server-reference-data
- description: 'Manitoba Hydro''s near-real-time hydrological monitoring application, a KISTERS WISKI Web Public deployment documented on hydro.mb.ca and reachable at https://www.hydro.mb.ca/hydrologicalData/static/. '
  name: Manitoba Hydro Hydrological Data
  slug: manitoba-hydro-hydrological-data
artifact_total: 19
common:
- group: auth
  href: https://artifacts.apis.io/manitoba-hydro/security/manitoba-hydro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/manitoba-hydro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/manitoba-hydro/security/manitoba-hydro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manitoba-hydro-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/manitoba-hydro/well-known/manitoba-hydro-well-known.yml
  title: /.well-known/ discovery surface across every hydro.mb.ca host
  type: WellKnown
  url: well-known/manitoba-hydro-well-known.yml
- group: auth
  href: https://artifacts.apis.io/manitoba-hydro/well-known/manitoba-hydro-security.txt
  title: RFC 9116 security.txt (captured verbatim)
  type: SecurityTxt
  url: well-known/manitoba-hydro-security.txt
- group: auth
  href: https://artifacts.apis.io/manitoba-hydro/authentication/manitoba-hydro-authentication.yml
  title: Authentication profile — anonymous on every published surface
  type: Authentication
  url: authentication/manitoba-hydro-authentication.yml
- group: design
  href: https://artifacts.apis.io/manitoba-hydro/conventions/manitoba-hydro-conventions.yml
  title: Cross-cutting request/response semantics
  type: Conventions
  url: conventions/manitoba-hydro-conventions.yml
- group: design
  href: https://artifacts.apis.io/manitoba-hydro/errors/manitoba-hydro-problem-types.yml
  title: Error envelopes and reproduced failure modes
  type: ErrorCatalog
  url: errors/manitoba-hydro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/manitoba-hydro/conformance/manitoba-hydro-conformance.yml
  title: Standards conformance — OGC WFS 2.0.0 and RFC 9116 only
  type: Conformance
  url: conformance/manitoba-hydro-conformance.yml
- group: design
  href: https://artifacts.apis.io/manitoba-hydro/lifecycle/manitoba-hydro-lifecycle.yml
  title: Versioning, deprecation, SLA and freshness posture
  type: Lifecycle
  url: lifecycle/manitoba-hydro-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/manitoba-hydro/data-model/manitoba-hydro-data-model.yml
  title: Entity graph and inferred joins across the four data islands
  type: DataModel
  url: data-model/manitoba-hydro-data-model.yml
- group: build
  href: https://artifacts.apis.io/manitoba-hydro/examples/_index.yml
  title: Captured live requests and responses
  type: Examples
  url: examples/_index.yml
- group: agent
  href: https://artifacts.apis.io/manitoba-hydro/llms/manitoba-hydro-llms.txt
  title: llms.txt for Manitoba Hydro (authored by API Evangelist)
  type: LLMsTxt
  url: llms/manitoba-hydro-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.hydro.mb.ca/
- group: company
  title: ''
  type: About
  url: https://www.hydro.mb.ca/corporate/
- group: docs
  title: ''
  type: Documentation
  url: https://www.hydro.mb.ca/corporate/operations/water-levels/hydrological-data/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hydro.mb.ca/terms-of-use/
- group: commercial
  title: Privacy statement (a section of the site terms of use)
  type: PrivacyPolicy
  url: https://www.hydro.mb.ca/terms-of-use/#privacy
- group: start
  title: ''
  type: SignUp
  url: https://account.hydro.mb.ca/Portal
- group: operate
  title: Customer support (there is no developer support channel)
  type: Support
  url: https://www.hydro.mb.ca/support/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.hydro.mb.ca/support/contact/
- group: auth
  title: ''
  type: Security
  url: https://www.hydro.mb.ca/.well-known/security.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/manitoba-hydro
- group: company
  title: ''
  type: Blog
  url: https://www.hydro.mb.ca/articles/
- group: commercial
  href: https://artifacts.apis.io/manitoba-hydro/terms/manitoba-hydro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/manitoba-hydro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/manitoba-hydro/privacy/manitoba-hydro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/manitoba-hydro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/manitoba-hydro/eligibility/manitoba-hydro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/manitoba-hydro-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/manitoba-hydro/data-license/manitoba-hydro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/manitoba-hydro-data-license.yml
created: '2026-07-27'
description: 'Manitoba Hydro is the provincial Crown corporation that generates, transmits, and distributes electricity and distributes natural gas across Manitoba, Canada — "Manitoba''s publicly owned electricity and natural gas supplier" in its own words, serving 632,117 electric customers and 300,789 natural gas customers, and trading electricity into wholesale markets across the Midwestern U.S. and Canada. It is a vertically integrated monopoly in a province with no retail competition, no independent system operator of its own, and no consumer energy data mandate: Ontario''s Green Button regulation (O. Reg. 633/21) binds Ontario distributors only, Australia''s Consumer Data Right does not reach Canada, and the Green Button Alliance states plainly that it has "no information about Green Button deployments in Manitoba." Manitoba Hydro also has no advanced metering infrastructure — its 2006-2009 smart meter pilot was not continued — so there is no interval consumption data for a consumer
  API to serve in the first place. The API posture is therefore the inverse of a mandated utility: consumer data is entirely closed, reachable only by the customer through a login at account.hydro.mb.ca, while grid and system data is genuinely open and anonymous. Manitoba Hydro runs a public ArcGIS Online organization whose current and planned power outage layers are queryable without a key over both the Esri ArcGIS REST API and OGC WFS 2.0.0, refreshed every five minutes; an on-domain ArcGIS Server REST directory at maps.hydro.mb.ca; and a live KISTERS hydrological monitoring application whose station and time-series JSON at hydro.mb.ca is served anonymously and was observed carrying same-day readings. None of it is documented as an API. There is no developer portal, no API keys, no OpenAPI, and no terms of use for data reuse — the open surface exists as a by-product of public map publishing rather than as an API program.'
examples:
- key_count: 1
  name: Manitoba Hydro Arcgis Error Response
  slug: manitoba-hydro-arcgis-error-response
- key_count: 96
  name: Manitoba Hydro Current Power Outages Layer Metadata
  slug: manitoba-hydro-current-power-outages-layer-metadata
- key_count: 9
  name: Manitoba Hydro Current Power Outages Query Response
  slug: manitoba-hydro-current-power-outages-query-response
- key_count: 1
  name: Manitoba Hydro Hydrological Parameter Index
  slug: manitoba-hydro-hydrological-parameter-index
- key_count: 96
  name: Manitoba Hydro Planned Power Outages Layer Metadata
  slug: manitoba-hydro-planned-power-outages-layer-metadata
- key_count: 9
  name: Manitoba Hydro Planned Power Outages Query Response
  slug: manitoba-hydro-planned-power-outages-query-response
image: https://www.hydro.mb.ca/apple-touch-icon.png
json_schemas:
- name: Manitoba Hydro — MH Current Power Outages (feature attributes)
  property_count: 15
  slug: manitoba-hydro-current-power-outages.schema
- name: Manitoba Hydro — MH Customer Service Centres (feature attributes)
  property_count: 16
  slug: manitoba-hydro-customer-service-centres.schema
- name: Manitoba Hydro — hydrological parameter observation file (KISTERS WISKI Web Public)
  property_count: 6
  slug: manitoba-hydro-hydrological-timeseries.schema
- name: Manitoba Hydro — MH Locate Areas (feature attributes)
  property_count: 10
  slug: manitoba-hydro-locate-areas.schema
- name: Manitoba Hydro — MH Planned Power Outages (feature attributes)
  property_count: 17
  slug: manitoba-hydro-planned-power-outages.schema
- name: Manitoba Hydro — MH Station Areas (feature attributes)
  property_count: 6
  slug: manitoba-hydro-station-areas.schema
layout: provider
modified: '2026-07-27'
name: Manitoba Hydro
nav: Providers
network: true
overview: 'Manitoba Hydro is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Canada, Utilities, Electricity, and Gas.


  Manitoba Hydro''s developer surface includes authentication, code examples, documentation, signup flow, support, engineering blog, and 21 more developer resources.'
random_paper: 38
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 13.2
      score: 26.1
      weight: 0.15
    base: 32.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.94
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 18.1
    developer_ergonomics: 44.2
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 33.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manitoba-hydro/manitoba-hydro-2026-08-07T171956.png
security:
- kind: authentication
  name: Manitoba Hydro Authentication
  slug: manitoba-hydro-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: Manitoba Hydro Domain Security
  slug: manitoba-hydro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Manitoba Hydro Vulnerability Disclosure
  slug: manitoba-hydro-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: manitoba-hydro
tags:
- Energy
- Canada
- Utilities
- Electricity
- Gas
- Hydroelectric
- Grid
- Outage Data
- Open Data
- Crown Corporation
website: https://www.hydro.mb.ca/
---
