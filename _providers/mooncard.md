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
  type: Blog
  url: https://www.mooncard.co/fr/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mooncard.co/fr/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/mooncard/security/mooncard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mooncard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mooncard.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.mooncard.co/developers/sign_in
- group: start
  title: ''
  type: SignUp
  url: https://developers.mooncard.co/developers/sign_up
- group: operate
  title: ''
  type: Support
  url: https://success.mooncard.co/s/?language=en_US
- group: company
  title: ''
  type: Blog
  url: https://www.mooncard.co/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mooncard.co/en/privacy-policy
- group: other
  href: https://artifacts.apis.io/mooncard/privacy/mooncard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mooncard-privacy-policy.yml
created: '2026-07-17'
description: Mooncard is a French corporate expense-management platform that pairs a smart payment card, a mobile app, and accounting-automation software so finance teams can handle business spending end to end without manual data entry. It automates expense reports, VAT recovery, and mileage and per-diem calculations, then syncs transactions into accounting systems such as Sage, Cegid, SAP, Microsoft Dynamics, Exact Online, and Agicap. Mooncard also runs a developer program that offers API access plus a sandbox environment, though the API reference and OpenAPI are gated behind a developer-portal login and are not publicly discoverable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mooncard.png
layout: provider
modified: '2026-10-06'
name: Mooncard
nav: Providers
network: true
overview: 'Mooncard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Expense Management, Corporate Cards, and Fintech.


  Mooncard''s developer surface includes engineering blog, signup flow, support, and 7 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 11.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.86
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mooncard/mooncard-2026-08-07T184234.png
security:
- kind: domain-security
  name: Mooncard Domain Security
  slug: mooncard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mooncard
tags:
- Company
- Financial Services
- Expense Management
- Corporate Cards
- Fintech
- Accounting Automation
- Payments
website: https://www.mooncard.co/
---
