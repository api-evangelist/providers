---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: British Airways' IATA New Distribution Capability API - a direct link into BA's host reservation system for flight shopping, ordering, ticketing and post-booking servicing, operated jointly across IAG
  name: British Airways NDC API
  slug: british-airways-ndc-api
artifact_total: 6
asyncapis:
- description: ''
  name: British Airways Ndc Notifications
  slug: british-airways-ndc-notifications
common:
- group: auth
  href: https://artifacts.apis.io/british-airways/security/british-airways-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/british-airways-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/british-airways/security/british-airways-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/british-airways-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/british_airways_vdp
- group: auth
  href: https://artifacts.apis.io/british-airways/authentication/british-airways-authentication.yml
  title: ''
  type: Authentication
  url: authentication/british-airways-authentication.yml
- group: auth
  href: https://artifacts.apis.io/british-airways/scopes/british-airways-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/british-airways-scopes.yml
- group: agent
  href: https://artifacts.apis.io/british-airways/well-known/british-airways-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/british-airways-well-known.yml
- group: design
  href: https://artifacts.apis.io/british-airways/conformance/british-airways-conformance.yml
  title: ''
  type: Conformance
  url: conformance/british-airways-conformance.yml
- group: design
  href: https://artifacts.apis.io/british-airways/lifecycle/british-airways-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/british-airways-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/british-airways/conventions/british-airways-conventions.yml
  title: ''
  type: Conventions
  url: conventions/british-airways-conventions.yml
- group: design
  href: https://artifacts.apis.io/british-airways/asyncapi/british-airways-ndc-notifications.yml
  title: ''
  type: Webhooks
  url: asyncapi/british-airways-ndc-notifications.yml
- group: start
  href: https://artifacts.apis.io/british-airways/sandbox/british-airways-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/british-airways-sandbox.yml
- group: build
  href: https://artifacts.apis.io/british-airways/packages/british-airways-packages.yml
  title: ''
  type: Packages
  url: packages/british-airways-packages.yml
- group: agent
  href: https://artifacts.apis.io/british-airways/llms/british-airways-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/british-airways-llms.txt
- group: operate
  title: ''
  type: Roadmap
  url: https://ndc.ba.com/developer/ndc-product-api-roadmap
- group: company
  title: ''
  type: Website
  url: https://www.britishairways.com/
- group: start
  title: ''
  type: Portal
  url: https://ndc.ba.com/
- group: start
  title: ''
  type: PartnerPortal
  url: https://www.britishairways.com/travel-partner-connect/en/kr/policies/booking-and-ticketing/distribution-technology-charge-guide
- group: docs
  title: ''
  type: Documentation
  url: https://www.britishairways.com/assets/pdfs/updates/distribution-technology-charge.pdf
- group: start
  title: ''
  type: LegacyPortal
  url: https://developer.iairgroup.com/british_airways
- group: company
  title: ''
  type: Newsroom
  url: https://mediacentre.britishairways.com/
- group: company
  title: ''
  type: Investors
  url: https://www.iairgroup.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/british-airways
created: '2026-07-28'
description: 'British Airways Plc is the United Kingdom''s flag carrier, headquartered at Waterside near London Heathrow and owned since 2011 by International Consolidated Airlines Group (IAG), which also owns Iberia, Aer Lingus, Vueling and LEVEL. In the distribution chain BA is a supplier of its own seat inventory, reached either through the three legacy GDSs, through IATA NDC connections it operates itself, or direct on ba.com. BA was one of the earliest and most aggressive NDC adopters: from 1 November 2017 IAG applied a per-fare-component Distribution Technology Charge to BA and Iberia marketed fares that are not booked through an NDC based connection or a low-cost channel such as ba.com, explicitly pricing GDS intermediation out of the stack. Its API posture is honest to state plainly - the NDC distribution API is real and is built on the IATA EDIST message set, but there is no public specification, no published base URL, no self-serve signup and no exit path. Access requires registration,
  a B1 or B2 certification form, acceptance of the British Airways API and Services Trial Use Agreement plus the Travel Agency Addendum for IATA accredited agents, and signed live API contracts. The older public consumer REST APIs (Flight Information, Flight Offers, Lowest Prices, In-Flight Entertainment, Hotel/Car/Flight packages) on the IAG Developer Programs portal are gone: as of 2026-07-28 developer.iairgroup.com returns HTTP 404 and api.ba.com returns HTTP 596 ERR_596_SERVICE_NOT_FOUND for every documented resource.'
image: https://images.ctfassets.net/nwnmkeyu03hy/1qDtSOnE37fsTzD4GPdfFN/347c175022b9aec007a10630028a4439/British-Airways-logo.png
layout: provider
modified: '2026-07-28'
name: British Airways
nav: Providers
network: true
overview: 'British Airways is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, United Kingdom, Aviation, Airlines, and Distribution.


  The British Airways catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  British Airways'' developer surface includes authentication, sandbox, developer portal, documentation, and 18 more developer resources.'
random_paper: 10
scopes:
- name: British Airways Scopes
  scope_count: 4
  slug: british-airways-scopes
  summary_line: 4 scopes · authorizationCode/implicit/deviceCode
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 24.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.09
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 27.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: UK
      standard: uk-gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/british-airways/british-airways-2026-08-07T162825.png
security:
- kind: authentication
  name: British Airways Authentication
  slug: british-airways-authentication
  summary_line: openIdConnect/apiKey · 2 schemes
- kind: domain-security
  name: British Airways Domain Security
  slug: british-airways-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: British Airways Vulnerability Disclosure
  slug: british-airways-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: british-airways
tags:
- Travel
- United Kingdom
- Aviation
- Airlines
- Distribution
- NDC
- Booking
- Corporate Travel
- Airports
website: https://www.britishairways.com/
---
