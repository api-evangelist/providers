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
- group: company
  title: ''
  type: Website
  url: https://roborock.com
- group: operate
  title: ''
  type: Support
  url: https://help.roborock.com/en-US
- group: company
  title: ''
  type: Blog
  url: https://newsroom.roborock.com/us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://us.roborock.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us.roborock.com/pages/user-agreement
- group: auth
  href: https://artifacts.apis.io/roborock/security/roborock-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/roborock-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://us.roborock.com/pages/roborock-trust-center
- group: auth
  href: https://artifacts.apis.io/roborock/security/roborock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roborock-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/roborock/terms/roborock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roborock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roborock/privacy/roborock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roborock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roborock/compliance/roborock-compliance.yml
  title: ''
  type: Attestations
  url: compliance/roborock-compliance.yml
- group: other
  href: https://artifacts.apis.io/roborock/eligibility/roborock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roborock-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/roborock/data-license/roborock-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roborock-data-license.yml
created: '2026-07-17'
description: Roborock is a global consumer robotics company best known for its robot vacuum and mop cleaners, wet/dry wash-and-fill floor washers, and connected home-cleaning appliances controlled through the Roborock mobile app. Founded in 2014 and headquartered in Beijing, the company was surfaced in the API Evangelist network as a portfolio company of Qiming Venture Partners. Roborock operates a private cloud that backs its consumer mobile app but publishes no public developer API, developer portal, OpenAPI specification, or SDK program. It does operate a public Trust Center documenting the security and privacy design of its IoT products, including TÜV Rheinland EN 303 645 and UL Diamond IoT Security certifications.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roborock.png
layout: provider
modified: '2026-07-21'
name: Roborock
nav: Providers
network: true
overview: 'Roborock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Robot Vacuum, Consumer IoT, and Smart Home.


  Roborock''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.33
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roborock/roborock-2026-09-02T154114.png
security:
- kind: domain-security
  name: Roborock Domain Security
  slug: roborock-domain-security
  summary_line: DMARC
- kind: trust-center
  name: Roborock Trust Center
  slug: roborock-trust-center
  summary_line: TÜV Rheinland IoT Security & Data Privacy Certified (EN 303 645), UL Diamond IoT Security Rating
slug: roborock
tags:
- Company
- Robotics
- Robot Vacuum
- Consumer IoT
- Smart Home
- Home Appliances
website: https://roborock.com
---
