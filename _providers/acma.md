---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Australian Communications and Media Authority Agentic Access
  operation_count: 22
  slug: acma-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- description: The Do Not Call Register is operated by the ACMA under the Do Not Call Register Act 2006. Telemarketers and fax marketers must check ("wash") their contact lists against the register before calling. A
  name: Do Not Call Register Real Time Access (RTA) Washing Service
  slug: do-not-call-register-washing
- baseURL: https://api.acma.gov.au/SpectrumLicensingAPIOuterService/OuterService.svc
  baseurl_source: declared
  description: Spectrum licence access areas.
  name: ACMA Access areas API
  phrasing_intents:
  - id: showAccessAreaSearchXML
    intent: Look up an access area by code (XML)
    question: What does the Australian Capital Territory access area cover?
  - id: showAccessAreaSearchJSON
    intent: Look up an access area by code (JSON)
    question: What is the JSON record for a given access area code?
  phrasing_ops: 2
  slug: acma-access-areas-api
- baseURL: https://api.acma.gov.au/SpectrumLicensingAPIOuterService/OuterService.svc
  baseurl_source: declared
  description: The ACMA antenna register.
  name: ACMA Antennas API
  phrasing_intents:
  - id: antennaSearchXML
    intent: Search the antenna register (XML)
    question: Which antennas are licensed for a given call sign?
  - id: antennaSearchJSON
    intent: Search the antenna register (JSON)
    question: Can I get the antenna register search as JSON?
  phrasing_ops: 2
  slug: acma-antennas-api
- baseURL: https://api.acma.gov.au/SpectrumLicensingAPIOuterService/OuterService.svc
  baseurl_source: declared
  description: Licensees - the people and organisations that hold licences.
  name: ACMA Clients API
  phrasing_intents:
  - id: clientSearchXML
    intent: Search licensees by text (XML)
    question: How do I find radio licensees whose name contains a word?
  - id: clientSearchJSON
    intent: Search licensees by text (JSON)
    question: Can I get licensee search results as JSON?
  phrasing_ops: 2
  slug: acma-clients-api
- baseURL: https://api.acma.gov.au/SpectrumLicensingAPIOuterService/OuterService.svc
  baseurl_source: declared
  description: Licence types and the categories beneath them.
  name: ACMA Licence categories API
  phrasing_intents:
  - id: spectrumLicencesCategoryListXML
    intent: List licence categories as XML
    question: What licence categories exist for a given licence type?
  - id: spectrumLicencesCategoryListJSON
    intent: List licence categories as JSON
    question: Which licence categories are available for a licence type?
  - id: spectrumLicenceListXML
    intent: List licences in a category as XML
    question: Which licences are in a given category?
  - id: spectrumLicenceListJSON
    intent: List licences in a category as JSON
    question: What licences belong to a category?
  phrasing_ops: 4
  slug: acma-licence-categories-api
- baseURL: https://api.acma.gov.au/SpectrumLicensingAPIOuterService/OuterService.svc
  baseurl_source: declared
  description: Radiocommunications and 400 MHz band spectrum licence records.
  name: ACMA Licences API
  phrasing_intents:
  - id: licenceSearchXML
    intent: Search radiocommunications licences (XML)
    question: How do I search the radiocommunications licences register by licence number?
  - id: licenceSearchJSON
    intent: Search radiocommunications licences (JSON)
    question: Can I get licence search results as JSON?
  - id: spectrumLicence400MHzRegisterSearchXML
    intent: Search the 400 MHz spectrum licence register (XML)
    question: How do I look up a 400 MHz spectrum licence by licence number?
  - id: spectrumLicence400MHzRegisterSearchJSON
    intent: Search the 400 MHz spectrum licence register (JSON)
    question: Can I get the 400 MHz spectrum licence details as JSON?
  phrasing_ops: 4
  slug: acma-licences-api
