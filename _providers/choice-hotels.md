---
access_model:
  confidence: high
  label: No public developer program
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - probe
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/choice-hotels/security/choice-hotels-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/choice-hotels-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.choicehotels.com/
- group: other
  title: ''
  type: CorporateSite
  url: https://www.choicehotelsdevelopment.com/
- group: company
  title: ''
  type: Blog
  url: https://media.choicehotels.com/press-releases
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.choicehotels.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/choice-hotels-international/
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Choice_Hotels
- group: start
  title: ''
  type: Login
  url: https://connect.choicehotels.com/
- group: start
  title: ''
  type: Login
  url: https://apps.choicecentral.com/ccweb/content/home.html
- group: company
  title: ''
  type: BlogRSS
  url: https://media.choicehotels.com/press-releases?pagetemplate=rss
- group: operate
  title: Guest Help Center
  type: Support
  url: https://www.choicehotels.com/help
- group: operate
  title: ChoiceNOW franchisee help portal
  type: Support
  url: https://choicehotels.service-now.com/hp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.choicehotels.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.choicehotels.com/legal/privacy-policy
- group: auth
  title: Responsible Disclosure / Vulnerability Disclosure Policy
  type: Security
  url: https://www.choicehotels.com/legal/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/choice-hotels/security/choice-hotels-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/choice-hotels-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/choice-hotels/llms/choice-hotels-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/choice-hotels-llms.txt
created: '2026-07-28'
description: 'Choice Hotels International (NYSE: CHH) is a United States hotel franchisor headquartered in North Bethesda, Maryland, operating 7,575 hotels with 656,825 rooms open across 49 states, the District of Columbia and 50 countries and territories as of December 31, 2025. Its brands include Comfort, Quality, Clarion, Sleep Inn, Econo Lodge, Rodeway Inn, MainStay Suites, Suburban Studios, WoodSpring Suites, Everhome Suites, Cambria Hotels, Ascend Hotel Collection and the Radisson Americas brands. Choice sits on the supply side of the travel distribution chain as a franchisor rather than an owner: its proprietary choiceEDGE central reservation system pushes rate, inventory and availability to ChoiceHotels.com, the Choice Privileges mobile apps, the global distribution systems (Sabre, Amadeus), the OTAs (Expedia, Booking.com) and metasearch (Kayak, Tripadvisor), while its proprietary choiceADVANTAGE property management system runs the majority of its franchised properties. API posture
  is honestly none-published — no public developer portal, no published API reference, no machine-readable contract, and no exit path. A TIBCO Mashery API gateway answers at api.choicehotels.com but every probed path returns ERR_596_SERVICE_NOT_FOUND, and developer.choicehotels.com is an unprovisioned Mashery CNAME returning 404 under a mashery.com certificate. All real integration is reached through gated franchisee and vendor channels (connect.choicehotels.com, choicecentral.com, the SkyTouch /CONNECT interface program) that require a commercial agreement.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/choice-hotels.png
layout: provider
modified: '2026-07-28'
name: Choice Hotels
nav: Providers
network: true
overview: 'Choice Hotels is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, United States, Hospitality, Hotels, and Booking.


  Choice Hotels'' developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 13.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/choice-hotels/choice-hotels-2026-10-11T184200.png
security:
- kind: domain-security
  name: Choice Hotels Domain Security
  slug: choice-hotels-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Choice Hotels Vulnerability Disclosure
  slug: choice-hotels-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: choice-hotels
tags:
- Travel
- United States
- Hospitality
- Hotels
- Booking
- Reservations
- Distribution
- Franchising
- Loyalty
website: https://www.choicehotels.com/
---
