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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: getapi-nl Agentic Access
  operation_count: 30
  slug: getapi-nl-agentic-access
  summary_line: 30 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The BAG – Addresses and Buildings Register API from getapi-nl — 3 operation(s) for bag – addresses and buildings register.
  name: getapi-nl BAG – Addresses and Buildings Register API
  phrasing_intents:
  - id: kadaster.bag.address
    intent: Look up a Dutch address by postcode and house number
    question: What is the BAG ID, build year and GPS coordinates of a Dutch address?
  - id: kadaster.bag.address-suggest
    intent: Suggest Dutch addresses for autocomplete
    question: Can I get address suggestions as a user types a postcode and house number?
  - id: kadaster.bag.id
    intent: Look up a BAG address by nummeraanduiding ID
    question: Can I fetch a full address record from its BAG nummeraanduiding ID?
  phrasing_ops: 3
  slug: getapi-nl-bag-addresses-and-buildings-register-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The CBS - SBI Codes API from getapi-nl — 3 operation(s) for cbs - sbi codes.
  name: getapi-nl CBS - SBI Codes API
  phrasing_intents:
  - id: cbs.sbi
    intent: List all SBI codes
    question: What are all the SBI codes in the CBS standard?
  - id: cbs.sbi.search
    intent: Search SBI codes by text
    question: How do I find the SBI code for a business activity by typing its name?
  - id: cbs.sbi.detail
    intent: Look up one SBI code
    question: What does a particular SBI code mean and what is its full classification path?
  phrasing_ops: 3
  slug: getapi-nl-cbs-sbi-codes-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The DNS Lookup API from getapi-nl — 2 operation(s) for dns lookup.
  name: getapi-nl DNS Lookup API
  phrasing_intents:
  - id: lookup.dns.nameservers
    intent: Look up a domain's nameservers
    question: Which nameservers are authoritative for a domain?
  - id: lookup.dns.records
    intent: Look up DNS records for a domain
    question: What A, AAAA or MX records does a domain have?
  phrasing_ops: 2
  slug: getapi-nl-dns-lookup-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The DNSBL / Spam Blacklist API from getapi-nl — 1 operation(s) for dnsbl / spam blacklist.
  name: getapi-nl DNSBL / Spam Blacklist API
  phrasing_intents:
  - id: validation.dnsbl
    intent: Check an IP against spam blacklists
    question: Is this IP address on any spam blacklists?
  phrasing_ops: 1
  slug: getapi-nl-dnsbl-spam-blacklist-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The DSO - Environmental information API from getapi-nl — 2 operation(s) for dso - environmental information.
  name: getapi-nl DSO - Environmental information API
  phrasing_intents:
  - id: dso.documents
    intent: Search environmental documents for a location
    question: Which environmental plans and documents apply to a given postcode?
  - id: dso.plans
    intent: Search spatial plans for a location
    question: What zoning plans affect a given postcode?
  phrasing_ops: 2
  slug: getapi-nl-dso-environmental-information-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The Email Validation API from getapi-nl — 3 operation(s) for email validation.
  name: getapi-nl Email Validation API
  phrasing_intents:
  - id: validation.email
    intent: Check an email address is valid
    question: Is this email address valid according to the RFC standard?
  - id: validation.email.batch
    intent: Validate up to 25 email addresses at once
    question: Can I check a batch of email addresses for validity in one request?
  - id: validation.email.disposable
    intent: Check if an email is from a disposable domain
    question: Is this email address from a throwaway service like Mailinator?
  phrasing_ops: 3
  slug: getapi-nl-email-validation-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The Geolocation services API from getapi-nl — 1 operation(s) for geolocation services.
  name: getapi-nl Geolocation services API
  phrasing_intents:
  - id: lookup.postcode
    intent: Look up a Dutch postcode
    question: What is the address for a Dutch postcode?
  phrasing_ops: 1
  slug: getapi-nl-geolocation-services-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The IBAN / BIC Validation API from getapi-nl — 1 operation(s) for iban / bic validation.
  name: getapi-nl IBAN / BIC Validation API
  phrasing_intents:
  - id: validation.iban
    intent: Validate an IBAN and BIC
    question: Is this IBAN valid for a country in the 70+ supported?
  phrasing_ops: 1
  slug: getapi-nl-iban-bic-validation-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The IP Location Lookup API from getapi-nl — 1 operation(s) for ip location lookup.
  name: getapi-nl IP Location Lookup API
  phrasing_intents:
  - id: lookup.ip
    intent: Look up an IP address's ISP and location
    question: Which ISP and country hosts a given IP address?
  phrasing_ops: 1
  slug: getapi-nl-ip-location-lookup-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The NDW - Charging points API from getapi-nl — 2 operation(s) for ndw - charging points.
  name: getapi-nl NDW - Charging points API
  phrasing_intents:
  - id: ndw.laadpunten
    intent: List public EV charging points in the Netherlands
    question: Which public EV charging points are available in the Netherlands?
  - id: ndw.laadpunten.detail
    intent: Get a charging point by external ID
    question: What are the full details of one charging point?
  phrasing_ops: 2
  slug: getapi-nl-ndw-charging-points-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The NDW - Emission zones API from getapi-nl — 2 operation(s) for ndw - emission zones.
  name: getapi-nl NDW - Emission zones API
  phrasing_intents:
  - id: ndw.emissiezones
    intent: List emission zones in the Netherlands
    question: Which low-emission and zero-emission zones exist in the Netherlands?
  - id: ndw.emissiezones.detail
    intent: Get an emission zone's details and geometry
    question: What vehicle restrictions apply inside a specific emission zone?
  phrasing_ops: 2
  slug: getapi-nl-ndw-emission-zones-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The NDW - Truckparking API from getapi-nl — 2 operation(s) for ndw - truckparking.
  name: getapi-nl NDW - Truckparking API
  phrasing_intents:
  - id: ndw.truckparking
    intent: List truck parking spots with occupancy
    question: How many truck parking spots are available in the Netherlands right now?
  - id: ndw.truckparking.detail
    intent: Get a truck parking spot's details
    question: What are the details of one truck parking location?
  phrasing_ops: 2
  slug: getapi-nl-ndw-truckparking-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The Property data API from getapi-nl — 3 operation(s) for property data.
  name: getapi-nl Property data API
  phrasing_intents:
  - id: property.pandgegevens
    intent: Get full property data for a Dutch address
    question: What is the energy label, WOZ value and spatial planning data for a Dutch house?
  - id: property.pandgegevens-lite
    intent: Get lightweight property data for a Dutch address
    question: Can I get a fast, cheaper property summary with just energy labels and building details?
  - id: property.woz-waarde
    intent: Get a property's WOZ value and cadastral parcel
    question: What is the Dutch government property assessment value for a house?
  phrasing_ops: 3
  slug: getapi-nl-property-data-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The RDW API from getapi-nl — 1 operation(s) for rdw.
  name: getapi-nl RDW API
  phrasing_intents:
  - id: rdw.vehicle
    intent: Look up a Dutch vehicle by license plate
    question: How do I get the RDW registration data for a Dutch license plate?
  phrasing_ops: 1
  slug: getapi-nl-rdw-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The RVO API from getapi-nl — 1 operation(s) for rvo.
  name: getapi-nl RVO API
  phrasing_intents:
  - id: property.energy-label
    intent: Look up an energy label for a Dutch address
    question: What energy label does a Dutch house have?
  phrasing_ops: 1
  slug: getapi-nl-rvo-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The Site Scraping API from getapi-nl — 1 operation(s) for site scraping.
  name: getapi-nl Site Scraping API
  phrasing_intents:
  - id: scraping.email
    intent: Extract email addresses from a webpage
    question: Can I pull email addresses out of a website's HTML?
  phrasing_ops: 1
  slug: getapi-nl-site-scraping-api
