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
- group: auth
  href: https://artifacts.apis.io/vermeer/security/vermeer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vermeer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getvermeer.com/
- group: company
  title: News
  type: Blog
  url: https://getvermeer.com/news
- group: operate
  title: Contact
  type: Support
  url: https://getvermeer.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getvermeer.com/terms
- group: commercial
  title: ''
  type: Legal
  url: https://getvermeer.com/legal
- group: other
  title: ''
  type: Team
  url: https://getvermeer.com/team
- group: company
  title: ''
  type: Careers
  url: https://vermeer.homerun.co
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vermeerapp/
- group: commercial
  href: https://artifacts.apis.io/vermeer/terms/vermeer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vermeer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vermeer/eligibility/vermeer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vermeer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vermeer/ai-preferences/vermeer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vermeer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vermeer/data-license/vermeer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vermeer-data-license.yml
created: '2026-07-17'
description: Vermeer is an American-Ukrainian defense-technology startup (founded 2018 by Brian Streem; headquartered in New York with forward operations in Kyiv) building vision-based autonomy for unmanned aerial platforms. Its Visual Positioning System (VPS) uses electro-optical and infrared cameras plus onboard AI (NVIDIA) to match imagery to 2D/3D maps and deliver precise navigation in GPS-denied, jammed, or spoofed environments. Products include Air (absolute positioning without GPS), Celestial (star-based navigation), and Terminal Guidance (precision targeting). The technology has been fielded by the Armed Forces of Ukraine and is aimed at defense customers including Lockheed Martin, General Atomics, Northrop Grumman, and the U.S. Air Force and Army. Vermeer exposes no public API, SDK, or developer platform at this time; this profile is a company/marketing surface with no API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vermeer.png
layout: provider
modified: '2026-07-21'
name: Vermeer
nav: Providers
network: true
overview: 'Vermeer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Defense, Aerospace, and Drones.


  Vermeer''s developer surface includes engineering blog, support, legal docs, and 10 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vermeer/vermeer-2026-09-02T165732.png
security:
- kind: domain-security
  name: Vermeer Domain Security
  slug: vermeer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vermeer
tags:
- Company
- B2B
- Defense
- Aerospace
- Drones
- Navigation
- Computer Vision
- Autonomy
- GPS-Denied
website: https://getvermeer.com/
---
