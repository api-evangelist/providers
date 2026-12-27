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
  url: https://www.spill.chat
- group: company
  title: ''
  type: Blog
  url: https://www.spill.chat/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spill.chat/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spill.chat/legals/ts-and-cs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spill.notion.site/Privacy-Notice-4109557a65d440d69b70f443c2b14a4a
- group: start
  title: ''
  type: Login
  url: https://app.spill.chat/signin
- group: operate
  title: ''
  type: Support
  url: mailto:hi@spill.chat
- group: auth
  href: https://artifacts.apis.io/spill/security/spill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spill-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/spill/terms/spill-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spill-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spill/eligibility/spill-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spill-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spill/ai-preferences/spill-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spill-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spill/data-license/spill-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spill-data-license.yml
created: '2026-07-17'
description: Spill is a UK-based employee assistance programme (EAP) that delivers mental health support to employees directly inside the tools teams already use, such as Slack and Microsoft Teams. The platform offers same-day, message-based counselling, structured multi-session therapy courses for specific mental health conditions, drop-in group sessions, manager mental-health training, and self-guided wellbeing content, all through a single subscription. Spill serves over 600 companies on month-to-month terms and is backed by Seedcamp. It is a B2B software-as-a-service wellbeing product rather than an API provider; no public developer API, OpenAPI specification, or SDK has been published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spill.png
layout: provider
modified: '2026-07-21'
name: Spill
nav: Providers
network: true
overview: 'Spill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Employee Assistance Program, Wellbeing, and Human Resources.


  Spill''s developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 12.1
      score: 7.2
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spill/spill-2026-09-02T160434.png
security:
- kind: domain-security
  name: Spill Domain Security
  slug: spill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spill
tags:
- Company
- Mental Health
- Employee Assistance Program
- Wellbeing
- Human Resources
- Counselling
- Therapy
- Slack
- Software-as-a-Service
website: https://www.spill.chat
---
