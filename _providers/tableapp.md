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
  href: https://artifacts.apis.io/tableapp/security/tableapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tableapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tableapp.com
- group: company
  title: ''
  type: Blog
  url: https://blog.tableapp.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.tableapp.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.tableapp.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.tableapp.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tableapp.com/info/agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tableapp.com/info/privacypolicy
- group: commercial
  href: https://artifacts.apis.io/tableapp/terms/tableapp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tableapp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tableapp/privacy/tableapp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tableapp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tableapp/eligibility/tableapp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tableapp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tableapp/ai-preferences/tableapp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tableapp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tableapp/data-license/tableapp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tableapp-data-license.yml
created: '2026-07-17'
description: TABLEAPP (Tableapp Sdn Bhd, part of FunNow Ltd) is a real-time restaurant discovery and reservation platform serving diners across Malaysia (Klang Valley) and Thailand. Consumers discover restaurants and book tables with instant confirmation through the TABLEAPP website and iOS/Android apps, and the TABLEAPP ELITE membership unlocks free signature dishes at partner restaurants, alongside dining vouchers and gift cards. Restaurateurs list on both TABLEAPP and FunNow and manage reservations and guest preferences with the TABLEAPP Manager tools. TableApp is a 500 Global portfolio company; it operates a private mobile-app backend (api.tableapp.com) but publishes no public developer API, OpenAPI specification, SDKs, or developer portal at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tableapp.png
layout: provider
modified: '2026-07-21'
name: TableApp
nav: Providers
network: true
overview: 'TableApp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Reservations, Restaurant Booking, and Hospitality.


  TableApp''s developer surface includes engineering blog, signup flow, support, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 13.5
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
screenshot: https://apis.io/screenshots/tableapp/tableapp-2026-09-02T161707.png
security:
- kind: domain-security
  name: TableApp Domain Security
  slug: tableapp-domain-security
  summary_line: TLSv1.3
slug: tableapp
tags:
- Company
- Restaurant
- Reservations
- Restaurant Booking
- Hospitality
- Food & Dining
- Consumer
- Malaysia
website: https://tableapp.com
---
