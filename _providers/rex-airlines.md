---
access_model:
  confidence: high
  label: Accreditation required · No public developer surface
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - website
  - travel-agent-portal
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/rex-airlines/security/rex-airlines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rex-airlines-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rex-airlines/llms/rex-airlines-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rex-airlines-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.rex.com.au/
- group: start
  title: ''
  type: TravelAgentPortal
  url: https://www.rex.com.au/TravelAgent/Index.aspx
- group: other
  title: ''
  type: TravelAgentRegistration
  url: https://www.rex.com.au/TravelAgent/agentregistration.aspx
- group: start
  title: ''
  type: SignUp
  url: https://www.rex.com.au/TravelAgent/agentregistration.aspx
- group: operate
  title: ''
  type: TravelAgentFAQ
  url: https://www.rex.com.au/TravelAgent/faq.aspx
- group: other
  title: ''
  type: BookingEngine
  url: https://ibe2.rex.com.au/
- group: other
  title: ''
  type: ManageBooking
  url: https://mbe.rex.com.au/
- group: other
  title: ''
  type: FlightSchedules
  url: https://www.rex.com.au/Schedules/default.aspx
- group: other
  title: ''
  type: Network
  url: https://www.rex.com.au/FlightInfo/Network.aspx
- group: other
  title: ''
  type: LoyaltyProgram
  url: https://www.rex.com.au/rexflyer/LoyaltyHomePage.aspx
- group: commercial
  title: ''
  type: LoyaltyTermsOfService
  url: https://www.rex.com.au/rexflyer/RexFlyerTC.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rex.com.au/site_terms.aspx
- group: other
  title: ''
  type: ConditionsOfCarriage
  url: https://www.rex.com.au/FlightInfo/COC.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rex.com.au/privacy.aspx
- group: other
  title: ''
  type: Freight
  url: https://www.rex.com.au/Products_Promo/Freight/Default.aspx
- group: other
  title: ''
  type: Corporate
  url: https://www.rex.com.au/Corporate/
- group: company
  title: ''
  type: About
  url: https://www.rex.com.au/AboutRex/OurCompany/overview.aspx
- group: operate
  title: ''
  type: ContactUs
  url: https://www.rex.com.au/FeedBack/ContactUs.aspx
- group: operate
  title: ''
  type: Support
  url: https://www.rex.com.au/FeedBack/ContactUs.aspx
- group: operate
  title: ''
  type: MediaReleases
  url: https://www.rex.com.au/MediaAndCommunications/
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/regional-express/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/rexairlines
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Rex-116487266942908/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/rex.airlines/
- group: commercial
  href: https://artifacts.apis.io/rex-airlines/terms/rex-airlines-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rex-airlines-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rex-airlines/privacy/rex-airlines-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rex-airlines-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rex-airlines/eligibility/rex-airlines-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rex-airlines-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rex-airlines/ai-preferences/rex-airlines-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rex-airlines-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rex-airlines/data-license/rex-airlines-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rex-airlines-data-license.yml
created: '2026-07-28'
description: 'Rex Airlines (Regional Express, IATA ZL / ICAO RXA) is Australia''s second-largest regional carrier, headquartered in Mascot, New South Wales, flying a Saab 340 fleet to roughly 45 regional destinations across every Australian state. Formed in 2002 from the merger of Hazelton and Kendell Airlines, Rex entered voluntary administration in July 2024 and was acquired by US holding company Air T in December 2025 with Australian federal government debt support. In the distribution chain Rex is the inventory owner, not an intermediary — it runs Sabre''s SabreSonic passenger service suite (inventory, reservations, ticketing, ancillaries, check-in) per Sabre''s February 2021 announcement, sells direct through its own ASP.NET booking engine at ibe2.rex.com.au, and reaches trade through a web-only Travel Agent portal gated on an IATA, DAPA or TIDS agency number. Its API posture is honest to state plainly: no developer portal, no public documentation, no OpenAPI, and no NDC claim anywhere
  on rex.com.au. The only published trace of a programmatic interface is a bare "Request API Access" checkbox on the agent registration form — accreditation required, contract unspecified, nothing documented, and no exit path beyond a privacy-law request to the Customer Contact Centre.'
image: https://www.rex.com.au/v8/_lib/menu/img/rexlogo.png
layout: provider
modified: '2026-07-28'
name: Rex Airlines
nav: Providers
network: true
overview: 'Rex Airlines is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Australia, Aviation, Airlines, and Regional Aviation.


  Rex Airlines'' developer surface includes signup flow, support, and 29 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rex-airlines/rex-airlines-2026-09-02T153741.png
security:
- kind: domain-security
  name: Rex Airlines Domain Security
  slug: rex-airlines-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rex-airlines
tags:
- Travel
- Australia
- Aviation
- Airlines
- Regional Aviation
- Distribution
- Booking
- Corporate Travel
- Loyalty
- Freight
website: https://www.rex.com.au/
---