- baseURL: https://api.acma.gov.au/SpectrumLicensingAPIOuterService/OuterService.svc
  baseurl_source: declared
  description: Device registrations and frequency assignments.
  name: ACMA Registrations API
  phrasing_intents:
  - id: registrationSearchXML
    intent: Search device registrations and assignments
    question: Which radio licences and device registrations have been issued in Australia?
  - id: registrationSearchJSON
    intent: Search device registrations and assignments (JSON)
    question: Can I get device registrations as JSON instead of XML?
  - id: assignmentRangeXML
    intent: Search assignments by postcode and frequency (XML)
    question: How do I find all spectrum assignments in a postcode range as XML?
  - id: assignmentRangeJSON
    intent: Search assignments by postcode and frequency (JSON)
    question: Can I get assignments in a postcode and frequency range as JSON?
  phrasing_ops: 4
  slug: acma-registrations-api
- baseURL: https://api.acma.gov.au/SpectrumLicensingAPIOuterService/OuterService.svc
  baseurl_source: declared
  description: Transmitter sites, including proximity search by latitude/longitude.
  name: ACMA Sites API
  phrasing_intents:
  - id: siteSearchXML
    intent: Search transmitter sites as XML
    question: Which radio transmitter sites are licensed for a given call sign?
  - id: siteSearchJSON
    intent: Search transmitter sites as JSON
    question: Can I get transmitter site results back as JSON?
  - id: spectrumLicenceSiteSearchByLocationXML
    intent: Find sites near a latitude and longitude (XML)
    question: Which transmitter sites are closest to a given latitude and longitude?
  - id: spectrumLicenceSiteSearchByLocationJSON
    intent: Find sites near a latitude and longitude (JSON)
    question: Can I get the sites closest to a GPS coordinate as JSON?
  phrasing_ops: 4
  slug: acma-sites-api
arazzos:
- description: Resolve an Australian organisation to its ACMA client number, list every radiocommunications licence it holds, pull the registered devices on a licence and resolve the transmitter site those devices s
  name: ACMA — organisation spectrum footprint
  slug: acma-organisation-spectrum-footprint
- description: From a latitude/longitude, find the nearest licensed transmitter sites, pull the frequency assignments in a band and postcode range around them, and attribute an assignment back to its licensee.
  name: ACMA — spectrum survey by location
  slug: acma-spectrum-survey-by-location
artifact_total: 47
collections:
- collection_type: open
  name: ACMA Spectrum Licensing API
  slug: open-acma-spectrum-licensing
common:
- group: commercial
  href: https://artifacts.apis.io/acma/finops/acma-finops.yml
  title: ''
  type: FinOps
  url: finops/acma-finops.yml
- group: design
  href: https://artifacts.apis.io/acma/rules/acma-rules.yml
  title: ''
  type: Spectral
  url: rules/acma-rules.yml
- group: design
  href: https://artifacts.apis.io/acma/json-ld/acma-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acma-context.jsonld
- group: design
  href: https://artifacts.apis.io/acma/vocabulary/acma-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acma-vocabulary.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.acma.gov.au/radiocomms-licence-data
- group: other
  href: https://artifacts.apis.io/acma/hosts/acma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acma-hosts.yml
- group: other
  href: https://artifacts.apis.io/acma/vendors/acma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acma-vendors.yml
- group: other
  href: https://artifacts.apis.io/acma/capabilities/acma-capability-edges.yml
  title: ACMA Business Capability Map
  type: CapabilityMap
  url: capabilities/acma-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/acma/overlays/acma-spectrum-licensing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/acma-spectrum-licensing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/acma/mcp/acma-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/acma-mcp.yml
- group: agent
  href: https://artifacts.apis.io/acma/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.acma.gov.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.acma.gov.au/
- group: start
  title: ''
  type: Portal
  url: https://developer.acma.gov.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.acma.gov.au/radiocomms-licence-data
- group: docs
  title: ''
  type: APIReference
  url: https://www.acma.gov.au/sites/default/files/2019-11/Spectrum%20licensing%20API.docx
- group: start
  title: ''
  type: GettingStarted
  url: https://www.acma.gov.au/register-radiocommunication-licences-rrl
- group: operate
  title: ''
  type: Support
  url: https://www.acma.gov.au/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.donotcall.gov.au/industry/subscription-overview
