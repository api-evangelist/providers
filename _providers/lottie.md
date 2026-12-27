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
  href: https://artifacts.apis.io/lottie/security/lottie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lottie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lottie.org/
- group: company
  title: ''
  type: Blog
  url: https://lottie.org/guides-insight/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lottie.org/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lottie.org/terms-of-platform-use/
- group: commercial
  href: https://artifacts.apis.io/lottie/terms/lottie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lottie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lottie/privacy/lottie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lottie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lottie/eligibility/lottie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lottie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lottie/ai-preferences/lottie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lottie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lottie/data-license/lottie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lottie-data-license.yml
created: '2026-07-17'
description: Lottie is a UK-based later-life care marketplace that helps families and retirees find and fund the country's best care homes, home care providers, and retirement living communities. The free consumer service matches people with regulated care providers, publishes availability and pricing, and offers guidance from care experts alongside a large library of funding and care guides. Backed by Accel and General Catalyst, Lottie serves tens of thousands of families monthly across England, Scotland, and Wales. As of this enrichment pass the company operates a consumer-facing web platform only and publishes no public developer API, OpenAPI specification, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lottie.png
layout: provider
modified: '2026-07-20'
name: Lottie
nav: Providers
network: true
overview: 'Lottie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Care Homes, Elderly Care, and Retirement Living.


  Lottie''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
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
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lottie/lottie-2026-07-25T225555.png
security:
- kind: domain-security
  name: Lottie Domain Security
  slug: lottie-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lottie
tags:
- Company
- Healthcare
- Care Homes
- Elderly Care
- Retirement Living
- Home Care
- Marketplace
- United Kingdom
website: https://lottie.org/
---
