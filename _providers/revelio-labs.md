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
- description: REST API for programmatic access to Revelio Labs' workforce intelligence datasets — workforce dynamics, job postings (COSMOS), sentiment, layoffs, and individual-level files — returning standardized c
  name: Revelio Labs Data API
  slug: revelio-labs-data-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/revelio-labs/security/revelio-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revelio-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/revelio-labs/llms/revelio-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revelio-labs-llms.txt
- group: company
  title: ''
  type: Website
  url: https://reveliolabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.data-dictionary.reveliolabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.data-dictionary.reveliolabs.com/
- group: company
  title: ''
  type: Blog
  url: https://www.reveliolabs.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://account.reveliolabs.com/signup
- group: start
  title: ''
  type: Login
  url: https://account.reveliolabs.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.reveliolabs.com/demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reveliolabs.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reveliolabs.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reveliolabs
- group: commercial
  href: https://artifacts.apis.io/revelio-labs/terms/revelio-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/revelio-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/revelio-labs/privacy/revelio-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revelio-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/revelio-labs/eligibility/revelio-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/revelio-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/revelio-labs/ai-preferences/revelio-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/revelio-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/revelio-labs/data-license/revelio-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/revelio-labs-data-license.yml
created: '2026-07-17'
description: Revelio Labs is a workforce intelligence company that builds a universal HR database from public professional profiles, job postings, employee reviews, and WARN layoff notices. It maps more than 1.1 billion profiles across 20 million+ companies and 5,000+ skills into standardized datasets covering workforce dynamics (headcount, hiring and attrition flows, transitions), job postings (the COSMOS dataset), sentiment, layoffs, and individual-level user, position, education, and skill files. The data is delivered through a REST API, bulk data feeds, and an interactive dashboard, letting investors, corporations, and researchers analyze companies, labor markets, and talent trends in near real time.
image: https://www.reveliolabs.com/static/rl-logo-meta-image-96544d38919e52c97a23480ba1080d38.png
layout: provider
modified: '2026-07-20'
name: Revelio Labs
nav: Providers
network: true
overview: 'Revelio Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workforce Intelligence, Labor Market Data, HR Analytics, and Talent Analytics.


  Revelio Labs'' developer surface includes documentation, engineering blog, signup flow, support, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 19.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 18.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/revelio-labs/revelio-labs-2026-09-02T153655.png
security:
- kind: domain-security
  name: Revelio Labs Domain Security
  slug: revelio-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: revelio-labs
tags:
- Company
- Workforce Intelligence
- Labor Market Data
- HR Analytics
- Talent Analytics
- People Analytics
- Data
website: https://reveliolabs.com/
---
