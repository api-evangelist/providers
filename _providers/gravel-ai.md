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
  href: https://artifacts.apis.io/gravel-ai/security/gravel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gravel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gravelai.com/
- group: company
  title: ''
  type: Blog
  url: https://gravelai.com/blog
- group: operate
  title: ''
  type: Support
  url: https://gravelai.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.gravelai.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gravelai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gravelai.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/gravel-ai/llms/gravel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gravel-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gravel-ai/terms/gravel-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gravel-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gravel-ai/privacy/gravel-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gravel-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gravel-ai/eligibility/gravel-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gravel-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gravel-ai/ai-preferences/gravel-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gravel-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gravel-ai/data-license/gravel-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gravel-ai-data-license.yml
created: '2026-07-17'
description: Gravel AI is a beauty and personal care market intelligence platform that turns alternative data into early trend, ingredient, brand, and product signals for the global cosmetics industry. It offers a suite of analysis tools — application and ingredient trends, brand and market deep dives, consumer review analysis, new brand and product launch monitoring, ingredient supplier and OEM mapping, and product analyzers — alongside curated datasets, market reports, and an enterprise data/API service that delivers licensed beauty data into customer pipelines (API, Snowflake, S3). Backed by Techstars, Gravel AI serves beauty brands, ingredient and contract manufacturers, and enterprise insights, R&D, procurement, and data teams. Its flagship Gravel Early Trends product positions against incumbents such as Euromonitor, Mintel, NielsenIQ, Circana, WGSN, and Spate.
image: https://gravelai.com/gravel-icon.png
layout: provider
modified: '2026-07-19'
name: Gravel AI
nav: Providers
network: true
overview: 'Gravel AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Personal Care, Cosmetics, and Market Intelligence.


  Gravel AI''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.71
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gravel-ai/gravel-ai-2026-07-25T220249.png
security:
- kind: domain-security
  name: Gravel AI Domain Security
  slug: gravel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gravel-ai
tags:
- Company
- Beauty
- Personal Care
- Cosmetics
- Market Intelligence
- Trend Forecasting
- Consumer Insights
- Ingredients
- Data
- Analytics
website: https://gravelai.com/
---
