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
  url: https://jumo.world/
- group: company
  title: ''
  type: About
  url: https://jumo.world/about-us/
- group: operate
  title: ''
  type: Support
  url: https://jumo.world/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jumo.world/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jumo.world/terms-of-use/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jumo
- group: company
  title: ''
  type: LinkedIn
  url: https://za.linkedin.com/company/jumo-world
- group: company
  title: ''
  type: Careers
  url: https://jumo.world/careers/
- group: auth
  href: https://artifacts.apis.io/jumo/security/jumo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jumo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/jumo/terms/jumo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jumo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jumo/privacy/jumo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jumo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jumo/eligibility/jumo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jumo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jumo/ai-preferences/jumo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jumo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jumo/data-license/jumo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jumo-data-license.yml
created: '2026-07-17'
description: 'JUMO is a Cape Town-based banking-as-a-service (BaaS) platform, founded in 2015, that uses artificial intelligence to power digital credit and savings products for banks, mobile network operators, and payments providers across emerging markets in Africa. Its infrastructure has two foundational capabilities: Core, an end-to-end next-generation banking platform that replaces legacy core banking with no build cost, and Unify, an AI processor that transforms alternative data (such as GSM records and mobile wallet transactions) to reduce the cost and risk of lending. JUMO delivers financial services through partners including Airtel, MTN Group, Orange Money Group, and Mukuru, and has disbursed over USD 8 billion to more than 31 million people across Ghana, Kenya, Tanzania, Zambia, Uganda, Cote d''Ivoire, South Africa, Benin, and Cameroon. It is a certified B Corporation backed by investors including Anthemis, LeapFrog Investments, Fidelity Management, and Visa. JUMO''s APIs and
  integrations are provided privately to regulated financial-institution partners rather than through a public developer portal.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jumo.png
layout: provider
modified: '2026-07-19'
name: Jumo
nav: Providers
network: true
overview: 'Jumo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking as a Service, Financial Services, and Lending.


  Jumo''s developer surface includes support and 13 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 19.5
      score: 2.9
      weight: 0.15
    base: 9.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jumo/jumo-2026-07-25T223314.png
security:
- kind: domain-security
  name: Jumo Domain Security
  slug: jumo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jumo
tags:
- Company
- Fintech
- Banking as a Service
- Financial Services
- Lending
- Credit
- Mobile Money
- Payments
- Africa
- Emerging Markets
- Artificial Intelligence
website: https://jumo.world/
---
