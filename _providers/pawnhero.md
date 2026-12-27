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
  href: https://artifacts.apis.io/pawnhero/security/pawnhero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pawnhero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pawnhero.ph
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pawnhero.ph/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pawnhero.ph/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://pawnhero.ph/faq
- group: start
  title: ''
  type: SignUp
  url: https://pawnhero.ph/pawn
- group: commercial
  href: https://artifacts.apis.io/pawnhero/terms/pawnhero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pawnhero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pawnhero/privacy/pawnhero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pawnhero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pawnhero/eligibility/pawnhero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pawnhero-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pawnhero/data-license/pawnhero-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pawnhero-data-license.yml
created: '2026-07-17'
description: PawnHero is the Philippines' first online pawnshop, offering instant collateral-based cash loans against jewelry, gold, luxury designer bags, watches, gadgets, and Apple devices. Customers create a pawn ticket online, an in-house courier ("Pawntrooper") collects the item for appraisal, and approved funds are disbursed within minutes via bank transfer or e-wallet, with loan terms up to 180 days and renewal options. The business is supervised by the Bangko Sentral ng Pilipinas (BSP). PawnHero operates as a consumer-facing web and mobile service and publishes no public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pawnhero.png
layout: provider
modified: '2026-07-20'
name: PawnHero
nav: Providers
network: true
overview: 'PawnHero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pawnshop, Lending, Fintech, and Consumer Finance.


  PawnHero''s developer surface includes support, signup flow, and 8 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 13.0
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
screenshot: https://apis.io/screenshots/pawnhero/pawnhero-2026-08-07T191615.png
security:
- kind: domain-security
  name: PawnHero Domain Security
  slug: pawnhero-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pawnhero
tags:
- Company
- Pawnshop
- Lending
- Fintech
- Consumer Finance
- Collateral Loans
- Philippines
website: https://pawnhero.ph
---