- baseURL: https://api.getapi.nl
  baseurl_source: declared
  description: The VAT Validation API from getapi-nl — 1 operation(s) for vat validation.
  name: getapi-nl VAT Validation API
  phrasing_intents:
  - id: validation.vat
    intent: Validate an EU VAT number
    question: Is this VAT number valid in the EU?
  phrasing_ops: 1
  slug: getapi-nl-vat-validation-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/getapi-nl/capabilities/getapi-nl-capability-edges.yml
  title: getapi-nl Business Capability Map
  type: CapabilityMap
  url: capabilities/getapi-nl-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getapi-nl/agentic-access/getapi-nl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getapi-nl-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getapi-nl/plans/getapi-nl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getapi-nl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getapi-nl/rules/getapi-nl-rules.yml
  title: ''
  type: Spectral
  url: rules/getapi-nl-rules.yml
- group: design
  href: https://artifacts.apis.io/getapi-nl/vocabulary/getapi-nl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getapi-nl-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/getapi-nl/security/getapi-nl-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/getapi-nl-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/getapi-nl/errors/getapi-nl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getapi-nl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getapi-nl/conformance/getapi-nl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getapi-nl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getapi-nl/llms/getapi-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getapi-nl-llms.txt
- group: auth
  href: https://artifacts.apis.io/getapi-nl/well-known/getapi-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getapi-nl-security.txt
