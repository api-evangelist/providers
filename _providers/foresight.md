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
  url: https://www.foresight.works/
- group: company
  title: ''
  type: About
  url: https://www.foresight.works/company
- group: company
  title: ''
  type: Blog
  url: https://www.foresight.works/blog
- group: operate
  title: ''
  type: Support
  url: https://www.foresight.works/contact
- group: start
  title: ''
  type: Login
  url: https://kc.works/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foresight.works/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foresight.works/terms
- group: auth
  href: https://artifacts.apis.io/foresight/security/foresight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foresight-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/foresight/terms/foresight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/foresight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/foresight/privacy/foresight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/foresight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/foresight/eligibility/foresight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/foresight-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/foresight/ai-preferences/foresight-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/foresight-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/foresight/data-license/foresight-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/foresight-data-license.yml
created: '2026-07-17'
description: Foresight is a predictive project-delivery platform for complex construction and infrastructure megaprojects, with a particular focus on data centers, government, and critical infrastructure. Founded by Dr. Atif Ansar and Igor Shifrin (Oxford) and headquartered in London, it layers on top of existing scheduling tools such as Microsoft Project and Excel to turn raw schedule data into forecasts, risk assessment, delay prediction, and portfolio-wide project assurance. The company reports managing $100B+ in mission-critical projects and is backed by Creandum and Macquarie Capital. Foresight is delivered as a SaaS web application and does not publish a public developer API.
image: https://cdn.prod.website-files.com/6874e1d36bec56d4cb815a9d/687f7429c220848f8f71f28e_Foresightworks-OGimage.png
layout: provider
modified: '2026-07-19'
name: Foresight
nav: Providers
network: true
overview: 'Foresight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Infrastructure, Project Management, and Predictive Analytics.


  Foresight''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.8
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foresight/foresight-2026-07-25T214933.png
security:
- kind: domain-security
  name: Foresight Domain Security
  slug: foresight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foresight
tags:
- Company
- Construction
- Infrastructure
- Project Management
- Predictive Analytics
- Data Center
- Software-as-a-Service
website: https://www.foresight.works/
---
