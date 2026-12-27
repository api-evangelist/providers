---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Feedvisor's External API for exporting configuration reports and importing pricing/repricing feeds. OAuth2 client-credentials auth; asynchronous report/feed jobs are submitted then polled by request_i
  name: Feedvisor External API
  slug: feedvisor-external-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://feedvisor.com
- group: company
  title: ''
  type: Blog
  url: https://feedvisor.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://feedvisor.com/contact-feedvisor/
- group: start
  title: ''
  type: Login
  url: https://dashboard.feedvisor.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feedvisor.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feedvisor.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/feedvisor
- group: auth
  href: https://artifacts.apis.io/feedvisor/authentication/feedvisor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feedvisor-authentication.yml
- group: design
  href: https://artifacts.apis.io/feedvisor/conventions/feedvisor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/feedvisor-conventions.yml
- group: agent
  href: https://artifacts.apis.io/feedvisor/llms/feedvisor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feedvisor-llms.txt
- group: auth
  href: https://artifacts.apis.io/feedvisor/security/feedvisor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedvisor-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/feedvisor/terms/feedvisor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/feedvisor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/feedvisor/privacy/feedvisor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/feedvisor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/feedvisor/eligibility/feedvisor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/feedvisor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/feedvisor/ai-preferences/feedvisor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/feedvisor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/feedvisor/data-license/feedvisor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/feedvisor-data-license.yml
created: '2026-07-17'
description: Feedvisor is an AI-powered agentic commerce platform for brands and large sellers on Amazon, unifying advertising optimization, dynamic pricing, and competitive market intelligence in a single system. Its Agentis platform and ProductSphere pricing technology apply machine learning to manage Buy Box share, sponsored-ads spend (TACoS), and margin across an $8B+ GMV base. Feedvisor also exposes an External API secured with OAuth2 client-credentials for exporting configuration reports and importing pricing and repricing feeds programmatically, letting brands automate listing and repricing operations.
image: https://feedvisor.com/wp-content/uploads/2026/02/Feedvisor_Wordmark_G_RGB-square-200x200-1.png
layout: provider
modified: '2026-07-19'
name: Feedvisor
nav: Providers
network: true
overview: 'Feedvisor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Amazon, E-Commerce, Retail, and Advertising.


  Feedvisor''s developer surface includes engineering blog, support, authentication, and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 20.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.88
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/feedvisor/feedvisor-2026-07-25T214318.png
security:
- kind: authentication
  name: Feedvisor Authentication
  slug: feedvisor-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Feedvisor Domain Security
  slug: feedvisor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: feedvisor
tags:
- Company
- Amazon
- E-Commerce
- Retail
- Advertising
- Pricing
- Repricing
- Marketplace
- Machine Learning
- Optimization
website: https://feedvisor.com
---
