---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ceresai/plans/ceresai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ceresai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ceresai/security/ceresai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ceresai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ceres.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.ceres.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ceres.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ceresimaging
- group: company
  title: ''
  type: Blog
  url: https://ceres.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://ceres.ai/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://ceres.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://login.ceres.ai/
- group: start
  title: ''
  type: Login
  url: https://login.ceres.ai/
- group: operate
  title: ''
  type: Support
  url: https://ceres.ai/contactus
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ceres.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ceres.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/ceresai/llms/ceresai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ceresai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ceresai/terms/ceresai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ceresai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ceresai/privacy/ceresai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ceresai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ceresai/eligibility/ceresai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ceresai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ceresai/ai-preferences/ceresai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ceresai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ceresai/data-license/ceresai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ceresai-data-license.yml
created: '2026-07-17'
description: CeresAI (formerly Ceres Imaging) is an aerial and satellite agricultural intelligence platform that converts high-resolution spectral imagery and machine learning into field-level insights on crop health, water stress, yield, and financial risk. The company serves growers, agribusinesses, lenders, and crop-insurance providers across more than 40 crop types on four continents, drawing on billions of plant-level data points to support yield protection, sustainability scorecards, portfolio risk analysis, and insurance claims. CeresAI operates a customer application and a login-gated developer documentation portal at dev.ceres.ai; pricing is consultation-based rather than self-serve. Backed by Insight Partners.
image: https://avatars.githubusercontent.com/u/8461947?v=4
layout: provider
modified: '2026-07-18'
name: CeresAI
nav: Providers
network: true
overview: 'CeresAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Geospatial, and Remote Sensing.


  CeresAI''s developer surface includes documentation, engineering blog, pricing, signup flow, support, and 15 more developer resources.'
plans:
- name: CeresAI Plans Pricing
  plan_count: 0
  slug: ceresai-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 16.6
      score: 10.0
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.79
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ceresai/ceresai-2026-07-25T204955.png
security:
- kind: domain-security
  name: CeresAI Domain Security
  slug: ceresai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ceresai
tags:
- Company
- Agriculture
- AgTech
- Geospatial
- Remote Sensing
- Satellite Imagery
- Machine Learning
- Crop Health
- Agricultural Intelligence
- Insurance
website: https://ceres.ai/
---
