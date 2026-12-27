---
access_model:
  confidence: high
  label: Documented APIs · Enrolment and Azure AD account required
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - developer-portal
  - terms
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Heathrow's Flights API provides up to date information on real time flights to and from Heathrow, covering destinations, arrivals, airlines, aircraft types, flight status, gates and terminals, with sc
  name: Heathrow Flights API
  slug: heathrow-flights-api
- description: Heathrow's Connections API provides up to date information on real time flight connections to and from Heathrow, returning connection information together with flight detail. The portal documents four
  name: Heathrow Flight Connections API
  slug: heathrow-connections-api
- description: 'Heathrow''s Weather API provides up to date information on weather conditions at most airports worldwide, exposing temperature, weather categories, a countries list and lookup of weather by IATA code, '
  name: Heathrow Weather API
  slug: heathrow-weather-api
artifact_total: 5
common:
- group: start
  title: ''
  type: SignUp
  url: https://mediacentre.heathrow.com/press/register
- group: other
  href: https://artifacts.apis.io/heathrow-airport/hosts/heathrow-airport-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/heathrow-airport-hosts.yml
- group: other
  href: https://artifacts.apis.io/heathrow-airport/vendors/heathrow-airport-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/heathrow-airport-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.heathrow.com/company/about-heathrow/company-information/leadership
- group: auth
  href: https://artifacts.apis.io/heathrow-airport/security/heathrow-airport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heathrow-airport-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heathrow.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.heathrow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.heathrow.com/apis
- group: commercial
  title: ''
  type: Plans
  url: https://developer.heathrow.com/products
- group: start
  title: ''
  type: Onboarding
  url: https://developer.heathrow.com/how-it-works
- group: auth
  title: ''
  type: Authentication
  url: https://developer.heathrow.com/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.heathrow.com/api-changelog
- group: operate
  title: ''
  type: Support
  url: mailto:support@heathrow.com
- group: other
  title: ''
  type: Company
  url: https://www.heathrow.com/company
- group: operate
  title: ''
  type: FlightStatus
  url: https://www.heathrow.com/arrivals
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heathrow.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heathrow.com/privacy-notice
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heathrow-airport/
- group: start
  title: How It Works - Heathrow API enrolment
  type: GettingStarted
  url: https://developer.heathrow.com/how-it-works
- group: company
  title: Heathrow Media Centre
  type: Blog
  url: https://mediacentre.heathrow.com/
- group: auth
  href: https://artifacts.apis.io/heathrow-airport/authentication/heathrow-airport-authentication.yml
  title: Authentication profile
  type: Authentication
  url: authentication/heathrow-airport-authentication.yml
- group: design
  href: https://artifacts.apis.io/heathrow-airport/conventions/heathrow-airport-conventions.yml
  title: API conventions
  type: Conventions
  url: conventions/heathrow-airport-conventions.yml
- group: design
  href: https://artifacts.apis.io/heathrow-airport/conformance/heathrow-airport-conformance.yml
  title: Standards conformance
  type: Conformance
  url: conformance/heathrow-airport-conformance.yml
- group: design
  href: https://artifacts.apis.io/heathrow-airport/lifecycle/heathrow-airport-lifecycle.yml
  title: API lifecycle
  type: Lifecycle
  url: lifecycle/heathrow-airport-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/heathrow-airport/changelog/heathrow-airport-changelog.yml
  title: Changelog capture
  type: ChangeLog
  url: changelog/heathrow-airport-changelog.yml
- group: build
  href: https://artifacts.apis.io/heathrow-airport/packages/heathrow-airport-packages.yml
  title: Client library search
  type: Packages
  url: packages/heathrow-airport-packages.yml
- group: agent
  href: https://artifacts.apis.io/heathrow-airport/well-known/heathrow-airport-well-known.yml
  title: Well-known discovery probes
  type: WellKnown
  url: well-known/heathrow-airport-well-known.yml
- group: agent
  href: https://artifacts.apis.io/heathrow-airport/llms/heathrow-airport-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/heathrow-airport-llms.txt
- group: commercial
  href: https://artifacts.apis.io/heathrow-airport/terms/heathrow-airport-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heathrow-airport-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heathrow-airport/privacy/heathrow-airport-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heathrow-airport-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heathrow-airport/eligibility/heathrow-airport-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/heathrow-airport-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/heathrow-airport/data-license/heathrow-airport-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/heathrow-airport-data-license.yml
coverage:
  checked: '2026-12-19'
  detail: API gateway at https://api.heathrow.com/ requires mutual TLS client certificates, blocking anonymous access.
  evidence:
  - status: 400
    url: https://api.heathrow.com/
  - status: 200
    url: https://developer.heathrow.com/
  reason: auth-required
  state: gated
created: '2026-07-28'
description: Heathrow Airport Limited operates London Heathrow (IATA LHR, ICAO EGLL), the United Kingdom's principal international hub and Europe's busiest airport by passenger numbers, under the ultimate ownership of FGP Topco Limited - whose largest shareholder since December 2024 is Ardian, alongside Saudi Arabia's Public Investment Fund and a residual Ferrovial holding. In the travel distribution chain Heathrow is infrastructure, not an intermediary - it sells no seats, holds no bookable inventory, issues no PNRs or e-tickets, and sits entirely outside the GDS and IATA NDC value chain, earning aeronautical charges, retail concessions, car parking and property income instead. Its API posture is unusual for an airport - Heathrow does run a real, branded, publicly reachable developer portal at developer.heathrow.com, built on Microsoft Azure API Management, which publicly describes three products in prose - Flights, Flight Connections and Weather - but publishes no OpenAPI, no endpoint
  reference, no rate limits, no pricing and no SLA to anonymous visitors. The API catalogue and Products list return empty to unauthenticated callers, sign-in is via Azure Active Directory, and the portal's own How It Works page requires a prospective developer to email support@heathrow.com and be enrolled before any access is granted. The gateway at api.heathrow.com goes further and rejects requests with "400 No required SSL certificate was sent", meaning mutual TLS with a Heathrow-issued client certificate. So - public docs, gated contracts, no exit path beyond a UK GDPR data portability request to privacy@heathrow.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-28'
name: Heathrow Airport
nav: Providers
network: true
overview: 'Heathrow Airport is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, United Kingdom, Airports, Aviation, and Airport Infrastructure.


  Heathrow Airport''s developer surface includes signup flow, documentation, authentication, changelog, support, getting-started guide, engineering blog, and 25 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 25.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.31
  coverage:
    artifact_dirs: 22
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 26.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heathrow-airport/heathrow-airport-2026-08-07T170046.png
security:
- kind: authentication
  name: Heathrow Airport Authentication
  slug: heathrow-airport-authentication
  summary_line: mutualTLS/federated-sso · 2 schemes
- kind: domain-security
  name: Heathrow Airport Domain Security
  slug: heathrow-airport-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: heathrow-airport
tags:
- Travel
- United Kingdom
- Airports
- Aviation
- Airport Infrastructure
- Flight Information
- Transportation
- Passenger Experience
website: https://www.heathrow.com/
---
