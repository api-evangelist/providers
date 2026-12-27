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
  href: https://artifacts.apis.io/goodwin/security/goodwin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodwin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teamgoodwin.com
- group: start
  title: ''
  type: SignUp
  url: https://app.hellogoodwin.com/brokers
- group: start
  title: ''
  type: Login
  url: https://app.hellogoodwin.com/brokers
- group: company
  title: ''
  type: Blog
  url: https://www.teamgoodwin.com/insights
- group: company
  title: ''
  type: News
  url: https://www.teamgoodwin.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teamgoodwin.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teamgoodwin.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/goodwin/terms/goodwin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goodwin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goodwin/privacy/goodwin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goodwin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goodwin/eligibility/goodwin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goodwin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/goodwin/ai-preferences/goodwin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/goodwin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/goodwin/data-license/goodwin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goodwin-data-license.yml
created: '2026-07-17'
description: Goodwin (Goodwin Company, teamgoodwin.com) is a B2B charter aviation technology company founded in 2023 and headquartered in Columbus, Ohio, backed by Canaan Partners at Series A. Its API-first platform serves the private-jet charter broker-operator ecosystem with aircraft sourcing across an 11,000+ aircraft database, automated proposal generation, modern payment processing beyond wire transfers, real-time market-adaptive pricing, and post-sale trip management. The white-labeled software integrates with operators' existing scheduling systems and is offered to emerging, growing, and enterprise brokers as well as charter operators. Goodwin operates purely B2B and does not currently publish a public developer API, OpenAPI specification, or developer portal; this profile captures its identity and public web properties.
image: https://goodwin-public-images-prod.s3.us-east-2.amazonaws.com/company-profile-images/cmpdf25f07d05e_17436103217340.png
layout: provider
modified: '2026-07-19'
name: Goodwin
nav: Providers
network: true
overview: 'Goodwin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, Charter Aviation, Private Aviation, and Travel.


  Goodwin''s developer surface includes signup flow, engineering blog, product news, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 13.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.53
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.5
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
screenshot: https://apis.io/screenshots/goodwin/goodwin-2026-07-25T220101.png
security:
- kind: domain-security
  name: Goodwin Domain Security
  slug: goodwin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goodwin
tags:
- Company
- Aviation
- Charter Aviation
- Private Aviation
- Travel
- Payments
- Software-as-a-Service
- B2B
website: https://www.teamgoodwin.com
---
