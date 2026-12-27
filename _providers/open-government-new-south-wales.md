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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open Government, New South Wales Agentic Access
  operation_count: 35
  slug: open-government-new-south-wales-agentic-access
  summary_line: 35 operations
api_count: 6
apis:
- description: API.NSW (api.nsw.gov.au) is the New South Wales Government's API portal, originally developed by the NSW Department of Finance, Services and Innovation and now operated under the Department of Custome
  name: Open Government, New South Wales
  slug: open-government-new-south-wales
- baseURL: https://api.onegov.nsw.gov.au
  baseurl_source: declared
  description: The Browse API from Open Government, New South Wales — 5 operation(s) for browse.
  name: Open Government, New South Wales Browse API
  phrasing_intents:
  - id: getHbccheckregisterV1Browse
    intent: Search the home building compensation register
    question: How do I search the home building compensation register by name?
  - id: getPharmacyregisterV1Browse
    intent: Search the pharmacy register
    question: How do I find a pharmacy by name or address?
  - id: getPropertyregisterV1Browse
    intent: Search the property register
    question: How do I search the property register for a business?
  - id: getSecurityregisterV1Browse
    intent: Search the security register
    question: How do I search the security register for a business?
  - id: getTradesregisterV1Browse
    intent: Search the trades register
    question: How do I search the trades register for a trades business?
  phrasing_ops: 5
  slug: open-government-new-south-wales-browse-api
- baseURL: https://api.onegov.nsw.gov.au
  baseurl_source: declared
  description: The Details API from Open Government, New South Wales — 5 operation(s) for details.
  name: Open Government, New South Wales Details API
  phrasing_intents:
  - id: getHbccheckregisterV1Details
    intent: Get home building insurance certificate details
    question: What insurance certificate number and principal contractor does a home building licence have?
  - id: getPharmacyregisterV1Details
    intent: Get pharmacy licence details
    question: What are the details of a pharmacy licence on the public register?
  - id: getPropertyregisterV1Details
    intent: Get property licence details
    question: What are the details of a property licence on the public register?
  - id: getSecurityregisterV1Details
    intent: Get security licence details
    question: What are the details of a security licence on the public register?
  - id: getTradesregisterV1Details
    intent: Get trades licence details
    question: What are the details of a trades licence on the public register?
  phrasing_ops: 5
  slug: open-government-new-south-wales-details-api
- baseURL: https://api.onegov.nsw.gov.au
  baseurl_source: declared
  description: The FuelCheckRefData API from Open Government, New South Wales — 2 operation(s) for fuelcheckrefdata.
  name: Open Government, New South Wales Fuel Check Ref Data API
  phrasing_intents:
  - id: getFuelCheckRefDataV1FuelLovs
    intent: Get NSW fuel reference data (v1)
    question: Where do I get the reference lists for the NSW Fuel Check service?
  - id: getFuelCheckRefDataV2FuelLovs
    intent: Get fuel reference data for NSW and Tasmania (v2)
    question: Can I get fuel reference data for both NSW and Tasmania?
  phrasing_ops: 2
  slug: open-government-new-south-wales-fuelcheckrefdata-api
- baseURL: https://api.onegov.nsw.gov.au
  baseurl_source: declared
  description: The FuelPriceCheck API from Open Government, New South Wales — 10 operation(s) for fuelpricecheck.
  name: Open Government, New South Wales Fuel Price Check API
  phrasing_intents:
  - id: postFuelPriceCheckV1FuelPricesLocation
    intent: Get fuel prices for a suburb or postcode (v1)
    question: What's the cheapest fuel price in a suburb for a brand?
  - id: postFuelPriceCheckV2FuelPricesLocation
    intent: Get fuel prices for a suburb or postcode (v2)
    question: Can the v2 fuel price lookup return prices for Tasmania as well as NSW?
  - id: postFuelPriceCheckV1FuelPricesNearby
    intent: Get fuel prices within a radius (v1)
    question: What's the cheapest fuel price within a radius of my location?
  - id: postFuelPriceCheckV2FuelPricesNearby
    intent: Get fuel prices within a radius (v2)
    question: Can the v2 nearby fuel price lookup return prices for Tasmania?
  - id: getFuelPriceCheckV1FuelPrices
    intent: Get all current fuel prices
    question: What is the current fuel price at every service station in NSW?
  - id: getFuelPriceCheckV2FuelPrices
    intent: Get all current fuel prices (v2)
    question: Can the v2 all-current-fuel-prices endpoint return prices for Tasmania?
  - id: getFuelPriceCheckV1FuelPricesNew
    intent: Get new fuel prices since the last request (v1)
    question: How do I get only the fuel prices submitted since my last v1 fuel price request?
  - id: getFuelPriceCheckV2FuelPricesNew
    intent: Get new fuel prices since the last request (v2)
    question: Can the v2 new-prices endpoint return prices for Tasmania?
  phrasing_ops: 10
  slug: open-government-new-south-wales-fuelpricecheck-api
