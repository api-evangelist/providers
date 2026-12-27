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
  url: https://www.brumbrum.it
- group: company
  title: ''
  type: Blog
  url: https://www.brumbrum.it/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.brumbrum.it/contatti
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brumbrum.it/condizioni-contratto
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brumbrum.it/privacy-policy
- group: agent
  href: https://artifacts.apis.io/brumbrum/well-known/brumbrum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brumbrum-well-known.yml
- group: auth
  href: https://artifacts.apis.io/brumbrum/well-known/brumbrum-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brumbrum-security.txt
- group: auth
  href: https://artifacts.apis.io/brumbrum/security/brumbrum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brumbrum-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/brumbrum/security/brumbrum-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brumbrum-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brumbrum/well-known/brumbrum-security.txt
  title: ''
  type: Security
  url: well-known/brumbrum-security.txt
- group: commercial
  href: https://artifacts.apis.io/brumbrum/terms/brumbrum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brumbrum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brumbrum/privacy/brumbrum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brumbrum-privacy-policy.yml
created: '2026-07-17'
description: Brumbrum is an Italian online used-car marketplace, part of the pan-European Aramis Group, that sells certified pre-owned vehicles fully online with home delivery, financing, trade-in (permuta), warranty coverage, a 14-day return trial and a best-price guarantee. Vehicles are inspected and reconditioned at its Reggio Emilia facility (300+ quality checks) with retail presence near Milan. Brumbrum is a consumer e-commerce brand rather than an API provider; it publishes no public developer portal, API documentation, or machine-readable API specification. This profile in the API Evangelist network captures the company's public web identity and the security/discovery signals probed from its domain.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brumbrum.png
layout: provider
modified: '2026-07-18'
name: Brumbrum
nav: Providers
network: true
overview: 'Brumbrum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Automotive, E-Commerce, and Used Cars.


  Brumbrum''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 12.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brumbrum/brumbrum-2026-07-25T204002.png
security:
- kind: domain-security
  name: Brumbrum Domain Security
  slug: brumbrum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Brumbrum Vulnerability Disclosure
  slug: brumbrum-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: brumbrum
tags:
- Company
- Consumer
- Automotive
- E-Commerce
- Used Cars
- Marketplace
- Italy
- Aramis Group
website: https://www.brumbrum.it
---
