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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/volocopter/security/volocopter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/volocopter-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/volocopter/security/volocopter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volocopter-domain-security.yml
- group: company
  title: Volocopter Website
  type: Website
  url: https://www.volocopter.com/
- group: company
  title: About Volocopter
  type: About
  url: https://www.volocopter.com/en/company/
- group: company
  title: Newsroom
  type: Blog
  url: https://www.volocopter.com/en/newsroom/
- group: other
  title: VoloCity
  type: Product
  url: https://www.volocopter.com/en/solutions/volocity/
- group: other
  title: VoloRegion
  type: Product
  url: https://www.volocopter.com/en/solutions/voloregion/
- group: other
  title: VoloDrone
  type: Product
  url: https://www.volocopter.com/en/solutions/volodrone/
- group: other
  title: VoloIQ Platform
  type: Product
  url: https://www.volocopter.com/en/solutions/voloiq/
- group: company
  title: Careers
  type: Careers
  url: https://www.volocopter.com/en/careers/
- group: operate
  title: Contact
  type: Contact
  url: https://www.volocopter.com/en/contact/
- group: other
  title: EASA (Regulator)
  type: Regulator
  url: https://www.easa.europa.eu/
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/volocopter/
- group: other
  title: X (Twitter)
  type: X
  url: https://x.com/volocopter
- group: learn
  title: YouTube
  type: YouTube
  url: https://www.youtube.com/@volocopter
- group: company
  title: Instagram
  type: Instagram
  url: https://www.instagram.com/volocopter/
- group: company
  title: Facebook
  type: Facebook
  url: https://www.facebook.com/volocopter
- group: other
  title: Imprint
  type: Imprint
  url: https://www.volocopter.com/en/imprint/
- group: commercial
  title: Terms and Conditions
  type: TermsOfService
  url: https://www.volocopter.com/en/terms-and-conditions/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.volocopter.com/en/privacy-policy/
- group: other
  href: https://artifacts.apis.io/volocopter/privacy/volocopter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/volocopter-privacy-policy.yml
created: '2026-05-23'
description: Volocopter is a German urban air mobility company developing electric vertical take-off and landing (eVTOL) aircraft for passenger and cargo use. Its product portfolio includes VoloCity, a two-seat multicopter air taxi pursued under EASA SC-VTOL certification; VoloRegion, a longer-range fixed-wing transition design for inter-city flights; VoloDrone, a heavy-lift cargo drone; and VoloIQ, a digital operations platform built on Microsoft Azure for fleet, route, and vertiport management. Volocopter has demonstrated flights in numerous cities including Paris, Singapore, Seoul, and Dubai, and worked toward operations around the Paris 2024 Olympics. The company experienced significant financial restructuring in 2024-2025 and ownership changes affecting commercial timelines; current status should be verified against the latest newsroom updates.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/volocopter.png
layout: provider
modified: '2026-05-23'
name: Volocopter
nav: Providers
network: true
overview: 'Volocopter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Advanced Air Mobility, Aerospace, Air Taxi, Cargo Drones, and EASA Certification.


  Volocopter''s developer surface includes engineering blog, YouTube channel, and 19 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/volocopter/volocopter-2026-06-20T201131.png
security:
- kind: domain-security
  name: Volocopter Domain Security
  slug: volocopter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Volocopter Vulnerability Disclosure
  slug: volocopter-vulnerability-disclosure
  summary_line: no policy recorded
slug: volocopter
tags:
- Advanced Air Mobility
- Aerospace
- Air Taxi
- Cargo Drones
- EASA Certification
- eVTOL
- Electric Aviation
- Germany
- Multicopter
- Urban Air Mobility
website: https://www.volocopter.com/
---
