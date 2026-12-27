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
  href: https://artifacts.apis.io/habito/security/habito-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/habito-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.habito.com
- group: company
  title: ''
  type: Blog
  url: https://www.habito.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.habito.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.habito.com/privacy
- group: commercial
  href: https://artifacts.apis.io/habito/terms/habito-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/habito-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/habito/privacy/habito-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/habito-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/habito/eligibility/habito-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/habito-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/habito/data-license/habito-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/habito-data-license.yml
created: '2026-07-17'
description: Habito is a UK-based digital mortgage broker that lets people research, compare, and apply for mortgages online across the whole of the market, pairing self-serve digital tools with human mortgage experts, alongside related home-buying services. Founded as a fintech in the consumer lending and real-estate space and backed by Ribbit Capital, Habito has since joined Monzo. The company operates a consumer web product (Webflow-hosted marketing site) and does not publish a public developer API program, developer portal, or OpenAPI at the time of this profile; this record is maintained by the API Evangelist network and reflects only publicly verifiable surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/habito.png
layout: provider
modified: '2026-07-19'
name: Habito
nav: Providers
network: true
overview: 'Habito is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Mortgage, Lending, and Financial Services.


  Habito''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/habito/habito-2026-07-25T220512.png
security:
- kind: domain-security
  name: Habito Domain Security
  slug: habito-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: habito
tags:
- Company
- Fintech
- Mortgage
- Lending
- Financial Services
- Real Estate
- Home Buying
- United Kingdom
website: https://www.habito.com
---
