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
  href: https://artifacts.apis.io/endless-west/security/endless-west-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/endless-west-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://endlesswest.com/
- group: company
  title: ''
  type: About
  url: https://endlesswest.com/about/
- group: operate
  title: ''
  type: Support
  url: https://endlesswest.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://endlesswest.com/privacy-policy-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://endlesswest.com/privacy-policy-terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/endless-west/terms/endless-west-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/endless-west-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/endless-west/privacy/endless-west-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/endless-west-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/endless-west/eligibility/endless-west-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/endless-west-eligibility.yml
created: '2026-07-17'
description: Endless West is a Detroit-based molecular spirits manufacturer that applies food and molecular science to create alcoholic beverages without traditional distilling or aging. The company operates a TTB-approved production facility offering bulk base spirits and ready-to-bottle liquids, turnkey and private-label packaged brands, pre-made concentrates, and contract co-packing and bottling services for other brands and entrepreneurs. Its proprietary Glyph Molecular Spirit showcases a sustainability approach that reduces water usage and CO2 footprint versus conventional distillation. Endless West is a consumer-products and manufacturing company with no public developer API surface; this profile was surfaced as a Partech portfolio company and enriched into the API Evangelist network.
image: https://endlesswest.com/wp-content/uploads/2023/06/EW_Secondary_Lockup_Gold-1.png
layout: provider
modified: '2026-07-19'
name: Endless West
nav: Providers
network: true
overview: 'Endless West is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food & Agritech, Spirits, Beverages, and Manufacturing.


  Endless West''s developer surface includes support and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.15
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/endless-west/endless-west-2026-07-25T213313.png
security:
- kind: domain-security
  name: Endless West Domain Security
  slug: endless-west-domain-security
  summary_line: TLSv1.3 · DMARC
slug: endless-west
tags:
- Company
- Food & Agritech
- Spirits
- Beverages
- Manufacturing
- Molecular Science
- Co-Packing
- Private Label
- Sustainability
website: https://endlesswest.com/
---