- group: start
  title: ''
  type: SignUp
  url: https://www.donotcall.gov.au/industry/create-account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acma.gov.au/radiocomms-licence-data#terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acma.gov.au/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.acma.gov.au/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/acma/security/acma-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/acma-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/acma/security/acma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acma-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/acma/authentication/acma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acma-authentication.yml
- group: design
  href: https://artifacts.apis.io/acma/conventions/acma-conventions.yml
  title: ''
  type: Conventions
  url: conventions/acma-conventions.yml
- group: design
  href: https://artifacts.apis.io/acma/conformance/acma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acma-conformance.yml
- group: design
  href: https://artifacts.apis.io/acma/lifecycle/acma-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acma-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/acma/rate-limits/acma-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acma-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acma/plans/acma-plans.yml
  title: ''
  type: Plans
  url: plans/acma-plans.yml
- group: company
  title: ''
  type: Website
  url: https://www.donotcall.gov.au/
- group: company
  title: ''
  type: Website
  url: https://www.thenumberingsystem.com.au/
- group: company
  title: ''
  type: Website
  url: https://myswitch.digitalready.gov.au/
- group: docs
  title: ''
  type: Documentation
  url: https://data.gov.au/data/organization/australiancommunicationsandmediaauthority
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/australian-communications-and-media-authority
coverage:
  checked: '2026-12-07'
  detail: All attempted OpenAPI spec URLs on api.acma.gov.au returned 404 and the developer portal at developer.acma.gov.au was unavailable (502), so no spec could be retrieved.
  evidence:
  - status: 404
    url: https://api.acma.gov.au/openapi.json
  - status: 502
    url: https://developer.acma.gov.au/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-25'
description: 'The Australian Communications and Media Authority (ACMA) is the Commonwealth regulator for telecommunications, radiocommunications, broadcasting and online content in Australia. It issues carrier licences and apparatus and spectrum licences, maintains the Register of Radiocommunications Licences, administers the Australian telephone numbering plan through the Numbering System, operates the Do Not Call Register, and polices the Telecommunications Consumer Protections and scam-call rules that bind Telstra, Optus, TPG and every other Australian carrier. Its API posture is that of a regulator: two real programmatic surfaces, both attached to a statutory register rather than to a platform. The ACMA Spectrum Licensing API is fully public and anonymous — a WCF service at api.acma.gov.au exposing 22 REST operations (XML and JSON projections of eleven web methods) plus a SOAP endpoint and a live WSDL, letting anyone query licences, licensees, transmitter sites, device registrations,
  antennas, access areas and the 400 MHz band register, capped at 2,000 records per query. The Do Not Call Register''s Real Time Access washing service is a live, publicly-retrievable ColdFusion SOAP WSDL whose three operations require a paid industry subscription, alongside an SFTP automated washing channel at sftp.donotcall.gov.au. ACMA also runs an Azure API Management developer portal at developer.acma.gov.au that is entirely behind a sign-in wall. Public register and licence bulk data is published as daily file downloads and on data.gov.au rather than as a queryable API. ACMA is a regulator, not an operator, so it sits outside the CAMARA and GSMA Open Gateway commitment layer entirely; no CAMARA reference was found anywhere in its public surface.'
examples:
- key_count: 1
  name: Australian Communications and Media Authority 400Mhz Register Search
  slug: acma-400mhz-register-search
- key_count: 1
  name: Australian Communications and Media Authority Access Area
  slug: acma-access-area
- key_count: 1
  name: Australian Communications and Media Authority Antenna Search
  slug: acma-antenna-search
- key_count: 1
  name: Australian Communications and Media Authority Assignment Range
  slug: acma-assignment-range
- key_count: 1
  name: Australian Communications and Media Authority Category List
  slug: acma-category-list
- key_count: 1
  name: Australian Communications and Media Authority Client Search
  slug: acma-client-search
- key_count: 1
  name: Australian Communications and Media Authority Licence List
  slug: acma-licence-list
- key_count: 1
  name: Australian Communications and Media Authority Licence Search
  slug: acma-licence-search
