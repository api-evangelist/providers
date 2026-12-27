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
  url: https://lenusehealth.com/
- group: company
  title: ''
  type: About
  url: https://lenusehealth.com/about
- group: other
  title: ''
  type: ProductOverview
  url: https://lenusehealth.com/platform
- group: company
  title: ''
  type: Blog
  url: https://lenusehealth.com/news
- group: operate
  title: ''
  type: Support
  url: https://lenusehealth.com/contact
- group: start
  title: ''
  type: Login
  url: https://eu.lenus.io/dashboard/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lenusehealth.com/legal/lenus-terms-of-service-for-coaching-partners
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lenusehealth.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lenus-ehealth
- group: company
  title: ''
  type: Careers
  url: https://lenusehealth.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lenus-ehealth/
- group: auth
  href: https://artifacts.apis.io/lenus/security/lenus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lenus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lenus/llms/lenus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lenus-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lenus/terms/lenus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lenus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lenus/privacy/lenus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lenus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lenus/eligibility/lenus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lenus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lenus/ai-preferences/lenus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lenus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lenus/data-license/lenus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lenus-data-license.yml
created: '2026-07-17'
description: 'Lenus eHealth is a Copenhagen-headquartered health and fitness technology company that builds a coaching platform for online health and fitness coaches, positioning itself as a growth partner rather than a consumer fitness app. Coaching partners run their businesses through the Lenus web dashboard and branded consumer mobile apps: client onboarding and screening, training and nutrition programming, habit and progress tracking, in-app messaging, content delivery, subscription billing and business analytics. The company also operates Lenus Academy, a certified education program for online coaches, and in the United States offers a GLP-1 weight management program delivered with independent medical partner Beluga Health. Lenus operates from 20+ offices including Copenhagen, Berlin, London, Amsterdam, Stockholm, Madrid, New York and Toronto, and is backed by EQT Ventures. The platform is closed and invitation-based: as of July 2026 Lenus publishes no public API, developer portal,
  SDKs or machine-readable API specifications, and access is available only to coaching partners under a partnership agreement.'
image: https://cdn.prod.website-files.com/63a05a489d74db0082f34744/64e71526a7b788ebae3a7b90_open_graph_image.png
layout: provider
modified: '2026-07-19'
name: Lenus eHealth
nav: Providers
network: true
overview: 'Lenus eHealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness Tech, Health, Health Coaching, and Digital Health.


  Lenus eHealth''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.57
  coverage:
    artifact_dirs: 12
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lenus/lenus-2026-07-25T224916.png
security:
- kind: domain-security
  name: Lenus eHealth Domain Security
  slug: lenus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lenus
tags:
- Company
- Fitness Tech
- Health
- Health Coaching
- Digital Health
- Wellness
- Fitness
- Coaching Platform
- Software-as-a-Service
- Denmark
website: https://lenusehealth.com/
---
