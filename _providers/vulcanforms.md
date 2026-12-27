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
  href: https://artifacts.apis.io/vulcanforms/security/vulcanforms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vulcanforms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vulcanforms.com
- group: company
  title: ''
  type: About
  url: https://www.vulcanforms.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.vulcanforms.com/press/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vulcanforms.com/website-terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vulcanforms.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/vulcanforms/terms/vulcanforms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vulcanforms-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vulcanforms/eligibility/vulcanforms-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vulcanforms-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vulcanforms/data-license/vulcanforms-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vulcanforms-data-license.yml
created: '2026-07-17'
description: VulcanForms operates integrated digital metal manufacturing factories in the United States, combining in-house designed industrial-scale laser powder bed fusion (LPBF) additive machines, precision machining, automation, inspection, and proprietary AI-enabled software into a single end-to-end production workflow. The company produces mission-critical metal components at production scale for the aerospace, defense, medical, compute, consumer, and industrial sectors, compressing the supply chain into one secure, vertically integrated system. Headquartered in Devens, Massachusetts, VulcanForms is backed by Eclipse, 1789 Capital, D1 Capital and others. This profile currently exposes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vulcanforms.png
layout: provider
modified: '2026-07-21'
name: VulcanForms
nav: Providers
network: true
overview: 'VulcanForms is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, 3D Printing, Metal 3D Printing, and Aerospace.


  VulcanForms'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.28
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vulcanforms/vulcanforms-2026-09-02T170328.png
security:
- kind: domain-security
  name: VulcanForms Domain Security
  slug: vulcanforms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vulcanforms
tags:
- Company
- Manufacturing
- 3D Printing
- Metal 3D Printing
- Aerospace
- Defense
- Digital Manufacturing
website: https://www.vulcanforms.com
---