- key_count: 1
  name: Australian Communications and Media Authority Registration Search
  slug: acma-registration-search
- key_count: 1
  name: Australian Communications and Media Authority Site By Location
  slug: acma-site-by-location
- key_count: 1
  name: Australian Communications and Media Authority Site Search
  slug: acma-site-search
finops:
- has_sources: true
  method: derived
  name: Australian Communications and Media Authority Finops
  primary_unit: wash credits
  service_category: ''
  slug: acma-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccessAreaResponse
  property_count: 1
  slug: acma-access-area-response
- name: AntennaSearchResponse
  property_count: 1
  slug: acma-antenna-search-response
- name: AssignmentRangeResponse
  property_count: 1
  slug: acma-assignment-range-response
- name: CategoryListResponse
  property_count: 1
  slug: acma-category-list-response
- name: ClientSearchResponse
  property_count: 1
  slug: acma-client-search-response
- name: FourHundredMHzSearchResponse
  property_count: 1
  slug: acma-four-hundred-mhz-search-response
- name: LicenceListResponse
  property_count: 1
  slug: acma-licence-list-response
- name: LicenceSearchResponse
  property_count: 1
  slug: acma-licence-search-response
- name: RegistrationSearchResponse
  property_count: 1
  slug: acma-registration-search-response
- name: SiteByLocationResponse
  property_count: 1
  slug: acma-site-by-location-response
- name: SiteSearchResponse
  property_count: 1
  slug: acma-site-search-response
jsonld:
- class_count: 19
  name: Acma Context
  property_count: 96
  slug: acma-context
layout: provider
modified: '2026-07-25'
name: Australian Communications and Media Authority
nav: Providers
network: true
overview: 'Australian Communications and Media Authority publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including ACMA Access areas API, ACMA Antennas API, ACMA Clients API, and 5 more. Tagged areas include Telecommunications, Australia, Regulator, Spectrum, and Broadcasting.


  The Australian Communications and Media Authority catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Australian Communications and Media Authority''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Australian Communications and Media Authority Plans
  plan_count: 8
  slug: acma-plans
- name: Australian Communications and Media Authority Price Estimates
  plan_count: 0
  slug: acma-price-estimates
random_paper: 2
rate_limits:
- limit_count: 6
  name: Australian Communications and Media Authority Rate Limits
  slug: acma-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Australian Communications and Media Authority API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: acma-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 13.3
      score: 27.2
      weight: 0.15
    base: 52.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.22
  coverage:
    artifact_dirs: 39
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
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
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/acma/acma-2026-08-17T082235.png
security:
- kind: authentication
  name: Australian Communications and Media Authority Authentication
  slug: acma-authentication
  summary_line: none/soap-body-credentials/ssh-key/session · 5 schemes
- kind: domain-security
  name: Australian Communications and Media Authority Domain Security
  slug: acma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Australian Communications and Media Authority Vulnerability Disclosure
  slug: acma-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 4
skills:
- name: browse-the-spectrum-licence-register-by-category
  slug: acma-browse-the-spectrum-licence-register
  url: https://artifacts.apis.io/acma/skills/acma-browse-the-spectrum-licence-register.md
- name: find-every-radiocommunications-licence-held-by-an-organisation
  slug: acma-find-licences-for-an-organisation
  url: https://artifacts.apis.io/acma/skills/acma-find-licences-for-an-organisation.md
- name: survey-licensed-spectrum-near-a-location
  slug: acma-survey-spectrum-near-a-location
  url: https://artifacts.apis.io/acma/skills/acma-survey-spectrum-near-a-location.md
- name: wash-a-contact-list-against-the-do-not-call-register
  slug: acma-wash-numbers-do-not-call-register
  url: https://artifacts.apis.io/acma/skills/acma-wash-numbers-do-not-call-register.md
slug: acma
tags:
- Telecommunications
- Australia
- Regulator
- Spectrum
- Broadcasting
- Numbering
- Do Not Call Register
- Radio Communications
- Licensing
- Open Data
- Government
- SOAP
website: https://www.acma.gov.au/
---
