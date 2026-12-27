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
  url: https://www.plenful.com/
- group: company
  title: ''
  type: Blog
  url: https://www.plenful.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plenful.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plenful.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.plenful.com/demo
- group: auth
  href: https://artifacts.apis.io/plenful/security/plenful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plenful-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/plenful/terms/plenful-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plenful-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plenful/privacy/plenful-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plenful-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plenful/eligibility/plenful-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plenful-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plenful/ai-preferences/plenful-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plenful-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plenful/data-license/plenful-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plenful-data-license.yml
created: '2026-07-17'
description: Plenful is an AI-powered workflow automation platform for pharmacy and healthcare operations, founded in 2021 and headquartered in San Francisco with an office in New York City. The platform automates complex, high-ROI administrative pharmacy workflows — 340B audit and optimization, 340B referral capture, rebate and Maximum Fair Price (MFP) reconciliation, benefits verification and prior authorization, and infusion order intake — using large language models and machine learning tuned to each organization's data. It ingests PDFs, flat files, APIs, HL7 feeds, and databases, supports unlimited organizational logic rules, and serves 100+ healthcare organizations including Prisma Health, Renown Health, Temple Health, Cencora, and Samaritan Health Services. Plenful is backed by Bessemer Venture Partners, Notable Capital (formerly GGV Capital), SUSA Ventures, TQ Ventures, and Waterline Ventures. Plenful ships an enterprise SaaS product and does not currently publish a public developer
  API, SDK, or documentation surface.
image: https://cdn.prod.website-files.com/660fbd6612719d1bb9190fb2/68e92e05332be8f6ac9ad2d0_Group%20155.png
layout: provider
modified: '2026-07-20'
name: Plenful
nav: Providers
network: true
overview: 'Plenful is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy, Artificial Intelligence, and Workflow Automation.


  Plenful''s developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plenful/plenful-2026-09-02T151514.png
security:
- kind: domain-security
  name: Plenful Domain Security
  slug: plenful-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plenful
tags:
- Company
- Healthcare
- Pharmacy
- Artificial Intelligence
- Workflow Automation
- Machine Learning
- 340B
- Prior Authorization
website: https://www.plenful.com/
---