- baseURL: https://api.onegov.nsw.gov.au
  baseurl_source: declared
  description: The Pharmacyregister API from Open Government, New South Wales — 2 operation(s) for pharmacyregister.
  name: Open Government, New South Wales Pharmacyregister API
  phrasing_intents:
  - id: postPharmacyregisterV1LicenceSearchQuery
    intent: Search pharmacy licences
    question: How do I find registered pharmacy licences matching certain criteria?
  - id: getPharmacyregisterV1LicenceSearchDetailsPharmacyByLicenceId
    intent: Get a pharmacy licence
    question: What details are on a specific pharmacy licence?
  phrasing_ops: 2
  slug: open-government-new-south-wales-pharmacyregister-api
- baseURL: https://api.onegov.nsw.gov.au
  baseurl_source: declared
  description: The Security API from Open Government, New South Wales — 1 operation(s) for security.
  name: Open Government, New South Wales Security API
  phrasing_intents:
  - id: OauthClientCredentialAccesstokenGet
    intent: Get an access token with client credentials
    question: How do I get an access token using only my client credentials?
  phrasing_ops: 1
  slug: open-government-new-south-wales-security-api
- baseURL: https://api.onegov.nsw.gov.au
  baseurl_source: declared
  description: The Verify API from Open Government, New South Wales — 5 operation(s) for verify.
  name: Open Government, New South Wales Verify API
  phrasing_intents:
  - id: getHbccheckregisterV1Verify
    intent: Verify a home building licence
    question: Can I check a home building contractor's licence number?
  - id: getPharmacyregisterV1Verify
    intent: Verify a pharmacy licence
    question: Is a particular pharmacy licence still valid?
  - id: getPropertyregisterV1Verify
    intent: Verify a property licence
    question: Can I confirm a property licence number?
  - id: getSecurityregisterV1Verify
    intent: Verify a security licence
    question: Is a security licence number valid?
  - id: getTradesregisterV1Verify
    intent: Verify a trades licence
    question: Can I confirm a trades licence number?
  phrasing_ops: 5
  slug: open-government-new-south-wales-verify-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/open-government-new-south-wales/capabilities/open-government-new-south-wales-capability-edges.yml
  title: Open Government, New South Wales Business Capability Map
  type: CapabilityMap
  url: capabilities/open-government-new-south-wales-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/open-government-new-south-wales/agentic-access/open-government-new-south-wales-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-government-new-south-wales-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/open-government-new-south-wales/rate-limits/open-government-new-south-wales-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-government-new-south-wales-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-government-new-south-wales/plans/open-government-new-south-wales-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-government-new-south-wales-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/open-government-new-south-wales/rules/open-government-new-south-wales-rules.yml
  title: ''
  type: Spectral
  url: rules/open-government-new-south-wales-rules.yml
- group: design
  href: https://artifacts.apis.io/open-government-new-south-wales/vocabulary/open-government-new-south-wales-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/open-government-new-south-wales-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/open-government-new-south-wales/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/open-government-new-south-wales/data-model/open-government-new-south-wales-data-model.yml
  title: ''
  type: DataModel
  url: data-model/open-government-new-south-wales-data-model.yml
- group: operate
  href: https://artifacts.apis.io/open-government-new-south-wales/changelog/open-government-new-south-wales-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/open-government-new-south-wales-changelog.yml
- group: design
  href: https://artifacts.apis.io/open-government-new-south-wales/conventions/open-government-new-south-wales-conventions.yml
  title: ''
  type: Conventions
  url: conventions/open-government-new-south-wales-conventions.yml
- group: start
  href: https://artifacts.apis.io/open-government-new-south-wales/sandbox/open-government-new-south-wales-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/open-government-new-south-wales-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/open-government-new-south-wales/security/open-government-new-south-wales-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/open-government-new-south-wales-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/open-government-new-south-wales/authentication/open-government-new-south-wales-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-government-new-south-wales-authentication.yml
