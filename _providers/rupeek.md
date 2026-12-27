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
  url: https://www.rupeek.com
- group: operate
  title: ''
  type: Support
  url: https://rupeek.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rupeek.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rupeek.com/privacy
- group: auth
  href: https://artifacts.apis.io/rupeek/security/rupeek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rupeek-domain-security.yml
created: '2026-07-17'
description: Rupeek is an asset-backed online gold loan company operating across India, enabling customers to borrow money by pledging gold jewelry as collateral. Its products include gold loans (from around 30,000 up to 1.5 crore rupees), gold loan balance transfers, the Rupeek Gold Card, part/full gold release, and an online repayment portal. The company partners with banks such as Federal Bank, Indian Bank, and South Indian Bank, offers 100% insurance coverage via New India Assurance, and delivers its consumer experience primarily through its website and highly-rated mobile app. It is ISO 27001 certified. Rupeek is a consumer fintech surfaced as a portfolio company of Accel and GGV Capital; it publishes no public developer API surface, so this profile is an identity-only company record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rupeek.png
layout: provider
modified: '2026-07-21'
name: Rupeek
nav: Providers
network: true
overview: 'Rupeek is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fintech, Lending, and Gold Loan.


  Rupeek''s developer surface includes support and 4 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.43
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rupeek/rupeek-2026-09-02T154218.png
security:
- kind: domain-security
  name: Rupeek Domain Security
  slug: rupeek-domain-security
  summary_line: DMARC
slug: rupeek
tags:
- Company
- Consumer
- Fintech
- Lending
- Gold Loan
- Financial Services
- India
website: https://www.rupeek.com
---
