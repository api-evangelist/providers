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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/porter-airlines/security/porter-airlines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/porter-airlines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flyporter.com/
- group: start
  title: ''
  type: TravelAgentPortal
  url: https://www.flyporter.com/en-ca/services/travel-agents
- group: start
  title: ''
  type: SignUp
  url: https://www.flyporter.com/en-ca/services/travel-agents/agency-registration
- group: start
  title: ''
  type: Login
  url: https://www.flyporter.com/en-ca/services/travel-agents/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flyporter.com/Content/Documents/TravelAgents/en/terms-and-conditions.pdf
- group: other
  title: ''
  type: Policy
  url: https://www.flyporter.com/Content/Documents/TravelAgents/en/booking-and-ticketing-policy.pdf
- group: other
  title: ''
  type: Policy
  url: https://www.flyporter.com/Content/Documents/TravelAgents/en/porter-airlines-commission-policy.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flyporter.com/en-ca/privacy
- group: operate
  title: ''
  type: Support
  url: https://porteragency.zendesk.com/hc/en-ca/requests/new
- group: company
  title: ''
  type: Newsroom
  url: https://www.flyporter.com/en-ca/about-porter/media-centre
- group: company
  title: ''
  type: About
  url: https://www.flyporter.com/en-ca/about-porter/who-we-are
- group: start
  title: ''
  type: Registry
  url: https://www.iata.org/en/about/members/airline-list/porter-airlines/670/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/porter-airlines
- group: agent
  href: https://artifacts.apis.io/porter-airlines/llms/porter-airlines-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/porter-airlines-llms.txt
- group: design
  href: https://artifacts.apis.io/porter-airlines/conformance/porter-airlines-conformance.yml
  title: ''
  type: Conformance
  url: conformance/porter-airlines-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/porter-airlines/terms/porter-airlines-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/porter-airlines-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/porter-airlines/privacy/porter-airlines-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/porter-airlines-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/porter-airlines/eligibility/porter-airlines-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/porter-airlines-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/porter-airlines/ai-preferences/porter-airlines-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/porter-airlines-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/porter-airlines/data-license/porter-airlines-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/porter-airlines-data-license.yml
created: '2026-07-28'
description: 'Porter Airlines is a Canadian carrier headquartered in Toronto, operating as Porter Airlines (Canada) Limited and Porter Airlines Inc. under IATA designator PD, IATA ticketing plate 451, and ICAO code POE. It is the challenger to the Air Canada / WestJet duopoly in Canada, flying an Embraer E195-E2 and De Havilland Dash 8 fleet across domestic, transborder and sun destinations, and it joined IATA as a member in 2026 following IOSA certification. Porter sits in the distribution chain as a conventional GDS-intermediated carrier: agencies reach its inventory through the GDSs (Sabre is named explicitly in Porter''s agency terms, and Travelport is the channel Duffel uses to resell Porter content) or through Porter''s own ticketless Travel Agency Portal on flyporter.com. Porter''s API posture is honestly stated as none-published. There is no developer portal, no public or partner API documentation, no OpenAPI, and no NDC endpoint of any kind. The developer, developers and apis subdomains
  do not resolve; api.flyporter.com resolves but does not answer on 80 or 443; docs.flyporter.com redirects to an internal Google Drive. Every well-known spec path returns 404 and the whole site sits behind a Cloudflare bot challenge with ai-train=no content signals. Access is accreditation-gated: an agency must hold ARC accreditation or an IATA Passenger Sales Agency Agreement, register on flyporter.com, and accept Porter''s Agency Terms and Conditions, which assert Porter ownership of all Porter Data, prohibit scraping and redistribution, and revoke all data rights the moment an appointment is suspended or terminated. There is no exit path beyond a written PIPEDA access request to Porter''s Privacy Officer.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-28'
name: Porter Airlines
nav: Providers
network: true
overview: 'Porter Airlines is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Canada, Aviation, Airlines, and Flights.


  Porter Airlines'' developer surface includes signup flow, support, and 19 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 15.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.41
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.4
  provenance:
    conformance: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: CA
      standard: pipeda
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/porter-airlines/porter-airlines-2026-09-02T151807.png
security:
- kind: domain-security
  name: Porter Airlines Domain Security
  slug: porter-airlines-domain-security
  summary_line: TLSv1.3 · DMARC
slug: porter-airlines
tags:
- Travel
- Canada
- Aviation
- Airlines
- Flights
- Distribution
- GDS
- Booking
- Travel Agents
- Loyalty
website: https://www.flyporter.com/
---
