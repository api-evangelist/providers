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
api_count: 1
apis:
- description: API for Divine Services valet and chauffeur platform, documented at the services page.
  name: Divine Services API
  slug: divine-services-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/divine-services/hosts/divine-services-hosts.yml
  title: ''
  type: Hosts
  url: hosts/divine-services-hosts.yml
- group: other
  href: https://artifacts.apis.io/divine-services/vendors/divine-services-vendors.yml
  title: ''
  type: Vendors
  url: vendors/divine-services-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.divinevalet.com/team
- group: auth
  href: https://artifacts.apis.io/divine-services/security/divine-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/divine-services-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.divinevalet.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.divinevalet.com/services
- group: start
  title: ''
  type: GettingStarted
  url: https://www.divinevalet.com/become-a-valet
- group: operate
  title: ''
  type: Support
  url: https://www.divinevalet.com/contact2
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.divinevalet.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.divinevalet.com/terms-of-use
- group: operate
  title: ''
  type: FAQ
  url: https://www.divinevalet.com/faq
- group: commercial
  href: https://artifacts.apis.io/divine-services/terms/divine-services-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/divine-services-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/divine-services/privacy/divine-services-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/divine-services-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/divine-services/eligibility/divine-services-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/divine-services-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/divine-services/ai-preferences/divine-services-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/divine-services-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/divine-services/data-license/divine-services-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/divine-services-data-license.yml
coverage:
  checked: '2026-10-23'
  detail: Documentation pages exist but no machine‑readable OpenAPI, GraphQL, or AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://www.divinevalet.com/services
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-23'
description: Divine Services Corporation provides valet parking, chauffeur, and on‑demand parking services across Ohio and beyond. Founded in 2009, the company offers event valet, restaurant parking, and technology‑enabled solutions for property managers and businesses, emphasizing professionalism, integrity, and customer satisfaction. Their services include dedicated parking staff, mobile scheduling, and integrated payment platforms to streamline the valet experience for clients.
image: http://static1.squarespace.com/static/5d531d6dcab07100012c58c2/t/66c0f2bcbc76747967fdaaf6/1723921084851/34455.jpg?format=1500w
layout: provider
modified: '2026-10-23'
name: Divine Services
nav: Providers
network: true
overview: 'Divine Services is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Valet, Parking, Chauffeur, Ohio, and Services.


  Divine Services'' developer surface includes documentation, getting-started guide, support, FAQ, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.57
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 16.6
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/divine-services/divine-services-2026-11-03T130813.png
security:
- kind: domain-security
  name: Divine Services Domain Security
  slug: divine-services-domain-security
  summary_line: TLSv1.3 · HSTS
slug: divine-services
tags:
- Valet
- Parking
- Chauffeur
- Ohio
- Services
website: https://www.divinevalet.com/
---