- group: design
  href: https://artifacts.apis.io/open-government-new-south-wales/lifecycle/open-government-new-south-wales-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/open-government-new-south-wales-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/open-government-new-south-wales/errors/open-government-new-south-wales-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/open-government-new-south-wales-problem-types.yml
- group: design
  href: https://artifacts.apis.io/open-government-new-south-wales/conformance/open-government-new-south-wales-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-government-new-south-wales-conformance.yml
- group: other
  href: https://artifacts.apis.io/open-government-new-south-wales/overlays/open-government-new-south-wales-fuel-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/open-government-new-south-wales-fuel-overlay.yaml
- group: other
  href: https://artifacts.apis.io/open-government-new-south-wales/hosts/open-government-new-south-wales-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-government-new-south-wales-hosts.yml
- group: other
  href: https://artifacts.apis.io/open-government-new-south-wales/vendors/open-government-new-south-wales-vendors.yml
  title: ''
  type: Vendors
  url: vendors/open-government-new-south-wales-vendors.yml
- group: auth
  href: https://artifacts.apis.io/open-government-new-south-wales/security/open-government-new-south-wales-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/open-government-new-south-wales-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/open-government-new-south-wales/security/open-government-new-south-wales-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-government-new-south-wales-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.nsw.gov.au/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.nsw.gov.au/
- group: operate
  title: ''
  type: Support
  url: https://api.nsw.gov.au/Support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.nsw.gov.au/Home/Terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.nsw.gov.au/Home/Privacy
- group: start
  title: ''
  type: SignUp
  url: https://api.nsw.gov.au/Account/Register
- group: start
  title: ''
  type: Login
  url: https://api.nsw.gov.au/Account/Login
- group: company
  title: ''
  type: About
  url: https://api.nsw.gov.au/Home/About
- group: other
  title: ''
  type: OpenData
  url: https://data.nsw.gov.au/
- group: commercial
  href: https://artifacts.apis.io/open-government-new-south-wales/terms/open-government-new-south-wales-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/open-government-new-south-wales-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/open-government-new-south-wales/privacy/open-government-new-south-wales-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/open-government-new-south-wales-privacy-policy.yml
created: '2026-05-28'
description: API.NSW (api.nsw.gov.au) is the New South Wales Government's API portal, originally developed by the NSW Department of Finance, Services and Innovation and now operated under the Department of Customer Service. It gives developers, researchers and other parties a catalogue of government APIs - such as the Fuel API with live prices for 2,500+ NSW fuel stations, the Security licence API and the Register of Pharmacies - with free sign-up for API access, alongside the related open data portal data.nsw.gov.au.
finops:
- has_sources: true
  method: derived
  name: Open Government, New South Wales Finops
  primary_unit: ''
  service_category: ''
  slug: open-government-new-south-wales-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-government-new-south-wales.png
layout: provider
modified: '2026-10-21'
name: Open Government, New South Wales
nav: Providers
network: true
overview: 'Open Government, New South Wales publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Browse API, Details API, Fuel Check Ref Data API, and 5 more. Tagged areas include Government, Public APIs, Open Data, Australia, and New South Wales.


  The Open Government, New South Wales catalog on APIs.io includes 1 Spectral governance ruleset.


  Open Government, New South Wales'' developer surface includes changelog, sandbox, authentication, support, signup flow, and 28 more developer resources.'
plans:
- name: Open Government, New South Wales Plans Pricing
  plan_count: 2
  slug: open-government-new-south-wales-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Open Government, New South Wales Rate Limits
  slug: open-government-new-south-wales-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Open Government, New South Wales API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: open-government-new-south-wales-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.75
  coverage:
    artifact_dirs: 35
    catalog_earned: 65.8
    catalog_earned_first_party: 20.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 49.4
    developer_ergonomics: 62.2
    discoverability: 71.4
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/open-government-new-south-wales/open-government-new-south-wales-2026-06-20T190811.png
security:
- kind: authentication
  name: Open Government, New South Wales Authentication
  slug: open-government-new-south-wales-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Open Government, New South Wales Domain Security
  slug: open-government-new-south-wales-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Open Government, New South Wales Vulnerability Disclosure
  slug: open-government-new-south-wales-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: fuel-price-lookup
  slug: open-government-new-south-wales-fuel-price-lookup
  url: https://artifacts.apis.io/open-government-new-south-wales/skills/open-government-new-south-wales-fuel-price-lookup.md
slug: open-government-new-south-wales
tags:
- Government
- Public APIs
- Open Data
- Australia
- New South Wales
- Public Sector
- Fuel Prices
website: https://api.nsw.gov.au/
---