- group: auth
  href: https://artifacts.apis.io/getapi-nl/well-known/getapi-nl-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getapi-nl-api-security.txt
- group: agent
  href: https://artifacts.apis.io/getapi-nl/well-known/getapi-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getapi-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/getapi-nl/hosts/getapi-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getapi-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/getapi-nl/vendors/getapi-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getapi-nl-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://getapi.nl/playground/postcode
- group: operate
  title: ''
  type: Roadmap
  url: https://getapi.nl/roadmap
- group: start
  title: ''
  type: Login
  url: https://getapi.nl/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getapinl
- group: auth
  href: https://artifacts.apis.io/getapi-nl/authentication/getapi-nl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getapi-nl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getapi-nl/security/getapi-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getapi-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getapi-nl/security/getapi-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getapi-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getapi.nl/
- group: docs
  title: ''
  type: Documentation
  url: https://getapi.nl/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://getapi.nl/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://getapi.nl/apis
created: '2026-10-30'
description: GetApi is a Dutch platform that offers a collection of powerful APIs for web scraping, email validation, geolocation and more. Users can discover, test and integrate these APIs through a unified interface, with a free tier to start quickly. The service focuses on providing reliable data extraction and validation tools for developers and businesses across various use cases.
layout: provider
modified: '2026-10-30'
name: getapi-nl
nav: Providers
network: true
overview: 'getapi-nl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including BAG – Addresses and Buildings Register API, CBS - SBI Codes API, DNS Lookup API, and 14 more. Tagged areas include Company, Dutch, Web Scraping, and Data Validation.


  The getapi-nl catalog on APIs.io includes 1 Spectral governance ruleset.


  getapi-nl''s developer surface includes sandbox, authentication, documentation, pricing, API reference, and 20 more developer resources.'
plans:
- name: getapi-nl Plans Pricing
  plan_count: 5
  slug: getapi-nl-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: getapi-nl API Rules
  rule_count: 15
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 0
  slug: getapi-nl-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.46
  coverage:
    artifact_dirs: 21
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 19.7
    contract_quality: 60.7
    developer_ergonomics: 34.9
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getapi-nl/getapi-nl-2026-11-03T132641.png
security:
- kind: authentication
  name: getapi-nl Authentication
  slug: getapi-nl-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: getapi-nl Domain Security
  slug: getapi-nl-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: getapi-nl Vulnerability Disclosure
  slug: getapi-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getapi-nl
tags:
- Company
- Dutch
- Web Scraping
- Data Validation
website: https://getapi.nl/
---
