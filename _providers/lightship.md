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
- group: company
  title: ''
  type: Website
  url: https://lightshiprv.com
- group: company
  title: ''
  type: Blog
  url: https://lightshiprv.com/journal
- group: operate
  title: ''
  type: Support
  url: https://lightshiprv.com/faq
- group: operate
  title: ''
  type: Contact
  url: https://lightshiprv.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://lightshiprv.com/customization/ae-1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lightshiprv.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lightshiprv.com/privacy-policy
- group: company
  title: ''
  type: PressKit
  url: https://lightshiprv.com/press-and-media
- group: company
  title: ''
  type: Careers
  url: https://lightshiprv.com/careers
- group: other
  title: ''
  type: Events
  url: https://lightshiprv.com/events
- group: auth
  href: https://artifacts.apis.io/lightship/security/lightship-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightship-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lightship/llms/lightship-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightship-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lightship/terms/lightship-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lightship-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lightship/privacy/lightship-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lightship-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lightship/eligibility/lightship-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lightship-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lightship/data-license/lightship-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lightship-data-license.yml
created: '2026-07-17'
description: Lightship is an American manufacturer of all-electric travel trailers, co-founded by former Tesla leaders Toby Kraus and Ben Parker, with design and manufacturing in Colorado and offices in San Francisco. Its flagship product, the AE.1, is marketed as the first mass-produced all-electric travel trailer, offering up to 77 kWh of battery capacity, 1.8 kW of integrated solar, and named technologies including TrekDrive self-propulsion, CampQuiet silent operation, and Aero-Electric Design. Owners control the trailer through an onboard Atlas tablet and companion mobile app. Lightship sells direct to consumer and states that more than 85% of its supply chain is in the United States. Enrichment probes on 2026-07-19 found no public API, developer portal, SDK, or /.well-known/ discovery surface; this is a company record in the API Evangelist network rather than an API listing.
image: https://lightshiprv.com/uploads/pages/Homepage/HEADER_Images/TEst/Ligthship%C2%AE_AE.1TM_Atmos_ShadeMoss_Exterior_CampMode_Image_1.jpg
layout: provider
modified: '2026-07-19'
name: Lightship
nav: Providers
network: true
overview: 'Lightship is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, Automotive, Manufacturing, and Clean Energy.


  Lightship''s developer surface includes engineering blog, support, pricing, and 13 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightship/lightship-2026-07-25T225128.png
security:
- kind: domain-security
  name: Lightship Domain Security
  slug: lightship-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lightship
tags:
- Company
- Electric Vehicles
- Automotive
- Manufacturing
- Clean Energy
- Travel
- Outdoor Recreation
- Consumer Hardware
- Sustainability
website: https://lightshiprv.com
---
