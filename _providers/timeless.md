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
  url: https://www.timeless.investments/
- group: company
  title: ''
  type: Blog
  url: https://www.timeless.investments/en/magazine
- group: operate
  title: ''
  type: Support
  url: https://support.timeless.investments/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.timeless.investments/en/general-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.timeless.investments/en/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/timeless/well-known/timeless-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timeless-well-known.yml
- group: agent
  href: https://artifacts.apis.io/timeless/llms/timeless-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timeless-llms.txt
- group: auth
  href: https://artifacts.apis.io/timeless/security/timeless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timeless-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/timeless/terms/timeless-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/timeless-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/timeless/privacy/timeless-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/timeless-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/timeless/eligibility/timeless-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/timeless-eligibility.yml
created: '2026-07-17'
description: Timeless (Timeless Investments GmbH) is a Berlin-based fintech that lets people invest in fractions of authenticated collectibles - luxury watches, classic cars, sneakers, fine wine, art, and memorabilia - starting at 50 EUR through its iOS and Android app. Assets are curated, authenticated, and securitized so users can buy, hold, and trade shares and exit when an asset sells. Backed by EQT Ventures. Timeless is a consumer mobile-app platform and publishes no public developer portal or API; its api.timeless.investments backend is private and authenticated.
image: https://www.timeless.investments/api/image/timeless_opengraph_en?w=1980&q=90
layout: provider
modified: '2026-07-21'
name: Timeless
nav: Providers
network: true
overview: 'Timeless is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Collectibles, Alternative Assets, and Fractional Ownership.


  Timeless'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 11.7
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
screenshot: https://apis.io/screenshots/timeless/timeless-2026-09-02T163756.png
security:
- kind: domain-security
  name: Timeless Domain Security
  slug: timeless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: timeless
tags:
- Company
- Fintech
- Collectibles
- Alternative Assets
- Fractional Ownership
- Investing
- Mobile App
website: https://www.timeless.investments/
---
