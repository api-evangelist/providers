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
  href: https://artifacts.apis.io/fold/security/fold-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fold-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.foldapp.com/rss/
- group: company
  title: ''
  type: Website
  url: https://foldapp.com
- group: company
  title: ''
  type: Blog
  url: https://blog.foldapp.com/
- group: operate
  title: ''
  type: Support
  url: https://support.foldapp.com/
- group: start
  title: ''
  type: SignUp
  url: https://use.foldapp.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foldapp.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foldapp.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/fold/terms/fold-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fold-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fold/privacy/fold-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fold-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fold/eligibility/fold-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fold-eligibility.yml
created: '2026-07-17'
description: 'Fold (NASDAQ: FLD) is a bitcoin financial services company founded in 2014 and based in Atlanta, Georgia, billed as the first publicly traded bitcoin financial services company. Fold makes it easy for individuals and businesses to earn, save, and use bitcoin through consumer products including the Fold App, the Fold Bitcoin Rewards Credit Card, the Fold Debit Card, and the Fold Bitcoin Gift Card marketplace, paying real bitcoin rewards (not points or a proprietary token) on everyday purchases and bill payments. Bitcoin custody and Lightning Network payouts are powered by partners such as BitGo and OpenNode. Fold is a consumer-facing fintech application and does not publish a public developer API, OpenAPI specification, or developer portal; this profile is maintained as a company record in the API Evangelist network.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fold.png
layout: provider
modified: '2026-10-06'
name: Fold
nav: Providers
network: true
overview: 'Fold is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Bitcoin, Cryptocurrency, and Rewards.


  Fold''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.03
  coverage:
    artifact_dirs: 8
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
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fold/fold-2026-07-25T214906.png
security:
- kind: domain-security
  name: Fold Domain Security
  slug: fold-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fold
tags:
- Company
- Fintech
- Bitcoin
- Cryptocurrency
- Rewards
- Payments
- Personal Finance
- Debit Cards
website: https://foldapp.com
---
